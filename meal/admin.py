from django.contrib import admin
from meal.models import Category, Food, Sales, SalesItems

admin.site.register(Category)
admin.site.register(Food)
admin.site.register(Sales)
admin.site.register(SalesItems)
