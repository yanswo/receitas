from django.contrib import admin

from .models import Receita, VotoReceita


@admin.register(Receita)
class ReceitaAdmin(admin.ModelAdmin):
    list_display = ('name', 'preparationtime', 'like', 'deslike')
    search_fields = ('name', 'ingredients')


@admin.register(VotoReceita)
class VotoReceitaAdmin(admin.ModelAdmin):
    list_display = ('receita', 'usuario', 'tipo', 'criado_em')
    list_filter = ('tipo',)
    search_fields = ('receita__name', 'usuario__username')
