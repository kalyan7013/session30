

from django.contrib import admin
from testapp.models import Student

class StudentAdmin(admin.ModelAdmin):
    list_display = ['Name', 'marks']

admin.site.register(Student, StudentAdmin)
