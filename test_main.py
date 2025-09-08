import unittest
from unittest.mock import patch, MagicMock
from calculator import Calculator
from calculator_ui import CalculatorUI

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_numbers(self):
        result = self.calculator.add(5, 3)
        self.assertEqual(result, 8)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_subtract_numbers(self):
        result = self.calculator.subtract(10, 4)
        self.assertEqual(result, 6)
        self.assertEqual(self.calculator.getResult(), 6)

    def test_multiply_numbers(self):
        result = self.calculator.multiply(7, 8)
        self.assertEqual(result, 56)
        self.assertEqual(self.calculator.getResult(), 56)

    def test_divide_numbers(self):
        result = self.calculator.divide(15, 3)
        self.assertEqual(result, 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            self.calculator.divide(10, 0)

    def test_decimal_operations(self):
        result = self.calculator.add(2.5, 3.7)
        self.assertEqual(result, 6.2)
        self.assertEqual(self.calculator.getResult(), 6.2)

    def test_large_number_calculations(self):
        result = self.calculator.add(999999, 1)
        self.assertEqual(result, 1000000)
        self.assertEqual(self.calculator.getResult(), 1000000)

    def test_clear_function(self):
        self.calculator.add(5, 3)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_negative_number_handling(self):
        result = self.calculator.add(-5, 3)
        self.assertEqual(result, -2)
        self.assertEqual(self.calculator.getResult(), -2)

    def test_sequential_operations(self):
        self.calculator.add(5, 3)
        result = self.calculator.subtract(self.calculator.getResult(), 2)
        self.assertEqual(result, 6)
        self.assertEqual(self.calculator.getResult(), 6)

    def test_initial_result_value(self):
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_subtract_negative(self):
        result = self.calculator.subtract(5, -3)
        self.assertEqual(result, 8)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_multiply_negative(self):
        result = self.calculator.multiply(5, -3)
        self.assertEqual(result, -15)
        self.assertEqual(self.calculator.getResult(), -15)

    def test_divide_negative(self):
        result = self.calculator.divide(15, -3)
        self.assertEqual(result, -5)
        self.assertEqual(self.calculator.getResult(), -5)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    @patch('builtins.print')
    def test_addition_operation_ui(self, mock_print, mock_input):
        self.ui.start()
        calls = [call('=== Welcome to Calculator ==='),
                 call('\n--- Calculator Menu ---'),
                 call('1. Addition (+)'),
                 call('2. Subtraction (-)'),
                 call('3. Multiplication (*)'),
                 call('4. Division (/)'),
                 call('5. Clear'),
                 call('6. Exit'),
                 call('Current result: 0.0'),
                 call('5.0 + 3.0 = 8.0'),
                 call('\n--- Calculator Menu ---'),
                 call('1. Addition (+)'),
                 call('2. Subtraction (-)'),
                 call('3. Multiplication (*)'),
                 call('4. Division (/)'),
                 call('5. Clear'),
                 call('6. Exit'),
                 call('Current result: 8.0'),
                 call('Calculator cleared!'),
                 call('\n--- Calculator Menu ---'),
                 call('1. Addition (+)'),
                 call('2. Subtraction (-)'),
                 call('3. Multiplication (*)'),
                 call('4. Division (/)'),
                 call('5. Clear'),
                 call('6. Exit'),
                 call('Current result: 0.0'),
                 call('Thank you for using Calculator!')]
        mock_print.assert_has_calls(calls)

    @patch('builtins.input', side_effect=['2', '10', '4', '6'])
    @patch('builtins.print')
    def test_subtraction_operation_ui(self, mock_print, mock_input):
        self.ui.start()
        self.assertTrue(any("10.0 - 4.0 = 6.0" in str(call) for call in mock_print.call_args_list))

    @patch('builtins.input', side_effect=['3', '7', '8', '6'])
    @patch('builtins.print')
    def test_multiplication_operation_ui(self, mock_print, mock_input):
        self.ui.start()
        self.assertTrue(any("7.0 * 8.0 = 56.0" in str(call) for call in mock_print.call_args_list))

    @patch('builtins.input', side_effect=['4', '15', '3', '6'])
    @patch('builtins.print')
    def test_division_operation_ui(self, mock_print, mock_input):
        self.ui.start()
        self.assertTrue(any("15.0 / 3.0 = 5.0" in str(call) for call in mock_print.call_args_list))

    @patch('builtins.input', side_effect=['4', '10', '0', '6'])
    @patch('builtins.print')
    def test_division_by_zero_ui(self, mock_print, mock_input):
        self.ui.start()
        self.assertTrue(any("Error: Cannot divide by zero" in str(call) for call in mock_print.call_args_list))

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('builtins.print')
    def test_clear_operation_ui(self, mock_print, mock_input):
        self.ui.calculator.add(5, 5)
        self.ui.start()
        self.assertTrue(any("Calculator cleared!" in str(call) for call in mock_print.call_args_list))
        self.assertEqual(self.ui.calculator.getResult(), 0.0)

    @patch('builtins.input', side_effect=['invalid', '6'])
    @patch('builtins.print')
    def test_invalid_input_ui(self, mock_print, mock_input):
        self.ui.start()
        self.assertTrue(any("Invalid choice! Please enter 1-6." in str(call) for call in mock_print.call_args_list))

    @patch('builtins.input', side_effect=['1', 'a', '5', '6'])
    @patch('builtins.print')
    def test_invalid_number_input_ui(self, mock_print, mock_input):
        self.ui.start()
        self.assertTrue(any("Please enter a valid number!" in str(call) for call in mock_print.call_args_list))

    @patch('builtins.input', side_effect=['1', '5', 'b', '6'])
    @patch('builtins.print')
    def test_invalid_second_number_input_ui(self, mock_print, mock_input):
        self.ui.start()
        self.assertTrue(any("Please enter a valid number!" in str(call) for call in mock_print.call_args_list))

if __name__ == '__main__':
    import unittest
    from unittest.mock import patch, MagicMock
    from calculator import Calculator
    from calculator_ui import CalculatorUI
    from unittest import main
    main()