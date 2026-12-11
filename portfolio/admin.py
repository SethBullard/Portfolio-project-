from django.contrib import admin

from .models import ContactMessage, Project

admin.site.site_header = "Portfolio administration"


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "display_order")
    list_filter = ("category",)
    search_fields = ("title", "summary", "tools_used")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "submitted_at")
    search_fields = ("name", "email", "message")
    readonly_fields = ("name", "email", "message", "submitted_at")

    def has_add_permission(self, request):
        return False
