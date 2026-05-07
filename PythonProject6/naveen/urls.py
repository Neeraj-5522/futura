from django.urls import path

from . import views

urlpatterns = [
    path('',views.function1,name='fun'),
    path('first',views.function2,name='fun2')


    ]