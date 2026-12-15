
import numpy as np
import matplotlib.pyplot as plt
print("===== EQUATION GRAPHING SYSTEM =====")
print("1. Linear Equation")
print("2. Quadratic Equation")
choice = int(input("Choose equation type (1 or 2): "))
x = np.linspace(-10, 10, 400)
if choice == 1:
    print("\nLINEAR EQUATION: y = mx + c")
    m = float(input("Enter slope (m): "))
    c = float(input("Enter constant (c): "))
    y = m * x + c
    equation = f"y = {m}x + {c}"
elif choice == 2:
    print("\nQUADRATIC EQUATION: y = ax² + bx + c")
    a = float(input("Enter coefficient a: "))
    b = float(input("Enter coefficient b: "))
    c = float(input("Enter constant c: "))
    if a == 0:
        print("Error: a cannot be zero in a quadratic equation.")
    else:
        y = a * x**2 + b * x + c
        equation = f"y = {a}x² + {b}x + {c}"
else:
    print("Invalid choice. Please choose 1 or 2.")
    exit()
if choice == 1 or a != 0:
    plt.figure(figsize=(9, 6))
    plt.plot(x, y, color="blue", label=equation)
    plt.axhline(0, color="black", linewidth=1)
    plt.axvline(0, color="black", linewidth=1)
    plt.title("Equation Graph")
    plt.xlabel("X values")
    plt.ylabel("Y values")
    plt.grid(True)
    plt.legend()
    plt.show()