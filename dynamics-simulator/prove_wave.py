import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import LineCollection
from scipy.integrate import solve_ivp

from geometry.wave import height as wave_height, slope as wave_slope, gradient
from materials.seawater import density as seawater_density


def our_height(x, t, speed, wavelength, height, a_b):
    return wave_height((x - t * speed) * 2 * np.pi / wavelength, a_b) * height


def our_slope(x, t, speed, wavelength, height, a_b):
    return wave_slope((x - t * speed) * 2 * np.pi / wavelength, a_b) * height / wavelength * 2 * np.pi


def sub_cube_array(bounding_box_dimensions, in_object, n_subdivisions, total_volume):
    lx, ly, lz = bounding_box_dimensions
    xv = np.linspace(-lx / 2, lx / 2, n_subdivisions)
    yv = np.linspace(-ly / 2, ly / 2, n_subdivisions)
    zv = np.linspace(-lz / 2, lz / 2, n_subdivisions)

    point_grid = np.concatenate([np.repeat(xv, n_subdivisions ** 2, axis=0).reshape(-1, 1),
                                 np.tile(np.repeat(yv, n_subdivisions, axis=0), n_subdivisions).reshape(-1, 1),
                                 np.tile(zv, n_subdivisions ** 2).reshape(-1, 1)], axis=1)

    member_points = point_grid[in_object(point_grid), :]
    point_volume = total_volume / member_points.shape[0]
    return point_volume, member_points


def plot_points(member_points):
    fig = plt.figure()
    ax = fig.add_subplot(projection='3d')
    ax.scatter(member_points[:, 0], member_points[:, 1], member_points[:, 2])
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.show()


def colored_line(x, y, c, ax, **lc_kwargs):
    """
    Plot a line with a color specified along the line by a third value.

    It does this by creating a collection of line segments. Each line segment is
    made up of two straight lines each connecting the current (x, y) point to the
    midpoints of the lines connecting the current point with its two neighbors.
    This creates a smooth line with no gaps between the line segments.

    Parameters
    ----------
    x, y : array-like
        The horizontal and vertical coordinates of the data points.
    c : array-like
        The color values, which should be the same size as x and y.
    ax : Axes
        Axis object on which to plot the colored line.
    **lc_kwargs
        Any additional arguments to pass to matplotlib.collections.LineCollection
        constructor. This should not include the array keyword argument because
        that is set to the color argument. If provided, it will be overridden.

    Returns
    -------
    matplotlib.collections.LineCollection
        The generated line collection representing the colored line.
    """
    if "array" in lc_kwargs:
        warnings.warn('The provided "array" keyword argument will be overridden')

    # Default the capstyle to butt so that the line segments smoothly line up
    default_kwargs = {"capstyle": "butt"}
    default_kwargs.update(lc_kwargs)

    # Compute the midpoints of the line segments. Include the first and last points
    # twice so we don't need any special syntax later to handle them.
    x = np.asarray(x)
    y = np.asarray(y)
    x_midpts = np.hstack((x[0], 0.5 * (x[1:] + x[:-1]), x[-1]))
    y_midpts = np.hstack((y[0], 0.5 * (y[1:] + y[:-1]), y[-1]))

    # Determine the start, middle, and end coordinate pair of each line segment.
    # Use the reshape to add an extra dimension so each pair of points is in its
    # own list. Then concatenate them to create:
    # [
    #   [(x1_start, y1_start), (x1_mid, y1_mid), (x1_end, y1_end)],
    #   [(x2_start, y2_start), (x2_mid, y2_mid), (x2_end, y2_end)],
    #   ...
    # ]
    coord_start = np.column_stack((x_midpts[:-1], y_midpts[:-1]))[:, np.newaxis, :]
    coord_mid = np.column_stack((x, y))[:, np.newaxis, :]
    coord_end = np.column_stack((x_midpts[1:], y_midpts[1:]))[:, np.newaxis, :]
    segments = np.concatenate((coord_start, coord_mid, coord_end), axis=1)

    lc = LineCollection(segments, **default_kwargs)
    lc.set_array(c)  # set the colors of each segment

    return ax.add_collection(lc)


