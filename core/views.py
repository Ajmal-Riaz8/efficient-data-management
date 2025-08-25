from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
import pandas as pd
from .models import Department, Employee, Project
from django.contrib.auth.views import LoginView
from django.contrib.auth.forms import AuthenticationForm
def home(request):
    total_departments = Department.objects.count()
    total_employees = Employee.objects.count()
    total_projects = Project.objects.count()

    context = {
        'total_departments': total_departments,
        'total_employees': total_employees,
        'total_projects': total_projects,
    }
    return render(request, 'core/home.html', context)

class CustomLoginView(LoginView):
    template_name = 'registration/login.html'
    authentication_form = AuthenticationForm

    def get_success_url(self):
        return '/dashboard/'  

def is_admin(user):
    return user.is_authenticated and user.role == 'admin'

def is_manager(user):
    return user.is_authenticated and user.role == 'manager'

def is_employee(user):
    return user.is_authenticated and user.role == 'employee'

@login_required
def dashboard_home(request):
    total_departments = Department.objects.count()
    total_employees = Employee.objects.count()
    total_projects = Project.objects.count()

    context = {
        'total_departments': total_departments,
        'total_employees': total_employees,
        'total_projects': total_projects,
    }
    return render(request, 'core/home.html', context)

@login_required
@user_passes_test(is_admin)
def custom_dashboard(request):
    context = {
        'departments_count': Department.objects.count(),
        'employees_count': Employee.objects.count(),
        'projects_count': Project.objects.count(),
    }
    return render(request, 'core/custom_dashboard.html', context)

@login_required
def department_list(request):
    departments = Department.objects.all()
    return render(request, 'core/department_list.html', {'departments': departments})

@login_required
def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'core/employee_list.html', {'employees': employees})

@login_required
def project_list(request):
    projects = Project.objects.all()
    return render(request, 'core/project_list.html', {'projects': projects})

import csv
from django.http import HttpResponse
from .models import Employee  

@login_required
def download_employee_report(request):
    employees = Employee.objects.all()
    data = employees.values('id', 'name', 'email', 'department__name', 'date_joined')

    df = pd.DataFrame(data)
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="employee_report.csv"'
    df.to_csv(path_or_buf=response, index=False)

    return response
