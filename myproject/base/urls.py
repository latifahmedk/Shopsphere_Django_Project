from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add_products/', views.add_products, name='add_products'),
    path('cart/', views.cart, name='cart'),
    path('addtocart/<int:pk>/', views.addtocart, name='addtocart'),
    path('increase/<int:pk>/', views.increase, name='increase'),
    path('decrease/<int:pk>/', views.decrease, name='decrease'),
    path('remove/<int:pk>/', views.remove, name='remove'),
]
