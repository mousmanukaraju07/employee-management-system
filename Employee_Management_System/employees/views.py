from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Employee
from .forms import EmployeeForm


# LOGIN
def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('employee_list')

        else:

            messages.error(
                request,
                'Invalid username or password'
            )

    return render(request, 'employees/login.html')


# LOGOUT
@login_required
def logout_view(request):

    if request.method == 'POST':
        logout(request)
        return redirect('login')

    return redirect('employee_list')


# EMPLOYEE LIST / DASHBOARD
@login_required
def employee_list(request):

    search = request.GET.get('search', '')

    employees = Employee.objects.all().order_by('-id')

    if search:

        employees = employees.filter(
            name__icontains=search
        ) | employees.filter(
            employee_id__icontains=search
        )

    total_employees = Employee.objects.count()

    departments = Employee.objects.values(
        'department'
    ).distinct().count()

    return render(
        request,
        'employees/employee_list.html',
        {
            'employees': employees,
            'total_employees': total_employees,
            'departments': departments,
            'search': search
        }
    )


# ADD EMPLOYEE
@login_required
def add_employee(request):

    if request.method == 'POST':

        form = EmployeeForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Employee added successfully!'
            )

            return redirect('employee_list')

    else:

        form = EmployeeForm()

    return render(
        request,
        'employees/add.html',
        {'form': form}
    )


# EDIT EMPLOYEE
@login_required
def edit_employee(request, id):

    employee = get_object_or_404(Employee, id=id)

    if request.method == 'POST':

        form = EmployeeForm(
            request.POST,
            instance=employee
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Employee updated successfully!'
            )

            return redirect('employee_list')

    else:

        form = EmployeeForm(instance=employee)

    return render(
        request,
        'employees/edit.html',
        {
            'form': form,
            'employee': employee
        }
    )


# DELETE EMPLOYEE
@login_required
def delete_employee(request, id):

    if request.method == 'POST':

        employee = get_object_or_404(Employee, id=id)

        employee.delete()

        messages.success(
            request,
            'Employee deleted successfully!'
        )

    return redirect('employee_list')