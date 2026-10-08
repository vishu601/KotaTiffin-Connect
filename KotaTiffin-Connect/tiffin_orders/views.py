from django.shortcuts import render, redirect
from .models import TiffinMeal, Order
from django.contrib.auth.decorators import login_required

def tiffin_dashboard(request):
    # Sirf wahi khana uthao jo available hai (is_available=True)
    meals = TiffinMeal.objects.filter(is_available=True)
    return render(request, 'tiffin_orders/dashboard.html', {'meals': meals})

@login_required
def place_order(request, meal_id):
    if request.method == 'POST':
        meal = TiffinMeal.objects.get(id=meal_id)
        address = request.POST.get('address')
        qty = request.POST.get('quantity', 1)
        
        # Naya order database mein save karo
        Order.objects.create(
            student=request.user,
            tiffin_meal=meal,
            quantity=qty,
            delivery_address=address
        )
        return render(request, 'tiffin_orders/order_success.html', {'meal': meal})
        
    return redirect('tiffin_dashboard')