
from django.contrib import admin
from django.urls import path
from payroll.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',home,name='home'),
    path('registration/',registration,name='registration'),
    path('loginPage/',loginPage,name='loginPage'),
    path('logoutPage/',logoutPage,name='logoutPage'),
    path('delete/<int:id>/', deletesalary, name='deletesalary'),
   

]
