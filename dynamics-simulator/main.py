from naca0015 import lift_coefficient as cl, drag_coefficient as cd
from seawater import density as rho_sw
from air import density as rho_air
from scipy.integrate import solve_ivp
import numpy as np
from hollow_cylinder import mass as mass_hollow_cylinder, vertical as i_vertical_hollow_cylinder, \
    horizontal as i_horizontal_hollow_cylinder
from pvc import density as rho_pvc

m_ft = 0.3048
m_in = m_ft / 12

mast_height = 3 * m_ft
daggerboard_height = 1 * m_ft
rudder_height = 1 * m_ft
hull_length = 3 * m_ft
hull_outer_diameter = (4 + 1 / 2) * m_in
hull_inner_diameter = 4.026 * m_in
pole_outer_diameter = (2 + 3 / 8) * m_in
pole_inner_diameter = 2.067 * m_in


def mass_thin(height):
    return mass_hollow_cylinder(rho_pvc, height, pole_inner_diameter / 2, pole_outer_diameter / 2)


def i_thin(height):
    return i_vertical_hollow_cylinder(rho_pvc, height, pole_inner_diameter / 2, pole_outer_diameter / 2)


def cylinder_volume(h, r):
    return np.pi * r ** 2 * h


hull_contents_mass = 2  # kg
hull_contents_density = hull_contents_mass / cylinder_volume(hull_length, hull_inner_diameter / 2)

mast_mass = mass_thin(mast_height)
daggerboard_mass = mass_thin(daggerboard_height)
rudder_mass = mass_thin(rudder_height)
hull_mass = mass_hollow_cylinder(rho_pvc, hull_length, hull_inner_diameter / 2, hull_outer_diameter / 2)

mast_i = i_thin(mast_height)
daggerboard_i = i_thin(daggerboard_height)
rudder_i = i_thin(rudder_height)
hull_i = i_horizontal_hollow_cylinder(rho_pvc, hull_length, hull_inner_diameter, hull_outer_diameter)
hull_contents_i = i_horizontal_hollow_cylinder(hull_contents_density, hull_length, 0, hull_inner_diameter / 2)

craft_mass = mast_mass + daggerboard_mass + rudder_mass + hull_mass + hull_contents_mass
craft_I = np.array([1, 0, 0,
                    0, 1, 0,
                    0, 0, 1]).reshape(3, 3)  # inertia tensor
craft_I_inv = np.linalg.inv(craft_I)  # inverse inertia tensor


def skew(v):
    return np.array([0, -v[2], v[1],
                     v[2], 0, -v[0],
                     -v[1], v[0], 0]).reshape(3, 3)


def parallel_axis_i(M, d):
    sv = skew(d)
    return -M * sv @ sv


vec = np.array([1, 2, 3])
I = np.eye(3)
forward = parallel_axis_i(1, vec)
backward = parallel_axis_i(1, -vec)
print(I)

print(forward)
print(backward)
print(I + forward + backward)
print('z', parallel_axis_i(1, np.array([0, 0, 1 / 2])))


def func(t, y):
    # y = [position, velocity, quat, omega]
    # y_dot = [velocity, acceleration, quat_dot, alpha]

    # position = y[:3]
    velocity = y[3:6]

    net_force = np.array([0, 0, 0])
    acceleration = net_force / craft_mass

    quat = y[6:10]  # [q_w, q_x, q_y, q_z]
    quat /= np.linalg.norm(quat)
    omega = y[10:13]
    ox, oy, oz = omega
    big_omega = np.array([0, -ox, -oy, -oz,
                          ox, 0, oz, -oy,
                          oy, -oz, 0, ox,
                          oz, oy, -ox, 0]).reshape(4, 4)
    quat_dot = 0.5 * big_omega @ quat

    net_torque = np.array([0, 0, 0])
    alpha = craft_I_inv @ net_torque

    return np.hstack([velocity, acceleration, quat_dot, alpha])


t_span = [0, 4]
p0 = [0, 0, 0]
v0 = [0, 0, 0]
q0 = [1, 0, 0, 0]
o0 = [np.pi, 0, 0]

y0 = np.hstack([p0, v0, q0, o0])
sol1 = solve_ivp(func, t_span, y0)

pf = sol1.y[0:3, -1]
vf = sol1.y[3:6, -1]
qf = sol1.y[6:10, -1]
of = sol1.y[10:13, -1]

print(pf)
print(vf)
print(qf, np.linalg.norm(qf))
print(of)

# print(sol1)

# plt.plot(sol1.t, sol1)
