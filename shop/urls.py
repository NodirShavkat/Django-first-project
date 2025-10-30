from django.urls import path
from shop.views import home, about, check_age, region

urlpatterns = [
    path('home/', home, name='home'),
    path('about/', about, name='about'),
    path('check-age/<int:age>/', check_age),
    path('region/<str:region_name>/', region, name='region'),
]