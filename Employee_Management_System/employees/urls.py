from django.urls import path
from . import views

urlpatterns = [

    path('', views.employee_list, name='employee_list'),

    path('login/', views.login_view, name='login'),

    path('logout/', views.logout_view, name='logout'),

    path('add/', views.add_employee, name='add_employee'),

    path('edit/<int:id>/', views.edit_employee, name='edit_employee'),

    path('delete/<int:id>/', views.delete_employee, name='delete_employee'),

]