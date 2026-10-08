from django.urls import path
from . import views

urlpatterns = [
    path('', views.tiffin_dashboard, name='tiffin_dashboard'),
    path('order/<int:meal_id>/', views.place_order, name='place_order'),
]