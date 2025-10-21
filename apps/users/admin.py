from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.translation import gettext_lazy as _
from .models import User, UserProfile


class UserAdmin(BaseUserAdmin):
    # Fields to be used in displaying the User model
    list_display = ('username', 'full_name', 'email', 'mobile', 'is_admin', 'is_active')
    list_filter = ('is_admin', 'is_active', 'is_superuser')
    search_fields = ('username', 'email', 'mobile')
    ordering = ('username',)
    readonly_fields = ('created_at', 'updated_at')

    # Field structure on the detail view
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        (_('Personal info'), {'fields': ('full_name', 'email', 'mobile')}),
        (_('Permissions'), {'fields': ('is_active', 'is_admin', 'is_superuser', 'groups', 'user_permissions')}),
        (_('Important dates'), {'fields': ('last_login', 'created_at', 'updated_at')}),
    )

    # Fields for add user form
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'full_name', 'email', 'mobile', 'password1', 'password2'),
        }),
    )


admin.site.register(User, UserAdmin)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'dob', 'gender', 'course', 'agree_terms')
    search_fields = ('user__username', 'phone', 'user__email')
