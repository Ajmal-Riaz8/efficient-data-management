from django.contrib import admin
from django.urls import path
from core.views import dashboard_home, home, department_list, employee_list, project_list, download_employee_report
from django.urls import path, include

urlpatterns = [
    path('jet/', include('jet.urls', 'jet')),
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('', home, name='home'),
    path('dashboard/', dashboard_home, name='dashboard_home'),  
    path('departments/', department_list, name='department_list'),
    path('employees/', employee_list, name='employee_list'),
    path('projects/', project_list, name='project_list'),
    path('download-report/', download_employee_report, name='download_employee_report'),
    
]
