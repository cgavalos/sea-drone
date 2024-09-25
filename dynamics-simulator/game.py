import time
from dataclasses import dataclass

import line_profiler
import matplotlib.pyplot as plt
import numpy as np
import pygame
from pygame import Vector2
from scipy.integrate import solve_ivp

from air import density as air_density, dynamic_viscosity as air_dynamic_viscosity
from airfoils.naca0012 import c_l, c_d, c_m_c_4_single, c_l_d_single
from seawater import density as water_density, dynamic_viscosity as water_dynamic_viscosity


def rad(radians):
    return radians * 180 / np.pi  # deg


def deg(degrees):
    return degrees * np.pi / 180  # rad


def ft(feet):
    return 0.3048 * feet  # m


def inch(inches):
    return ft(inches / 12)


def loop(angle):
    return np.remainder(angle - np.pi, 2 * np.pi) - np.pi


def fluid_direction(heading):
    return np.array([-np.cos(heading), -np.sin(heading)])


def craft_direction(heading):
    return np.array([np.cos(heading), np.sin(heading)])


@line_profiler.profile
def calculate_net_force_moment(fluid_velocity, fluid_density, fluid_dynamic_viscosity, foil_velocity, foil_chord,
                               foil_span, foil_heading):
    relative_wind = fluid_velocity - foil_velocity
    relative_wind_speed = np.linalg.norm(relative_wind)
    relative_wind_direction = np.atan2(-relative_wind[1], -relative_wind[0])
    fluid_dynamic_pressure = 1 / 2 * fluid_density * relative_wind_speed ** 2

    sail_re = fluid_density * relative_wind_speed * foil_chord / fluid_dynamic_viscosity
    sail_direction = foil_heading
    sail_aoa = loop(sail_direction - relative_wind_direction)
    sail_sign = np.sign(sail_aoa)  # positive for CW, negative for CCW
    sail_aoa_degrees = rad(np.abs(sail_aoa))

    sail_c_l, sail_c_d = c_l_d_single(sail_aoa_degrees, sail_re)[0, 0, :]
    sail_c_m = c_m_c_4_single(sail_aoa_degrees, sail_re)[0]

    sail_lift = sail_c_l * fluid_dynamic_pressure * foil_chord * foil_span
    sail_drag = sail_c_d * fluid_dynamic_pressure * foil_chord * foil_span
    sail_moment = sail_c_m * fluid_dynamic_pressure * foil_chord * foil_span * foil_chord

    direction_of_drag = fluid_direction(relative_wind_direction)
    direction_of_positive_lift = np.array(
        [-np.sin(relative_wind_direction), np.cos(relative_wind_direction)]) * sail_sign

    return direction_of_drag * sail_drag + direction_of_positive_lift * sail_lift, sail_moment[0] * sail_sign


def along_keel_force(wind_angle, foil_angle, re):
    """Returns the coefficient of force along the keel.

    Positive implies force in the forward direction of the keel, negative the reverse.

    Keel force = C_K * q * S

    wind_angle and foil_angle are both with respect to the keel where 0 is in the forward direction of the keel.
    """
    proper_wind_angle = np.reshape(wind_angle, (-1))
    d1 = proper_wind_angle.shape[0]
    proper_foil_angle = np.reshape(foil_angle, (-1))
    d2 = proper_foil_angle.shape[0]
    proper_re = np.reshape(re, (-1))
    d3 = proper_re.shape[0]
    alpha_deg = rad(loop((proper_foil_angle[np.newaxis, :] - proper_wind_angle[:, np.newaxis]).reshape(-1)))
    alpha_deg_abs = np.abs(alpha_deg)
    sign = np.where(alpha_deg < 0, -1, 1)
    signed_c_l = c_l(alpha_deg_abs, proper_re) * -sign[:, np.newaxis]
    l = signed_c_l.reshape((d1, d2, d3)) * np.sin(proper_wind_angle)[:, np.newaxis, np.newaxis]
    d = c_d(alpha_deg_abs, proper_re).reshape((d1, d2, d3)) * -np.cos(proper_wind_angle)[:, np.newaxis, np.newaxis]
    return l + d


