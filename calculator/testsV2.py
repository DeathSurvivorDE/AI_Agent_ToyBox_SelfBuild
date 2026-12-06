# testsV2.py - Enhanced test suite for Calculator App
"""
Comprehensive test cases for the calculator application, covering:
- All original test cases (regression testing)
- Edge cases (empty input, whitespace, division by zero)
- Negative numbers and float results
- Invalid tokens and malformed expressions
- Operator precedence with complex expressions
- Single-number expressions
- Multiple spaces handling
"""
import unittest
from pkg.calculator import Calculator


class TestCalculatorV2(unittest.TestCase):
    def setUp(self) -> None:
        self.calc = Calculator()

    # --- Original test cases (regression) ---
    def test_addition(self) -> None:
        result = self.calc.evaluate("3 + 5")
        self.assertEqual(result, 8)

    def test_subtraction(self) -> None:
        result = self.calc.evaluate("10 - 4")
        self.assertEqual(result, 6)

    def test_multiplication(self) -> None:
        result = self.calc.evaluate("3 * 4")
        self.assertEqual(result, 12)

    def test_division(self) -> None:
        result = self.calc.evaluate("10 / 2")
        self.assertEqual(result, 5)

    def test_nested_expression(self) -> None:
        result = self.calc.evaluate("3 * 4 + 5")
        self.assertEqual(result, 17)

    def test_complex_expression(self) -> None:
        result = self.calc.evaluate("2 * 3 - 8 / 2 + 5")
        self.assertEqual(result, 7)

    def test_empty_expression(self) -> None:
        result = self.calc.evaluate("")
        self.assertIsNone(result)

    def test_invalid_operator(self) -> None:
        with self.assertRaises(ValueError):
            self.calc.evaluate("$ 3 5")

    def test_not_enough_operands(self) -> None:
        with self.assertRaises(ValueError):
            self.calc.evaluate("+ 3")

    # --- Additional edge case tests ---

    def test_whitespace_only_expression(self) -> None:
        """Test that expression with only whitespace returns None."""
        result = self.calc.evaluate("   ")
        self.assertIsNone(result)

    def test_single_number(self) -> None:
        """Test that a single number evaluates to itself."""
        result = self.calc.evaluate("42")
        self.assertEqual(result, 42)

    def test_negative_number_as_operand(self) -> None:
        """Test negative numbers as operands (e.g., -3 + 5)."""
        result = self.calc.evaluate("-3 + 5")
        self.assertEqual(result, 2)

    def test_float_result(self) -> None:
        """Test division resulting in a float (7 / 2 = 3.5)."""
        result = self.calc.evaluate("7 / 2")
        self.assertEqual(result, 3.5)

    def test_division_by_zero(self) -> None:
        """Test that division by zero raises ZeroDivisionError."""
        with self.assertRaises(ZeroDivisionError):
            self.calc.evaluate("10 / 0")

    def test_multiple_spaces_between_tokens(self) -> None:
        """Test that multiple spaces between tokens are handled correctly."""
        result = self.calc.evaluate("3   +   5")
        self.assertEqual(result, 8)

    def test_invalid_token(self) -> None:
        """Test that invalid tokens raise ValueError."""
        with self.assertRaises(ValueError):
            self.calc.evaluate("3 % 5")

    def test_expression_ending_with_operator(self) -> None:
        """Test that expression ending with operator raises ValueError."""
        with self.assertRaises(ValueError):
            self.calc.evaluate("3 +")

    def test_expression_starting_with_operator(self) -> None:
        """Test that expression starting with binary operator raises ValueError."""
        with self.assertRaises(ValueError):
            self.calc.evaluate("* 3 5")

    def test_negative_result(self) -> None:
        """Test subtraction resulting in negative number."""
        result = self.calc.evaluate("3 - 10")
        self.assertEqual(result, -7)

    def test_modern_precedence(self) -> None:
        """Test operator precedence: multiplication before addition."""
        result = self.calc.evaluate("2 + 3 * 4")
        self.assertEqual(result, 14)  # 3*4=12, then 2+12=14

    def test_right_associative_precedence(self) -> None:
        """Test complex precedence chain."""
        result = self.calc.evaluate("10 - 3 + 2")
        # Left-to-right for same precedence: (10-3)+2 = 9
        self.assertEqual(result, 9)

    def test_large_numbers(self) -> None:
        """Test with large numbers."""
        result = self.calc.evaluate("1000000 + 2000000")
        self.assertEqual(result, 3000000)

    def test_floating_point_input(self) -> None:
        """Test with floating point numbers."""
        result = self.calc.evaluate("3.5 + 2.5")
        self.assertEqual(result, 6.0)

    def test_mixed_integer_and_float(self) -> None:
        """Test mixed integer and float operations."""
        result = self.calc.evaluate("2 + 3.5")
        self.assertEqual(result, 5.5)

    def test_double_negative(self) -> None:
        """Test --5 (double negative, treated as two tokens)."""
        # Note: "--5" splits to ["--5"] which is not a valid float
        # This tests how the calculator handles edge cases
        try:
            result = self.calc.evaluate("--5")
            # If it doesn't raise, check the result
            self.assertIsInstance(result, float)
        except ValueError:
            # It's OK if this raises ValueError for invalid token
            pass


if __name__ == "__main__":
    unittest.main()