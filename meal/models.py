from django.db import models
from base.models import BaseModel

class Category(BaseModel):
    name = models.CharField(max_length=255)
    
    
    @property
    def food_count(self):
        return self.foods.count()
    
    
class Food(BaseModel):
    name = models.CharField(max_length=255)
    stock = models.PositiveIntegerField()
    ingredients = models.TextField(null=True, blank=True)
    description = models.CharField(max_length=255, null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="foods")
    price = models.IntegerField()
    image = models.ImageField(upload_to="food/")
    
    
    unit_types = (
        ("dona", "Dona"),
        ("kiloli", "Kiloli"),
        ("portsa", "Portsa")
    )
    unit = models.CharField(max_length=10, default="portsa", choices=unit_types)
    
    status_types = (
        ("Cooking", "pishirilyapti"),
        ("Ready", "tayyor"),
        ("Not_sale", "sotuvda_emas")
    )
    status = models.CharField(max_length=10, choices=status_types, default="Cooking")
    
    
    
    
class SalesItems(BaseModel):
    quantity = models.IntegerField()
    price = models.IntegerField()
    food = models.ForeignKey(Food, on_delete=models.CASCADE)


class Sales(BaseModel):
    customer_name = models.CharField(max_length=222, null=True, blank=True)
    table_number = models.PositiveSmallIntegerField(default=1)
    items = models.ForeignKey(SalesItems, on_delete=models.CASCADE)
    price = models.IntegerField()
    
    