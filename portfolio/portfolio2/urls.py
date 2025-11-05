# cyberport/urls.py
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')), # 👈 Directs root URL (/) to the 'core' app's urls.py
]
# core/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('api/data/', views.get_portfolio_data, name='get_data'),
    path('api/contact/', views.submit_contact, name='submit_contact'),
]