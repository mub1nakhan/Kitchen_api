from django.shortcuts import render
from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.decorators import action
from meal.models import Category, Food, Sales, SalesItems
from meal.serializers import FoodSerializer, SalesSerializer, CategrySerializer, SalesItemsSerializer


class SalesViewset(viewsets.GenericViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = Sales
    queryset = Sales.objects.all()
    
    
class CategoryViewset(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = CategrySerializer
    queryset = Category.objects.all()
    
class FoodViewset(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = FoodSerializer
    
    queryset = Food.objects.all()

    