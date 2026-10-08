from django.contrib import admin
from .models import TiffinMeal, Order

# Dono models ko admin panel mein register kar rahe hain
admin.site.register(TiffinMeal)
admin.site.register(Order)