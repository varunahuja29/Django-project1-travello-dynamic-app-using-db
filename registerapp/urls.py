from django.urls import path
from . import views

urlpatterns = [
    path('register',views.registerFun, name='register'),
    path('login',views.loginFun, name='login'),
    path('logout',views.logoutFun, name='logout')
]