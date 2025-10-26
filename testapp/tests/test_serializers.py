from django.test import TestCase
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.valid_data = {'num1': 5.0, 'num2': 2.0, 'operation': 'add'}
        self.invalid_data = {'num1': 5.0, 'num2': 2.0, 'operation': 'invalid'}

    def test_calculation_serializer_valid_data(self):
        """Test that the serializer correctly validates and saves valid data."""
        serializer = CalculationSerializer(data=self.valid_data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.num1, 5.0)
        self.assertEqual(calculation.num2, 2.0)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 7.0)

    def test_calculation_serializer_invalid_operation(self):
        """Test that the serializer raises a ValidationError for invalid operation."""
        serializer = CalculationSerializer(data=self.invalid_data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('operation', serializer.errors)

    def test_calculation_serializer_missing_num1(self):
        """Test serializer with missing num1 field."""
        data = {'num2': 2.0, 'operation': 'add'}
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)
        self.assertEqual(serializer.errors['non_field_errors'][0], 'Both num1 and num2 are required.')

    def test_calculation_serializer_divide_by_zero(self):
        """Test serializer for division by zero."""
        data = {'num1': 5.0, 'num2': 0.0, 'operation': 'divide'}
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)
        self.assertEqual(serializer.errors['non_field_errors'][0], 'Division by zero is not allowed.')

    def test_calculation_serializer_string_input(self):
        """Test serializer with string input for num1"""
        data = {'num1': "abc", 'num2': 1.0, 'operation': 'add'}
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('num1', serializer.errors)