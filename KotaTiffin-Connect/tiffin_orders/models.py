from django.db import models
from django.contrib.auth.models import User

class TiffinMeal(models.Model):
    MEAL_TYPE_CHOICES = [
        ('VEG', 'Vegetarian 🟢'),
        ('NON-VEG', 'Non-Vegetarian 🔴'),
    ]
    
    name = models.CharField(max_length=100) # Jaise: Special Kota Thali, Mini Mess Meal
    description = models.TextField(help_text="Khane mein kya-kya hai (e.g., 4 Roti, Dal, Chawal, Sabzi)")
    price = models.DecimalField(max_digits=6, decimal_places=2) # Price jaise 60.00 ya 120.00
    meal_type = models.CharField(max_length=10, choices=MEAL_TYPE_CHOICES, default='VEG')
    is_available = models.BooleanField(default=True) # Kya aaj yeh tiffin available hai?
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - ₹{self.price}"

class Order(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending ⏳'),
        ('CONFIRMED', 'Confirmed ✅'),
        ('DELIVERED', 'Delivered 🍱'),
        ('CANCELLED', 'Cancelled ❌'),
    ]
    
    # User model se connect kiya (kaun sa student hai)
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    # TiffinMeal se connect kiya (kaun sa tiffin hai)
    tiffin_meal = models.ForeignKey(TiffinMeal, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    delivery_address = models.TextField(help_text="Hostel ka naam aur room number")
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='PENDING')
    ordered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} by {self.student.username} - {self.status}"