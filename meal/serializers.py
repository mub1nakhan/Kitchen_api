from rest_framework import serializers
from meal.models import Category, Food, Sales, SalesItems


class CategrySerializer(serializers.ModelSerializer):
    food_count = serializers.IntegerField(read_only=True)
    class Meta:
        model = Category
        fields = "__all__"
        
        
        
class FoodSerializer(serializers.ModelSerializer):
    
    
    class Meta:
        model = Food
        fields = "__all__"
        
class SalesItemsSerializer(serializers.ModelSerializer):
    
    food_detail = FoodSerializer(source='product', read_only=True)
    total_price = serializers.IntegerField(read_only=True)
    class Meta:
        model = SalesItems
        fields = "__all__"   
    
    
         
class SalesSerializer(serializers.ModelSerializer):
    
    items = SalesItemsSerializer(many=True, read_only = True)
    total_items = serializers.IntegerField(read_only = True)
    total_price = serializers.IntegerField(read_only = True)
    
    class Meta:
        model = Sales
        fields = "__all__"