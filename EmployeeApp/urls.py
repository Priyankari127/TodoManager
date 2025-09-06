from django.urls import path
from . import views

urlpatterns = [

    path('create/', views.create_employee, name='create_employee'),


    path('', views.get_employees, name='get_employees'),                # GET all
    path('<int:pk>/', views.get_employee, name='get_employee'),         # GET one by ID


    path('update/<int:pk>/', views.update_employee, name='update_employee'),


    path('delete/<int:pk>/', views.delete_employee, name='delete_employee'),
]