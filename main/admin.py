from django.contrib import admin
from .models import CriminalCode, Constitution, News, StateSymbol


@admin.register(CriminalCode)
class CriminalCodeAdmin(admin.ModelAdmin):
    list_display = ['title', 'updated_at']


@admin.register(Constitution)
class ConstitutionAdmin(admin.ModelAdmin):
    list_display = ['title', 'updated_at']


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ['title', 'pub_date']
    search_fields = ['title']


@admin.register(StateSymbol)
class StateSymbolAdmin(admin.ModelAdmin):
    list_display = ['name', 'order']
    list_editable = ['order']