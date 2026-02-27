from django.shortcuts import render, redirect
from .models import Department, Position, Employee, Leave, Payroll,HomePageBanner

# ================= HOME ======================
def home(request):
    return render(request, 'home.html', {
        'departments': Department.objects.all(),
        'positions': Position.objects.all(),
        'employees': Employee.objects.all(),
        'leaves': Leave.objects.all(),
        'payrolls': Payroll.objects.all(),
    })
    

def home(request):
    banner = HomePageBanner.objects.first() 
    return render(request, 'home.html', {
        'banner': banner,
        'departments': Department.objects.all(),
        'positions': Position.objects.all(),
        'employees': Employee.objects.all(),
        'leaves': Leave.objects.all(),
        'payrolls': Payroll.objects.all(),
    })



# ================= DEPARTMENT =================
def add_department(request):
    if request.method == 'POST':
        dep_id = request.POST.get('dep_id')
        name = request.POST.get('name')

        if not name:
            return redirect('home')  # or show error message

        department = Department.objects.get(id=dep_id) if dep_id else Department()
        department.name = name
        department.save()

    return redirect('home')


def delete_department(request, id):
    Department.objects.filter(id=id).delete()
    return redirect('home')


# ================= POSITION ===================
def add_position(request):
    if request.method == 'POST':
        pos_id = request.POST.get('pos_id')
        title = request.POST.get('title')

        if not title:
            return redirect('home')

        position = Position.objects.get(id=pos_id) if pos_id else Position()
        position.title = title
        position.save()

    return redirect('home')


def delete_position(request, id):
    Position.objects.filter(id=id).delete()
    return redirect('home')


# ================= EMPLOYEE ===================
def add_employee(request):
    if request.method == 'POST':
        emp_id = request.POST.get('emp_id')
        name = request.POST.get('name')
        email = request.POST.get('email')
        department_id = request.POST.get('department')
        position_id = request.POST.get('position')
        salary = request.POST.get('salary')

        # validate required fields
        if not name or not email or not department_id or not position_id or not salary:
            return redirect('home')  # or show error

        employee = Employee.objects.get(id=emp_id) if emp_id else Employee()
        employee.name = name
        employee.email = email
        employee.department_id = department_id
        employee.position_id = position_id
        employee.salary = salary
        employee.save()

    return redirect('home')


def delete_employee(request, id):
    Employee.objects.filter(id=id).delete()
    return redirect('home')


# ================= LEAVE ======================
def add_leave(request):
    if request.method == 'POST':
        leave_id = request.POST.get('leave_id')
        employee_id = request.POST.get('employee')
        leave_type = request.POST.get('leave_type')
        days = request.POST.get('days')

        if not employee_id or not leave_type or not days:
            return redirect('home')

        leave = Leave.objects.get(id=leave_id) if leave_id else Leave()
        leave.employee_id = employee_id
        leave.leave_type = leave_type
        leave.days = days
        leave.save()

    return redirect('home')


def delete_leave(request, id):
    Leave.objects.filter(id=id).delete()
    return redirect('home')


# ================= PAYROLL ====================
def add_payroll(request):
    if request.method == 'POST':
        pay_id = request.POST.get('pay_id')
        employee_id = request.POST.get('employee')
        month = request.POST.get('month')
        amount = request.POST.get('amount')

        if not employee_id or not month or not amount:
            return redirect('home')

        payroll = Payroll.objects.get(id=pay_id) if pay_id else Payroll()
        payroll.employee_id = employee_id
        payroll.month = month
        payroll.amount = amount
        payroll.save()

    return redirect('home')


def delete_payroll(request, id):
    Payroll.objects.filter(id=id).delete()
    return redirect('home')
