from django.db import models
from django.shortcuts import render
from django.urls import path
from django.http import HttpResponse

class Department(models.Model):
    department_name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)

    def __str__(self):
        return self.department_name

class Employee(models.Model):
    first_name = models.CharField(max_length=50, default="Saleha")
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

def saleha_employee_list(request):
    employees = Employee.objects.all()
    departments = Department.objects.all()
    
    context = {
        'employees': employees,
        'departments': departments,
        'total_employees': employees.count(),
        'page_owner': 'Saleha'
    }
    return render(request, 'employees/list.html', context)

def saleha_department_detail(request, dept_id):
    department = Department.objects.get(id=dept_id)
    employees = department.employee_set.all()
    
    context = {
        'department': department,
        'employees': employees,
    }
    return render(request, 'departments/detail.html', context)

def saleha_profile(request):
    saleha_data = Employee.objects.filter(first_name='Saleha').first()
    if saleha_data:
        return HttpResponse(f"Welcome to {saleha_data.first_name}'s Profile. Department: {saleha_data.department.department_name}")
    else:
        return HttpResponse("Saleha's profile not found.")

urlpatterns = [
    path('employees/', saleha_employee_list, name='employee-list'),
    path('departments/<int:dept_id>/', saleha_department_detail, name='department-detail'),
    path('profile/saleha/', saleha_profile, name='saleha-profile'),
]
