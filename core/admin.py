from django.contrib import admin
from .models import Service, Subscribe


class SubscribeInline(admin.TabularInline):
    model = Subscribe
    extra = 0
    fields = ("full_name", "phone_number", "created_at")
    readonly_fields = ("created_at",)
    can_delete = True


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("name", "is_active", "subscribe_count", "created_at")
    list_filter = ("is_active", "created_at")
    list_editable = ("is_active",)
    search_fields = ("name", "content")
    readonly_fields = ("id", "created_at")
    inlines = [SubscribeInline]
    actions = ["activate_services", "deactivate_services"]

    @admin.display(description="Souscriptions")
    def subscribe_count(self, obj):
        return obj.suscribes.count()

    @admin.action(description="Activer les services sélectionnés")
    def activate_services(self, request, queryset):
        queryset.update(is_active=True)

    @admin.action(description="Désactiver les services sélectionnés")
    def deactivate_services(self, request, queryset):
        queryset.update(is_active=False)


@admin.register(Subscribe)
class SubscribeAdmin(admin.ModelAdmin):
    list_display = ("full_name", "phone_number", "service", "created_at")
    list_filter = ("service", "created_at")
    search_fields = ("full_name", "phone_number", "service__name")
    readonly_fields = ("created_at",)
    list_select_related = ("service",)