def _test_along_keel_force():
    # broadcast test
    vals = [along_keel_force(1, 3, 20000), along_keel_force(1, 3, 600000), along_keel_force(1, 4, 20000),
            along_keel_force(1, 4, 600000), along_keel_force(2, 3, 20000), along_keel_force(2, 3, 600000),
            along_keel_force(2, 4, 20000), along_keel_force(2, 4, 600000)]
    res = np.reshape(vals, (2, 2, 2))
    other = along_keel_force([1, 2], [3, 4], [20000, 600000])
    assert np.linalg.norm(res - other) < 1e-15

    # correct dimension broadcast
    along_keel_force([1, 2], [1, 2, 3], [1, 2, 3, 4, 5])


def min_max_keel_force(wind_angle, re):
    f = np.linspace(-np.pi, np.pi, 360)
    c_k = np.array([along_keel_force(wind_angle, fv, re) for fv in f])
    return np.array([np.min(c_k), np.max(c_k)])


@dataclass
class ControlAlgorithmInput:
    desired_thrust: float
    desired_yaw: float
    measured_yaw: float
    measured_angular_velocity: float
    measured_sail_yaw: float
    measured_daggerboard_yaw: float
    measured_rudder_yaw: float
    measured_wind_direction: float
    maximum_motor_speed: float
    integrated_error: float
    sail_table: dict[int, float]
    reversed_control: bool


@dataclass
class ControlAlgorithmOutput:
    commanded_sail_velocity: float
    commanded_daggerboard_velocity: float
    commanded_rudder_velocity: float
    measured_error: float


def choose_closer(current, choice_1, choice_2):
    if np.abs(angle_distance(current, choice_1)) < np.abs(angle_distance(current, choice_2)):
        return choice_1
    else:
        return choice_2


def control_algorithm(input: ControlAlgorithmInput) -> ControlAlgorithmOutput:
    """Given our estimations of position, velocity, yaws (hull, sail, rudder, daggerboard), etc., how should we command
    to achieve our goals?"""
    # Todo: consider deferring desync problem for later... perhaps move that into a "measurement" algorithm?
    # Todo: make separate measurement and control algorithms if possible. can these algorithms really be stateless?
    measured_error = -angle_distance(input.measured_yaw, input.desired_yaw)
    de_dt = -input.measured_angular_velocity if measured_error < 0 else input.measured_angular_velocity

    # todo: use real measurement algo for reverse and remove this hack
    # todo: fix accumulation of error issue that causes overcorrection. see how we can make the integrator leaky
    if input.desired_thrust < 0:
        p = -2.0
        i = 0.01
        d = 0.0
    else:
        # todo: fix complete error in control when switched from reverse to neutral or forward
        p = 2.0
        i = 0.01
        d = 0.0

    max_rudder_deflection = deg(12)
    rudder_set_point = np.clip(measured_error * p + input.integrated_error * i - de_dt * d, -max_rudder_deflection,
                               max_rudder_deflection)

    wind_angle = loop(input.measured_wind_direction - input.measured_yaw)
    sail_min_1, sail_min_2, sail_max_1, sail_max_2 = input.sail_table[int(np.round(rad(wind_angle)))]

    if input.desired_thrust > 0:
        # max ahead
        sail_set_point = choose_closer(input.measured_sail_yaw, deg(sail_max_1), deg(sail_max_2))
    elif input.desired_thrust == 0:
        # zero thrust
        zero_1 = loop(input.measured_wind_direction - input.measured_yaw)
        zero_2 = loop(zero_1 + deg(180))
        sail_set_point = choose_closer(input.measured_sail_yaw, zero_1, zero_2)
    else:
        # max astern
        sail_set_point = choose_closer(input.measured_sail_yaw, deg(sail_min_1), deg(sail_min_2))

    rudder_velocity = np.clip(10 * (rudder_set_point - input.measured_rudder_yaw), -input.maximum_motor_speed,
                              input.maximum_motor_speed)
    sail_velocity = np.clip(10 * angle_distance(input.measured_sail_yaw, sail_set_point), -input.maximum_motor_speed,
                            input.maximum_motor_speed)

    return ControlAlgorithmOutput(commanded_sail_velocity=sail_velocity, commanded_rudder_velocity=rudder_velocity,
                                  commanded_daggerboard_velocity=0, measured_error=measured_error)


