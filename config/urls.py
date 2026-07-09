from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.url_view if hasattr(admin.site, 'url_view') else admin.site.urls),
    path('', include('tiffin_orders.urls')),
    path('auth/', include('accounts.urls')), # Accounts routing jod di bhai
]