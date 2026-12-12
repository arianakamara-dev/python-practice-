print("Slope Calculator")

x1 = float(input("Enter x1: "))
y1 = float(input("Enter y1: "))
x2 = float(input("Enter x2: "))
y2 = float(input("Enter y2: "))

if x1 == x2:
    print("Slope = Undefined (vertical line)")
else:
    m = (y2 - y1) / (x2 - x1)
    b = y1 - (m * x1)
    print("Slope =", m)
    print(f"Equation: y = {m}x + {b}")
