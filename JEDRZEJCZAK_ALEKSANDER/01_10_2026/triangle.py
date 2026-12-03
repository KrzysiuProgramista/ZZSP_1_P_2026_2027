a = float(input("Enter side a: "))
b = float(input("Enter side b: "))
c = float(input("Enter side c: "))

if a < b + c and b < a + c and c < a + b:
    print("These sides can form a triangle.")
    if a == b == c:
        print("It is equilateral.")
    elif a == b or b == c or a == c:
        print("It is isosceles.")
    else:
        print("It is scalene.")
else:
    print("These sides cannot form a triangle.")
