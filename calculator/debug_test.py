from pkg.calculator import Calculator

calc = Calculator()
print("Testing -3 + 5:")
try:
    result = calc.evaluate("-3 + 5")
    print(f"Result: {result}")
except Exception as e:
    print(f"Error: {e}")

print("\nTesting --5:")
try:
    result = calc.evaluate("--5")
    print(f"Result: {result}")
except Exception as e:
    print(f"Error: {e}")

print("\nTesting - 3 5:")
try:
    result = calc.evaluate("- 3 5")
    print(f"Result: {result}")
except Exception as e:
    print(f"Error: {e}")