import math

deg_to_rad = math.pi / 180

low_fov = 5 * deg_to_rad
high_fov = 20 * deg_to_rad

b_max = math.pi / 2 + low_fov
theta = b_max / 2

b_min = math.pi / 2 - high_fov
a_max = 2 * theta - b_min
Y = math.tan(a_max) / math.tan(theta)
d = 4  # in
h = Y * d / (1 - Y)

print(f'theta = {theta / deg_to_rad:.2f}deg')
print(f'h = {h:.2f}in')
print(f'a_max = {a_max / deg_to_rad:.2f}')
