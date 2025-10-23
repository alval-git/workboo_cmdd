from django.contrib import admin

# Register your models here.
from django import forms
from django.contrib import admin


from .models import DisasterCategory, DisasterEvent, Equipment


@admin.register(DisasterCategory)
class DisasterCategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("disaster_category_name",)}


@admin.register(DisasterEvent)
class DisasterEventAdmin(admin.ModelAdmin):
    pass

@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    pass