def get_derivative(wind_direction, wind_speed, water_direction, water_speed, sail_chord, sail_span, daggerboard_chord,
                   daggerboard_span, rudder_chord, rudder_span, craft_mass, craft_i, craft_length, desired_yaw,
                   desired_thrust, sail_table):
    @line_profiler.profile
    def derivative(_, y):
        # Coordinate system is NED
        position_x, position_y, velocity_x, velocity_y, yaw, angular_velocity, sail_yaw, daggerboard_yaw, rudder_yaw, integrated_error = y

        wind_velocity = fluid_direction(wind_direction) * wind_speed
        water_velocity = fluid_direction(water_direction) * water_speed
        craft_velocity = np.array([velocity_x, velocity_y])

        sail_heading = yaw + sail_yaw
        sail_force, sail_moment = calculate_net_force_moment(wind_velocity, air_density, air_dynamic_viscosity,
                                                             craft_velocity, sail_chord, sail_span, sail_heading)

        daggerboard_heading = yaw + daggerboard_yaw
        daggerboard_force, daggerboard_moment = calculate_net_force_moment(water_velocity, water_density,
                                                                           water_dynamic_viscosity, craft_velocity,
                                                                           daggerboard_chord, daggerboard_span,
                                                                           daggerboard_heading)

        rudder_heading = yaw + rudder_yaw
        craft_forward = craft_direction(yaw)
        rudder_relative_position = -craft_forward * craft_length / 2
        rudder_motion = np.array([-rudder_relative_position[1], rudder_relative_position[0]]) * angular_velocity
        rudder_velocity = craft_velocity + rudder_motion
        rudder_force, rudder_moment = calculate_net_force_moment(water_velocity, water_density, water_dynamic_viscosity,
                                                                 rudder_velocity, rudder_chord, rudder_span,
                                                                 rudder_heading)

        F = sail_force + daggerboard_force + rudder_force
        ax, ay = F / craft_mass

        rudder_result_moment = -rudder_force[0] * rudder_relative_position[1] + rudder_relative_position[0] * \
                               rudder_force[1]

        T = sail_moment + daggerboard_moment + rudder_moment + rudder_result_moment
        angular_acceleration = T / craft_i

        relative_wind_velocity = wind_velocity - craft_velocity
        relative_wind_direction = np.atan2(-relative_wind_velocity[1], -relative_wind_velocity[0])

        # Add measurement error (noise, steady state error)
        measured_yaw = yaw
        measured_angular_velocity = angular_velocity
        measured_sail_yaw = sail_yaw + deg(1)
        measured_daggerboard_yaw = daggerboard_yaw + deg(1)
        measured_rudder_yaw = rudder_yaw + deg(1)
        measured_wind_direction = relative_wind_direction + deg(1)
        maximum_motor_speed = 6 * 2 * np.pi / 60
        reversed_control = False

        algorithm_input = ControlAlgorithmInput(desired_thrust=desired_thrust, desired_yaw=desired_yaw,
                                                measured_yaw=measured_yaw,
                                                measured_angular_velocity=measured_angular_velocity,
                                                measured_sail_yaw=measured_sail_yaw,
                                                measured_daggerboard_yaw=measured_daggerboard_yaw,
                                                measured_rudder_yaw=measured_rudder_yaw,
                                                measured_wind_direction=measured_wind_direction,
                                                maximum_motor_speed=maximum_motor_speed, sail_table=sail_table,
                                                reversed_control=reversed_control, integrated_error=integrated_error)
        output = control_algorithm(algorithm_input)

        # Account for motor speed
        sail_velocity = np.clip(output.commanded_sail_velocity, -maximum_motor_speed, maximum_motor_speed)
        daggerboard_velocity = np.clip(output.commanded_daggerboard_velocity, -maximum_motor_speed, maximum_motor_speed)
        rudder_velocity = np.clip(output.commanded_rudder_velocity, -maximum_motor_speed, maximum_motor_speed)

        return np.array([velocity_x, velocity_y, ax, ay, angular_velocity, angular_acceleration, sail_velocity,
                         daggerboard_velocity, rudder_velocity, output.measured_error])

    return derivative


def angle_distance(a1, a2):
    """Returns the number of degrees needed to reach a2 from a1. Positive is clockwise, negative counter-clockwise."""
    return loop(a2 - a1)


def make_adjustment(angles, from_angle, threshold):
    actual_angle_distance = rad(angle_distance(deg(angles), deg(from_angle))) / 180
    return np.where(np.abs(actual_angle_distance) < threshold, 0, 10)