def main():
    wavelength = 76.5  # m
    height = 4.1  # m
    speed = 8.89  # m/s
    period = wavelength / speed  # should be 8.6s
    a_b = 1.5

    g = 9.81

    # object properties
    diameter = 0.66  # m
    radius = diameter / 2
    volume = 4 / 3 * np.pi * radius ** 3
    density = 100  # kg/m^3
    m = volume * density

    # create sub cube array
    def in_sphere(arr):
        return arr[:, 0] ** 2 + arr[:, 1] ** 2 + arr[:, 2] ** 2 <= radius ** 2

    # wave sampling points
    n_wave_samples = 20

    n_subdivisions = 30
    point_volume, member_points = sub_cube_array(np.array([diameter, diameter, diameter]), in_sphere, n_subdivisions,
                                                 volume)
    point_radius = radius / n_subdivisions
    point_area = np.pi * point_radius ** 2

    def derivative(t, y):
        x, y, vx, vy = y

        wave_base = np.linspace(x - radius, x + radius, n_wave_samples)
        wave_section = our_height(wave_base, t, speed, wavelength, height, a_b)
        wave_slopes = our_slope(wave_base, t, speed, wavelength, height, a_b)

        current_points = member_points + np.array([x, y, 0])
        current_x = current_points[:, 0]
        point_wave_heights = np.interp(current_x, wave_base, wave_section)
        in_waters = current_points[:, 1] <= point_wave_heights

        points_in_water = current_points[in_waters, :]

        in_waters_slopes = np.interp(points_in_water[:, 0], wave_base, wave_slopes)
        in_waters_gradients = gradient(in_waters_slopes)

        n_in_water = points_in_water.shape[0]
        buoyant_force = np.sum(in_waters_gradients, axis=0) * point_volume * seawater_density * g

        v = np.array([speed - vx, -vy])
        v_norm = np.linalg.norm(v)
        v_dir = v / v_norm
        sphere_drag_coefficient = 1.05
        # todo: make point area match volume of point?
        drag_force_magnitude = n_in_water * 1 / 2 * sphere_drag_coefficient * seawater_density * v_norm ** 2 * point_area
        drag_force = v_dir * drag_force_magnitude

        weight = np.array([0, -g * m])
        f = buoyant_force + weight + drag_force
        ax, ay = f / m

        return np.array([vx, vy, ax, ay])

    t_start = 0
    t_end = period * 10

    print('Solving... ', end='')
    t1 = time.time()
    sol = solve_ivp(derivative, [t_start, t_end], [0, height, 0, 0])
    t2 = time.time()
    print(f'Finished in {t2 - t1:0.2f} seconds!')

    tv = sol.t
    xv = sol.y[0, :]
    yv = sol.y[1, :]

    t_step = 0.1
    n = int(np.ceil((t_end - t_start) / t_step))
    sample_t = np.linspace(t_start, t_end, n)
    sample_x = np.interp(sample_t, tv, xv)
    sample_y = np.interp(sample_t, tv, yv)

    color = np.linspace(np.min(tv), np.max(tv), tv.size)
    wave_v = our_height(sample_x, sample_t, speed, wavelength, height, a_b)

    # Create a figure and plot the line on it
    fig1, ax1 = plt.subplots()
    lines = colored_line(sample_x, sample_y, color, ax1, linewidth=1, cmap="plasma")
    colored_line(sample_x, wave_v, color, ax1, linewidth=1, cmap="cividis")
    fig1.colorbar(lines)  # add a color legend

    # Set the axis limits and tick positions
    ax1.set_xlim(np.min(sample_x), np.max(sample_x))
    ax1.set_ylim(min(np.min(sample_y), np.min(wave_v)), max(np.max(sample_y), np.max(wave_v)))

    plt.show()


if __name__ == '__main__':
    main()
