ft = 0.3048 # m
inch = ft / 12

T = 8.625 * inch
L = 1.5 * ft
C = 9.031 * inch
Ca = 3.496 * inch
I = 2 * inch

total_length = T - I + L - I + C - I + L - I + Ca

print(f'Total length: {total_length:.2f} meters')
print(f'Outer diameter: {4.5 * inch:.2f} meters')