def make_sail_set_point_table(re):
    all_angles = np.array(list(range(-180, 181, 1)))
    n = len(all_angles)
    table = dict()

    last_max_angle_1 = -90
    last_max_angle_2 = 90
    last_min_angle_1 = -180
    last_min_angle_2 = 0
    angle_threshold = 20 / 180  # deg

    c_ks = along_keel_force(deg(all_angles), deg(all_angles), re).reshape(n, n)

    for i in range(n):
        c_k = c_ks[i, :]
        wind_angle = all_angles[i]

        last_max_angle_1 = all_angles[np.argmax(c_k - make_adjustment(all_angles, last_max_angle_1, angle_threshold))]
        last_max_angle_2 = all_angles[np.argmax(c_k - make_adjustment(all_angles, last_max_angle_2, angle_threshold))]

        last_min_angle_1 = all_angles[np.argmax(-c_k - make_adjustment(all_angles, last_min_angle_1, angle_threshold))]
        last_min_angle_2 = all_angles[np.argmax(-c_k - make_adjustment(all_angles, last_min_angle_2, angle_threshold))]

        table[wind_angle] = (last_min_angle_1, last_min_angle_2, last_max_angle_1, last_max_angle_2)

    return table


def forward(heading):
    return pygame.Vector2(np.sin(heading), -np.cos(heading))


