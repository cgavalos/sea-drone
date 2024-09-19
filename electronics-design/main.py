from math import pi

extra = 1000e3
Z_0 = 50
f1 = 14e6 - extra
f2 = 14.15e6 + extra

L_1 = Z_0 / (pi * (f2 - f1))
L_2 = Z_0 * (f2 - f1) / (4 * pi * f2 * f1)
C_1 = (f2 - f1) / (4 * pi * f2 * f1 * Z_0)
C_2 = 1 / (pi * Z_0 * (f2 - f1))

print(f"L_1: {L_1:.2E}, L_2: {L_2:.3E}, C_1: {C_1:.2E}, C_2: {C_2:.2E}")
print(f"L_1: {L_1 / 1e-6:.1f}μH, L_2: {L_2 / 1e-9:.2f}nH, C_1: {C_1 / 1e-12:.1f}pF, C_2: {C_2 / 1e-6:.8f}μF")
print(f"L_1/2: {L_1 / 1e-6 / 2:.2f}μH, L_2: {L_2 / 1e-9:.2f}nH, 2*C_1: {2 * C_1 / 1e-12:.2f}pF, C_2: {C_2 / 1e-6:.8f}μF")