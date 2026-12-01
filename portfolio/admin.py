from django.contrib import admin

from .models import ContactMessage, Education, Experience, Profile, Project, Skill

admin.site.site_header = 'Admin Portofóliu'
admin.site.site_title = 'Admin Portofóliu'
admin.site.index_title = 'Dashboard'


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'title', 'email', 'phone')

    def has_add_permission(self, request):
        # Permite perfil ida de'it
        return not Profile.objects.exists() and super().has_add_permission(request)


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ('institution', 'level', 'start_year', 'end_year')
    search_fields = ('institution', 'level')


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'percentage')
    list_editable = ('percentage',)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'technologies', 'link', 'created_at')
    search_fields = ('name', 'technologies')


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('position', 'organization', 'start_date', 'end_date')


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at', 'is_read')
    list_filter = ('is_read', 'created_at')
    list_editable = ('is_read',)
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('name', 'email', 'subject', 'message', 'created_at')

    def has_add_permission(self, request):
        return False