"""
URL configuration for HRsystem project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from hr.views import home, add_department,add_position,add_employee,add_leave,add_payroll,delete_department,delete_position,delete_employee,delete_leave,delete_payroll
    



urlpatterns = [
     path('admin/', admin.site.urls),
    # ================= HOME =====================
    path('', home, name='home'),

    # ================= DEPARTMENT =================
    path('department/add/', add_department, name='add_department'),
    path('department/delete/<int:id>/', delete_department, name='delete_department'),

    # ================= POSITION ===================
    path('position/add/', add_position, name='add_position'),
    path('position/delete/<int:id>/', delete_position, name='delete_position'),

    # ================= EMPLOYEE ===================
    path('employee/add/', add_employee, name='add_employee'),
    path('employee/delete/<int:id>/', delete_employee, name='delete_employee'),

    # ================= LEAVE ======================
    path('leave/add/',add_leave, name='add_leave'),
    path('leave/delete/<int:id>/', delete_leave, name='delete_leave'),

    # ================= PAYROLL ====================
    path('payroll/add/', add_payroll, name='add_payroll'),
    path('payroll/delete/<int:id>/', delete_payroll, name='delete_payroll'),
]



if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)





