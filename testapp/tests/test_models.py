from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_calculation_model_creation(self):
        """Test that a Calculation object can be created successfully."""
        calculation = Calculation.objects.create(num1=5.0, num2=2.0, operation='add', result=7.0)
        self.assertEqual(calculation.num1, 5.0)
        self.assertEqual(calculation.num2, 2.0)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 7.0)
        self.assertIsNotNone(calculation.timestamp)

    def test_calculation_model_str_method(self):
        """Test the string representation of the Calculation object."""
        calculation = Calculation.objects.create(num1=5.0, num2=2.0, operation='add', result=7.0)
        self.assertEqual(str(calculation), "5.0 add 2.0 = 7.0")

    def test_calculation_result_can_be_null(self):
        """Test that the result field can be null during creation."""
        calculation = Calculation.objects.create(num1=5.0, num2=2.0, operation='add')
        self.assertIsNone(calculation.result)