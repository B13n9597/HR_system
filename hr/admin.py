from django.contrib import admin
from .models import *
from .models import HomePageBanner


admin.site.register(Department)
admin.site.register(Position)
admin.site.register(Employee)
admin.site.register(Leave)
admin.site.register(Payroll)
admin.site.register(HomePageBanner)

