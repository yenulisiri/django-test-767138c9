from django.urls import path
from . import views

urlpatterns = [
    path('calculations/', views.CalculationAPIView.as_view(), name='calculation-list'),
    path('calculations/<int:pk>/', views.CalculationDetailAPIView.as_view(), name='calculation-detail'),
    path('calculations/clear/', views.ClearCalculationsAPIView.as_view(), name='calculation-clear'),
]