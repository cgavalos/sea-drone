import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import MultipleLocator

# y values are (0, 1.3), (242, 0.0)
# x values are (0, 0), (675, 180)
_lift_x_pixels = np.array(
    [0, 18, 37, 49, 54, 57, 65, 81, 93, 118, 130, 149, 168, 188, 206, 224, 243, 262, 281, 300, 319, 337, 358, 377,
     395, 414, 433, 452, 471, 489, 506, 512, 525, 546, 564, 583, 602, 621, 643, 659, 675])
_lift_x_deg = _lift_x_pixels * 180 / 675
_lift_y_pixels = np.array(
    [242, 139, 62, 45, 63, 125, 130, 129, 115, 72, 59, 48, 47, 53, 64, 80, 99, 124, 151, 174, 200, 224, 250, 275,
     297, 322, 348, 370, 390, 405, 419, 425, 425, 412, 388, 367, 360, 371, 407, 372, 242])
_lift_y_cl = (242 - _lift_y_pixels) * 1.3 / 242
_lift_nu_x = np.append(_lift_x_deg, (360 - np.flip(_lift_x_deg)))
_lift_nu_y = np.append(_lift_y_cl, -np.flip(_lift_y_cl))
_lift_tu_x = np.append(-np.flip(_lift_nu_x), _lift_nu_x)
_lift_tu_y = np.append(-np.flip(_lift_nu_y), _lift_nu_y)


def lift_coefficient(degrees):
    return np.interp(np.fmod(degrees, 360), _lift_tu_x, _lift_tu_y)


# y values are (0, 2.2), (416, 0.0)
# x values are (0, 0), (691, 180)
_drag_x_pixels = np.array(
    [0, 20, 39, 58, 77, 96, 115, 133, 151, 171, 190, 208, 227, 246, 264, 283, 302, 322, 340, 360, 379, 398, 417, 436,
     455, 474, 494, 512, 531, 550, 570, 588, 608, 628, 647, 666, 685, 691])
_drag_x_deg = _drag_x_pixels * 180 / 691
_drag_y_pixels = np.array(
    [415, 415, 413, 405, 365, 341, 308, 277, 246, 209, 181, 148, 131, 113, 104, 85, 82, 77, 76, 80, 83, 97, 110, 121,
     131, 155, 178, 206, 236, 272, 303, 339, 357, 370, 392, 408, 413, 415])
_drag_y_cl = (416 - _drag_y_pixels) * 2.2 / 416
_drag_nu_x = np.append(_drag_x_deg, (360 - np.flip(_drag_x_deg)))
_drag_nu_y = np.append(_drag_y_cl, np.flip(_drag_y_cl))
_drag_tu_x = np.append(-np.flip(_drag_nu_x), _drag_nu_x)
_drag_tu_y = np.append(np.flip(_drag_nu_y), _drag_nu_y)


def drag_coefficient(degrees):
    return np.interp(np.fmod(degrees, 360), _drag_tu_x, _drag_tu_y)


if __name__ == '__main__':
    def plot_lift():
        fig, ax = plt.subplots(figsize=(10, 8))

        ax.xaxis.set_major_locator(MultipleLocator(10))
        ax.yaxis.set_major_locator(MultipleLocator(0.2))

        ax.xaxis.set_minor_locator(MultipleLocator(5))
        ax.yaxis.set_minor_locator(MultipleLocator(0.1))

        x = np.linspace(0, 180, 3600)
        y = lift_coefficient(x)
        plt.plot(x, y)
        plt.grid(axis="x", which="both")
        plt.grid(axis="y", which="both")
        plt.title('Lift')
        plt.xlabel('Degrees')
        plt.ylabel('$C_L$')


    def plot_drag():
        fig, ax = plt.subplots(figsize=(10, 8))

        ax.xaxis.set_major_locator(MultipleLocator(10))
        ax.yaxis.set_major_locator(MultipleLocator(0.2))

        ax.xaxis.set_minor_locator(MultipleLocator(5))
        ax.yaxis.set_minor_locator(MultipleLocator(0.1))

        x = np.linspace(0, 180, 3600)
        y = drag_coefficient(x)
        plt.plot(x, y)
        plt.grid(axis="x", which="both")
        plt.grid(axis="y", which="both")
        plt.title('Drag')
        plt.xlabel('Degrees')
        plt.ylabel('$C_D$')


    plot_lift()
    plot_drag()
    plt.show()
