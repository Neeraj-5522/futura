from django.urls import path
from . import views
urlpatterns = [
    path('',views.function,name='index'),
    path('clg_view',views.student_view,name='clg_view'),
    path('clg_edit/<int:id>',views.std_edit,name='edit'),
    path('clg_delete/<int:id>',views.std_delete,name='delete'),
    path('College',views.function2,name='College'),


    ]