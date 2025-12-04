from sympy import *
from sympy.solvers import solve

x, y = symbols('x, y')
eq = '(x+1)*(x-4)**2/(x**2)=y'
parts = [p.strip() for p in eq.split('=')]
equation = Eq(eval(parts[0]), eval(parts[1]))

gx = 20
gy = 20
scalex = 4
scaley = 1

W = gx * scalex * 2 + 1
H = gy * scaley * 2 + 1

cx = (W - 1) // 2
cy = (H - 1) // 2

grid = [[" " for _ in range(W)] for _ in range(H)]

for i in range(H):
    grid[i][cx] = "|"
for j in range(W):
    grid[cy][j] = "-"
grid[cy][cx] = "+"

for rx in range(-gx * scalex, gx * scalex + 1):
    real_x = rx / scalex
    sols = solve(equation.subs(x, real_x), y)
    if len(sols) != 1:
        continue
    real_y = sols[0]
    py = int(round(-real_y * scaley + cy,1))
    px = int(rx + cx)
    if 0 <= px < W and 0 <= py < H:
        grid[py][px] = "."
        # print(current)
        # print((x1,y1))
        # print('given x={}, y={}'.format(x1,solve(equation.subs(x,x1),y)))
# print(grid)

for row in grid:
    print("".join(row))
