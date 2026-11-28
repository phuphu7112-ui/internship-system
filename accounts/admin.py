from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, InternshipRequest

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Internship details', {'fields': ('student_id', 'faculty')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Internship details', {'fields': ('student_id', 'faculty')}),
    )

@admin.register(InternshipRequest)
class InternshipRequestAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'position', 'student', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('company_name', 'position', 'student__username')
