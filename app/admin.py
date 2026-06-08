from django.contrib import admin

# Register your models here.
from .models import Program, Student, Fee
admin.site.register(Program)
admin.site.register(Student)
admin.site.register(Fee)