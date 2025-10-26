import time
from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation
import json

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)  # Authenticate the client
        self.calculation_list_url = reverse('calculation-list')
        self.clear_calculations_url = reverse('calculation-clear')

    def test_calculation_api_view_post_add_positive(self):
        """FR_ADD_001_POS: Test addition with positive numbers."""
        data = {'num1': 5.2, 'num2': 2.3, 'operation': 'add'}
        response = self.client.post(self.calculation_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 7.5)

    def test_calculation_api_view_post_mixed_signs(self):
        """FR_ADD_002_POS: Test addition with mixed signs and zero."""
        data1 = {'num1': -10.5, 'num2': 0.0, 'operation': 'add'}
        response1 = self.client.post(self.calculation_list_url, data1, format='json')
        self.assertEqual(response1.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response1.data['result'], -10.5)

        data2 = {'num1': 7.8, 'num2': -3.2, 'operation': 'add'}
        response2 = self.client.post(self.calculation_list_url, data2, format='json')
        self.assertEqual(response2.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response2.data['result'], 4.6)

    def test_calculation_api_view_post_invalid_input(self):
        """FR_ADD_003_NEG: Test rejection of non-numeric input."""
        data1 = {'num1': "abc", 'num2': 1.0, 'operation': 'add'}
        response1 = self.client.post(self.calculation_list_url, data1, format='json')
        self.assertEqual(response1.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response1.data)

        data2 = {'num1': 1.0, 'num2': True, 'operation': 'add'}
        response2 = self.client.post(self.calculation_list_url, data2, format='json')
        self.assertEqual(response2.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response2.data)

    def test_calculation_api_view_post_missing_parameters(self):
        """FR_ADD_004_NEG: Test rejection of missing parameters."""
        data1 = {'num1': 5.0, 'operation': 'add'}
        response1 = self.client.post(self.calculation_list_url, data1, format='json')
        self.assertEqual(response1.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('non_field_errors', response1.data)

        data2 = {'num2': 2.5, 'operation': 'add'}
        response2 = self.client.post(self.calculation_list_url, data2, format='json')
        self.assertEqual(response2.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('non_field_errors', response2.data)

    def test_calculation_api_view_post_subtract_positive(self):
        """SUBTRACT-POS-001: Test subtraction with positive numbers."""
        data = {'num1': 15.75, 'num2': 7.25, 'operation': 'subtract'}
        response = self.client.post(self.calculation_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 8.5)

    def test_calculation_api_view_post_subtract_mixed_signs(self):
        """SUBTRACT-POS-002: Test subtraction with mixed signs and zero."""
        data1 = {'num1': -5.0, 'num2': 10.0, 'operation': 'subtract'}
        response1 = self.client.post(self.calculation_list_url, data1, format='json')
        self.assertEqual(response1.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response1.data['result'], -15.0)

        data2 = {'num1': 0.0, 'num2': -3.7, 'operation': 'subtract'}
        response2 = self.client.post(self.calculation_list_url, data2, format='json')
        self.assertEqual(response2.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response2.data['result'], 3.7)

    def test_calculation_api_view_post_subtract_invalid_input(self):
        """SUBTRACT-NEG-001: Test rejection of non-numeric input for subtraction."""
        data = {'num1': 'invalid_text', 'num2': 10.0, 'operation': 'subtract'}
        response = self.client.post(self.calculation_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

    def test_calculation_api_view_post_subtract_missing_parameters(self):
        """SUBTRACT-NEG-002: Test rejection of missing parameters for subtraction."""
        data = {'num1': 50.0, 'operation': 'subtract'}
        response = self.client.post(self.calculation_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('non_field_errors', response.data)

    def test_calculation_api_view_post_multiply_positive(self):
        """MUL_POS_001: Test multiplication with positive numbers."""
        data = {'num1': 5.5, 'num2': 2.0, 'operation': 'multiply'}
        response = self.client.post(self.calculation_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 11.0)

    def test_calculation_api_view_post_multiply_mixed_signs(self):
        """MUL_POS_002: Test multiplication with zero and negative numbers."""
        data = {'num1': -7.2, 'num2': 0.0, 'operation': 'multiply'}
        response = self.client.post(self.calculation_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 0.0)

    def test_calculation_api_view_post_multiply_missing_parameters(self):
        """MUL_NEG_001: Test rejection of missing parameters for multiplication."""
        data = {'num2': 3.0, 'operation': 'multiply'}
        response = self.client.post(self.calculation_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('non_field_errors', response.data)

    def test_calculation_api_view_post_multiply_invalid_input(self):
        """MUL_NEG_002: Test rejection of non-numeric input for multiplication."""
        data = {'num1': 'abc', 'num2': 2.5, 'operation': 'multiply'}
        response = self.client.post(self.calculation_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

    def test_calculation_api_view_post_divide_positive(self):
        """DIV-FR-001: Test division with positive numbers."""
        data = {'num1': 10.5, 'num2': 2.0, 'operation': 'divide'}
        response = self.client.post(self.calculation_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 5.25)

    def test_calculation_api_view_post_divide_mixed_signs(self):
        """DIV-FR-002: Test division with mixed signs and zero."""
        data1 = {'num1': -7.5, 'num2': 2.5, 'operation': 'divide'}
        response1 = self.client.post(self.calculation_list_url, data1, format='json')
        self.assertEqual(response1.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response1.data['result'], -3.0)

        data2 = {'num1': 0.0, 'num2': 5.0, 'operation': 'divide'}
        response2 = self.client.post(self.calculation_list_url, data2, format='json')
        self.assertEqual(response2.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response2.data['result'], 0.0)

    def test_calculation_api_view_post_divide_by_zero(self):
        """DIV-FR-003: Test rejection of division by zero."""
        data = {'num1': 10.0, 'num2': 0.0, 'operation': 'divide'}
        response = self.client.post(self.calculation_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('non_field_errors', response.data)
        self.assertEqual(response.data['non_field_errors'][0], 'Division by zero is not allowed.')

    def test_calculation_api_view_post_divide_invalid_input(self):
        """DIV-FR-004: Test rejection of non-numeric input for division."""
        data1 = {'num1': 'abc', 'num2': 2.0, 'operation': 'divide'}
        response1 = self.client.post(self.calculation_list_url, data1, format='json')
        self.assertEqual(response1.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response1.data)

        data2 = {'num1': 5.0, 'num2': 'xyz', 'operation': 'divide'}
        response2 = self.client.post(self.calculation_list_url, data2, format='json')
        self.assertEqual(response2.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response2.data)

    def test_clear_calculations_api_view_delete(self):
        """Test clearing all calculations."""
        Calculation.objects.create(num1=1.0, num2=2.0, operation='add', result=3.0)
        Calculation.objects.create(num1=4.0, num2=5.0, operation='subtract', result=-1.0)
        self.assertEqual(Calculation.objects.count(), 2)

        response = self.client.delete(self.clear_calculations_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_calculation_list_api_view_get(self):
      """Test listing all calculations"""
      Calculation.objects.create(num1=1.0, num2=2.0, operation='add', result=3.0)
      response = self.client.get(self.calculation_list_url)
      self.assertEqual(response.status_code, status.HTTP_200_OK)
      self.assertEqual(len(response.data), 1)
      self.assertEqual(response.data[0]['num1'], 1.0)

    def test_calculation_detail_api_view_get(self):
      """Test retrieving a single calculation"""
      calculation = Calculation.objects.create(num1=1.0, num2=2.0, operation='add', result=3.0)
      url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
      response = self.client.get(url)
      self.assertEqual(response.status_code, status.HTTP_200_OK)
      self.assertEqual(response.data['num1'], 1.0)

    def test_calculation_detail_api_view_put(self):
      """Test updating a single calculation"""
      calculation = Calculation.objects.create(num1=1.0, num2=2.0, operation='add', result=3.0)
      url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
      data = {'num1': 4.0, 'num2': 5.0, 'operation': 'multiply'}
      response = self.client.put(url, data, format='json')
      self.assertEqual(response.status_code, status.HTTP_200_OK)
      self.assertEqual(response.data['num1'], 4.0)

    def test_calculation_detail_api_view_delete(self):
      """Test deleting a single calculation"""
      calculation = Calculation.objects.create(num1=1.0, num2=2.0, operation='add', result=3.0)
      url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
      response = self.client.delete(url)
      self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
      self.assertEqual(Calculation.objects.count(), 0)

    def test_api_performance(self):
        """Verify that API operations complete within 1 second."""
        start_time = time.time()
        data = {'num1': 10, 'num2': 20, 'operation': 'add'}
        response = self.client.post(self.calculation_list_url, data, format='json')
        end_time = time.time()
        duration = end_time - start_time

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(duration <= 1, f"API duration was {duration:.2f}s, which exceeds 1 second.")