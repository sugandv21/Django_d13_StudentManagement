from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('id','name','age','grade','email','created_at')
    search_fields = ('name','email','grade')
    ordering = ('-created_at',)
