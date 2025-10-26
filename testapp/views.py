from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Calculation
from .serializers import CalculationSerializer

class CalculationAPIView(APIView):
    """
    API endpoint to perform calculations.
    """
    def post(self, request):
        serializer = CalculationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request):
      """
      List all calculations.
      """
      calculations = Calculation.objects.all()
      serializer = CalculationSerializer(calculations, many=True)
      return Response(serializer.data)

class CalculationDetailAPIView(APIView):
    """
    Retrieve, update or delete a calculation instance.
    """
    def get_object(self, pk):
        try:
            return Calculation.objects.get(pk=pk)
        except Calculation.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)

    def get(self, request, pk, format=None):
        calculation = self.get_object(pk)
        if isinstance(calculation, Response):
            return calculation
        serializer = CalculationSerializer(calculation)
        return Response(serializer.data)

    def put(self, request, pk, format=None):
        calculation = self.get_object(pk)
        if isinstance(calculation, Response):
            return calculation
        serializer = CalculationSerializer(calculation, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk, format=None):
        calculation = self.get_object(pk)
        if isinstance(calculation, Response):
            return calculation
        calculation.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class ClearCalculationsAPIView(APIView):
  """
  API endpoint to clear all calculations.
  """
  def delete(self, request):
    Calculation.objects.all().delete()
    return Response({"message": "All calculations cleared successfully."}, status=status.HTTP_204_NO_CONTENT)