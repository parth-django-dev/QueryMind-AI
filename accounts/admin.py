from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ['username', 'email', 'first_name', 'last_name', 'is_staff', 'is_active']
    search_fields = ['username', 'email', 'first_name', 'last_name']
    list_filter = ['is_staff', 'is_active', 'is_superuser']
    readonly_fields = ['id', 'updated_at', 'date_joined', 'last_login']
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Contact information', {'fields': ('email',)}),
    )
    fieldsets = UserAdmin.fieldsets + (
        ('Record details', {'fields': ('id', 'updated_at')}),
    )
