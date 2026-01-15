from django.shortcuts import render,redirect
from payroll.models import *
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from decimal import Decimal


@login_required
def home(req):
    return render(req,'home.html')

def registration(req):
    if req.method=="POST":
        username=req.POST.get('username')
        password=req.POST.get('password')
        confirm_password=req.POST.get('confirm_password')

        if password==confirm_password:
            AuthUserModel.objects.create_user(
            username=username,
            email=req.POST.get('email'),
            companyName=req.POST.get('companyname'),
            password=password,
        )
        return redirect('home')
    return render(req,'registration.html')



def loginPage(req):
    if req.method=="POST":

        Username=req.POST.get("Username")
        Password=req.POST.get("Password")
       

        user = authenticate(req,username=Username,password=Password)

        if user:

            login(req,user)
            messages.success(req,'succesfully Login!')
            return redirect("home")
        else:
            messages.warning(req,'Invalid Your username or password!')
        
    return render(req,"loginPage.html")

def logoutPage(req):
    logout(req)
    return redirect('loginPage')

def salarylist(req):
    salary=SalaryModel.objects.all()
    return render(req,'salarylist.html',{'salary':salary})

def addsalary(req):
    if req.method=="POST":
        basic_salary=req.POST.get('basic_salary')
        hra=req.POST.get('hra')
        bonus=req.POST.get('bonus')
        tax_percentage=req.POST.get('tax_percentage')
        gross_salary=Decimal(basic_salary)+Decimal(hra)+int(bonus)
        net_salary=Decimal(gross_salary)-(Decimal(gross_salary)*int(tax_percentage)/100)

        SalaryModel.objects.create(
            employee_name=req.POST.get('employee_name'),
            employee_photo=req.FILES.get('employee_photo'),
            basic_salary=basic_salary,
            hra=hra,
            bonus=bonus,
            tax_percentage=tax_percentage,
            gross_salary=gross_salary,
            net_salary=net_salary,

        )
        return redirect(req,'salarylist')
    return render(req,'addsalary.html')

def updatesalary(req,id):
    employee=SalaryModel.objects.get(id=id)
    if req.method=="POST":
        basic_salary=req.POST.get('basic_salary')
        hra=req.POST.get('hra')
        bonus=req.POST.get('bonus')
        tax_percentage=req.POST.get('tax_percentage')
        gross_salary=Decimal(basic_salary)+Decimal(hra)+int(bonus)
        net_salary=Decimal(gross_salary)-(Decimal(gross_salary)*int(tax_percentage)/100)

        employee.employee_name=req.POST.get('employee_name')
        if req.FIELS.get('employee_photo'):
            employee.employee_photo=req.FILES.get('employee_photo')
        employee.basic_salary=basic_salary
        employee.hra=hra
        employee.bonus=bonus
        employee.tax_percentage=tax_percentage
        employee.gross_salary=gross_salary
        employee.net_salary=net_salary
        employee.save()
        return redirect('salarylist')
    return render(req,'updatesalary.html',{'employee':employee})
    
def deletsalary(req,id):
    SalaryModel.objects.get(id=id).delete()
    return redirect('salarylist')

def singlesalary(req,id):
    employee=SalaryModel.objects.get(id=id)
    return render(req,'singleemployee.html',{'employee':employee})
       






        




def deletesalary(req,id):
    SalaryModel.objects.get(id=id).delete()
    return redirect('employeelist')












