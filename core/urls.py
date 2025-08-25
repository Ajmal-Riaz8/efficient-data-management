from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from .views import CustomLoginView
from django.contrib import admin
from .views import download_employee_report
urlpatterns = [
    path('admin/', admin.site.urls),  
    path('admin/dashboard/', views.custom_dashboard, name='custom_dashboard'),

    path('', views.home, name='home'),

    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),

    path('dashboard/', views.dashboard_home, name='dashboard_home'),

    path('departments/', views.department_list, name='department_list'),
    path('employees/', views.employee_list, name='employee_list'),
    path('projects/', views.project_list, name='project_list'),

    path('download-report/', views.download_employee_report, name='download_employee_report'),
]
