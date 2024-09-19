from math import pi, sqrt

f_1 = 14e6

LC = 1 / (2 * pi * f_1) ** 2
print(f"LC: {LC:0.3e}, sqrt(LC): {sqrt(LC) / 1e-9: 0.3f}nX, sqrt(LC): {sqrt(LC) / 1e-6: 0.6f}μX")
C = 0.01e-6
L = LC / C / 1e-6
print(f"C: {C}μF, L: {L:.4f}μH, L/3: {L / 3:.4f}μH, 2L/3: {2 * L / 3:.4f}μH")

f_z = 13.9e6
RC = 1/(2*pi*f_z)
FC = 0.027e-6
print(RC/FC)

P_L = 25 # W
Vcc = 6 # V
a_1 = P_L * 2 / Vcc
I_M = 4.17 / a_1

print(I_M)

# f = 1/(2pi sqrt(LC))
f = 14e6
LC = 1/(2*pi*f)**2
print(sqrt(LC))

their_resonant = 1/(2*pi*sqrt(49e-9 * 92e-12))
factor = 100e6/their_resonant
print(their_resonant, factor)

our_lc = 1/(2 * pi * f / factor) ** 2
print(our_lc, our_lc / 13e-9)