@line_profiler.profile
def main():
    _test_along_keel_force()

    # Craft properties
    craft_mass = 6.1  # kg
    craft_length = ft(3)  # m
    craft_i = 1 / 12 * craft_mass * craft_length ** 2
    # Airfoils
    # Sail
    sail_span = ft(6)
    sail_chord = ft(2)
    # Daggerboard
    daggerboard_span = ft(1)
    daggerboard_chord = inch(12)
    # Rudder
    rudder_span = inch(12)
    rudder_chord = inch(12)

    table_re = air_density * 1 * sail_chord / air_dynamic_viscosity
    table = make_sail_set_point_table(table_re)

    # angles = np.array(list(range(-180, 181)))
    # res = [table[a] for a in angles]
    # min_v = [[r[0], r[1]] for r in res]
    # max_v = [[r[2], r[3]] for r in res]
    # plt.plot(angles, min_v, angles, max_v)
    # plt.xlim([-180, 180])
    # plt.ylim([-180, 180])
    # plt.grid()
    # plt.legend(['Min 1', 'Min 2', 'Max 1', 'Max 2'])
    # plt.show()

    # Pygame properties
    pygame.init()
    screen_width = 1280
    screen_height = 720
    screen = pygame.display.set_mode((screen_width, screen_height))
    clock = pygame.time.Clock()
    running = True
    dt = 0

    # Top-level control points
    desired_thrust = 1  # ranges from -1 to 1 for full astern to full ahead
    desired_yaw = 0  # ranges from -pi rad to pi rad for west south and east south
    yaw_speed = 60 * np.pi / 180

    # Simulation state
    state_vector = np.array([0, 0, 0, 0, 0, 0, 0, 0, 0, 0])
    wind_direction = deg(90)  # blows in from 0 = north, pi/2 = east, and so on
    wind_speed = 5  # m/s
    water_direction = deg(0)
    water_speed = 0  # m/s

    # Display
    scale = 50

    sable = (64, 32, 0)
    # daffodil = (255, 255, 49)
    white = (255, 255, 255)
    black = (0, 0, 0)
    font = pygame.font.Font('freesansbold.ttf', 12)

    while running:
        # User Input
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()

        if keys[pygame.K_ESCAPE]:
            running = False
        if keys[pygame.K_UP]:
            desired_thrust = 1
        if keys[pygame.K_LEFT]:
            desired_yaw -= yaw_speed * dt
        if keys[pygame.K_DOWN]:
            desired_thrust = -1
        if keys[pygame.K_RIGHT]:
            desired_yaw += yaw_speed * dt
        if keys[pygame.K_r]:
            desired_thrust = 0

        desired_thrust = np.clip(desired_thrust, -1, 1)
        assert -1 <= desired_thrust <= 1

        if desired_yaw > np.pi:
            desired_yaw -= 2 * np.pi
        if desired_yaw < -np.pi:
            desired_yaw += 2 * np.pi
        assert -np.pi <= desired_yaw <= np.pi

        # Simulate
        t1 = time.time()
        derivative_func = get_derivative(wind_direction, wind_speed, water_direction, water_speed, sail_chord,
                                         sail_span, daggerboard_chord, daggerboard_span, rudder_chord, rudder_span,
                                         craft_mass, craft_i, craft_length, desired_yaw, desired_thrust, table)
        sol1 = solve_ivp(derivative_func, [0, dt], state_vector)
        t2 = time.time()
        state_vector = sol1.y[:, -1]
        elapsed_time = (t2 - t1) * 1000

        # Drawing
        screen.fill("white")

        px, py, vx, vy, yaw, angular_velocity, sail_yaw, daggerboard_yaw, rudder_yaw, _ = state_vector

        boat_forward = forward(yaw)
        boat_right = forward(yaw + np.pi / 2)
        sail_forward = forward(yaw + sail_yaw)
        desired_forward = forward(desired_yaw)
        # daggerboard_forward = forward(yaw + daggerboard_yaw)
        rudder_forward = forward(yaw + rudder_yaw)

        screen_center = pygame.Vector2(screen_width / 2, screen_height / 2)

        # Origin
        pygame.draw.line(screen, "black", screen_center + Vector2(-py * scale, screen_height / 2),
                         screen_center + Vector2(-py * scale, -screen_height / 2))
        pygame.draw.line(screen, "black", screen_center + Vector2(screen_width / 2, px * scale),
                         screen_center + Vector2(-screen_width / 2, px * scale))

        # Hull
        c = screen_center
        f = boat_forward * craft_length / 2 * scale
        r = boat_right * ft(2 / 12) * scale
        pygame.draw.line(screen, "black", c - r - f, c - r + f)
        pygame.draw.line(screen, "black", c - r + f, c + r + f)
        pygame.draw.line(screen, "black", c + r + f, c + r - f)
        pygame.draw.line(screen, "black", c - r - f, c + r - f)

        # Sail
        pygame.draw.line(screen, sable, screen_center - sail_forward * 3 * sail_chord / 4 * scale,
                         screen_center + sail_forward * sail_chord / 4 * scale)
        # pygame.draw.line(screen, daffodil, screen_center,
        #                  screen_center + daggerboard_forward * daggerboard_chord * scale)

        rudder_attachment = screen_center - boat_forward * craft_length / 2 * scale
        pygame.draw.line(screen, "red", rudder_attachment + rudder_forward * rudder_chord / 4 * scale,
                         rudder_attachment - 3 * rudder_forward * rudder_chord / 4 * scale)

        pygame.draw.line(screen, 'red', screen_center, screen_center + boat_forward * 40 * desired_thrust)
        pygame.draw.line(screen, 'blue', screen_center, screen_center + desired_forward * 40)

        v = np.array([vx, vy])
        nv = np.linalg.norm(v)
        v_norm = v / nv if nv != 0 else np.array([0, 0])
        actual_forward = np.array([np.cos(yaw), np.sin(yaw)])

        off_keel = np.linalg.norm(v * (1 - np.dot(v_norm, actual_forward)))

        speed_text = f'Absolute speed: {np.sqrt(vx ** 2 + vy ** 2):.2f} m/s vertical: {vx:.2f} m/s horizontal: {vy:.2f} m/s off-keel: {off_keel:.2f} m/s, elapsed: {elapsed_time:.2f}ms'
        text = font.render(speed_text, True, black, white)
        text_rect = text.get_rect()
        screen.blit(text, text_rect)

        pygame.display.flip()

        # Wait for next frame
        dt = clock.tick(30) / 1000

    pygame.quit()


def test_plot():
    plt.figure()
    f = np.linspace(-np.pi, np.pi, 1000)
    re = 400e3
    wind_angle = deg(-128.50)
    c_k = np.array([along_keel_force(wind_angle, fv, re) for fv in f])
    plt.plot(f * 180 / np.pi, c_k)
    plt.grid()
    plt.show()


def min_max_plot():
    wind_angle = np.linspace(0.0, np.pi, 360)
    re = 700e3
    mat = np.concatenate([min_max_keel_force(a, re).reshape(1, 2) for a in wind_angle], axis=0)
    px = wind_angle * 180 / np.pi
    min_v = mat[:, 0]
    max_v = mat[:, 1]
    plt.plot(px, min_v, px, max_v)
    plt.legend(['Minimum $C_K$', 'Maximum $C_K$'])
    plt.xlabel('Wind Angle (deg)')
    plt.ylabel("$C_K$")
    plt.grid()
    plt.show()


if __name__ == '__main__':
    main()  # test_plot()  # min_max_plot()
