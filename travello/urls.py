from django.urls import path
from . import views

urlpatterns = [
    path('travello',views.indexFun, name='index'),
    path('maine',views.maineFun, name='maine')
]