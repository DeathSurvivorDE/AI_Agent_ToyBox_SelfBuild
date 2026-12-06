from pkg.calculator import Calculator

calc = Calculator()

# Test the precedence bug: 10 - 3 + 2 should be 9 (left-associative)
result = calc.evaluate("10 - 3 + 2")
print(f"10 - 3 + 2 = {result} (expected 9)")

# Test: 2 + 3 * 4 should be 14
result2 = calc.evaluate("2 + 3 * 4")
print(f"2 + 3 * 4 = {result2} (expected 14)")

# Test: 3 * 4 + 5 should be 17
result3 = calc.evaluate("3 * 4 + 5")
print(f"3 * 4 + 5 = {result3} (expected 17)")

# Test: 2 * 3 - 8 / 2 + 5 should be 7
result4 = calc.evaluate("2 * 3 - 8 / 2 + 5")
print(f"2 * 3 - 8 / 2 + 5 = {result4} (expected 7)")

# Test: -3 + 5
result5 = calc.evaluate("-3 + 5")
print(f"-3 + 5 = {result5} (expected 2)")

# Test division by zero
try:
    calc.evaluate("10 / 0")
except ZeroDivisionError as e:
    print(f"10 / 0 raises ZeroDivisionError: {e}")