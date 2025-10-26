from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation

class CalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculation
        fields = ['id', 'num1', 'num2', 'operation', 'result']

    def validate_operation(self, value):
        allowed_operations = ['add', 'subtract', 'multiply', 'divide']
        if value not in allowed_operations:
            raise serializers.ValidationError("Invalid operation. Allowed operations are: add, subtract, multiply, divide.")
        return value

    def validate(self, data):
        """
        Check that num1 and num2 are present.
        """
        if not ('num1' in data and 'num2' in data):
            raise serializers.ValidationError("Both num1 and num2 are required.")
        return data

    def create(self, validated_data):
        num1 = validated_data['num1']
        num2 = validated_data['num2']
        operation = validated_data['operation']

        try:
            if operation == 'add':
                result = num1 + num2
            elif operation == 'subtract':
                result = num1 - num2
            elif operation == 'multiply':
                result = num1 * num2
            elif operation == 'divide':
                if num2 == 0:
                    raise serializers.ValidationError("Division by zero is not allowed.")
                result = num1 / num2
            else:
                raise serializers.ValidationError("Invalid operation.")

            validated_data['result'] = result
            return Calculation.objects.create(**validated_data)

        except serializers.ValidationError as e:
            raise e
        except Exception as e:
             raise serializers.ValidationError(f"An error occurred during calculation: {str(e)}")