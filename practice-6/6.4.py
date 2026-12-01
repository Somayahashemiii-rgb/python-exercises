points = []

for i in range(1, 6):
    point = int(input(f"Give points from judge {i}: "))
    points.append(point)

total = sum(points) - max(points) - min(points)

print("Total points are:", total)