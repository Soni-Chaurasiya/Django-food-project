from django.urls import path
from core.views import home, menu, reservation, contact

urlpatterns = [
    path('', home, name='home'),
    path('menu/', menu, name='menu'),
    path('reservation/', reservation, name='reservation'),
    path('contact/', contact, name='contact'),
]
