from sympy import *

file = open("input.txt","r")
lines = file.read().split("\n")
# Part 1
locations = []
speeds = []
for line in lines:
    locations.append([int(x) for x in line.split("@")[0].strip().split(", ")])
    speeds.append([int(x) for x in line.split("@")[1].strip().split(", ")])

total = 0
for i in range(len(lines)):
    for j in range(i+1,len(lines)):
        x1 = locations[i][0]
        y1 = locations[i][1]
        x2 = x1 + speeds[i][0]
        y2 = y1 + speeds[i][1]
        x3 = locations[j][0]
        y3 = locations[j][1]
        x4 = x3 + speeds[j][0]
        y4 = y3 + speeds[j][1]
        if (x1-x2)*(y3-y4) != (y1-y2)*(x3-x4):
            Px = ((x1*y2-y1*x2)*(x3-x4) - (x1-x2)*(x3*y4-y3*x4)) / ((x1-x2)*(y3-y4) - (y1-y2)*(x3-x4))
            Py = ((x1*y2-y1*x2)*(y3-y4) - (y1-y2)*(x3*y4-y3*x4)) / ((x1-x2)*(y3-y4) - (y1-y2)*(x3-x4))
            mi = 200000000000000
            ma = 400000000000000
            if mi <= Px <= ma and mi <= Py <= ma:
                if ((x1 < Px and x2 > x1) or (x1 > Px and x2 < x1)) and \
                    ((x3 < Px and x4 > x3) or (x3 > Px and x4 < x3)):
                    total += 1
print(total)

# Part 2
x, y, z, vx, vy, vz, t1, t2, t3 = symbols('x y z vx vy vz t1 t2 t3')
eq1 = Eq(x + t1 * vx, locations[0][0] + t1 * speeds[0][0])
eq2 = Eq(y + t1 * vy, locations[0][1] + t1 * speeds[0][1])
eq3 = Eq(z + t1 * vz, locations[0][2] + t1 * speeds[0][2])
eq4 = Eq(x + t2 * vx, locations[1][0] + t2 * speeds[1][0])
eq5 = Eq(y + t2 * vy, locations[1][1] + t2 * speeds[1][1])
eq6 = Eq(z + t2 * vz, locations[1][2] + t2 * speeds[1][2])
eq7 = Eq(x + t3 * vx, locations[2][0] + t3 * speeds[2][0])
eq8 = Eq(y + t3 * vy, locations[2][1] + t3 * speeds[2][1])
eq9 = Eq(z + t3 * vz, locations[2][2] + t3 * speeds[2][2])
solution = solve(
    [eq1, eq2, eq3, eq4, eq5, eq6, eq7, eq8, eq9],
    (x, y, z, vx, vy, vz, t1, t2, t3),
    dict=True
)
print(solution[0][x]+solution[0][y]+solution[0][z])
