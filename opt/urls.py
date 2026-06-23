from django.urls import path
from .views import index, register, verify_otp, dash

urlpatterns = [
    path('', index, name='index'),
    path('/login', register, name='login'),
    path('verify', verify_otp, name='verify_otp'),
    path('/dashboard',dash, name='dashboard'),
]
