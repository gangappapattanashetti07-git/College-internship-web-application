from django.contrib import admin
from .models import Student

class StudentAdmin(admin.ModelAdmin):
    list_display=(
        'id',
        'first_name',
        'last_name',
        'email',
        'phone',
        'gender',
        'date_of_birth',
        'course',
        'year',
        'address'
    )
admin.site.register(Student,StudentAdmin)