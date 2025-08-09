from django.contrib import admin
from .models import Tarea, Categoria

@admin.register(Tarea)
class TareaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'completada', 'categoria', 'usuario')
    list_filter = ('completada', 'categoria')
    search_fields = ('titulo', 'descripcion', 'usuario__username')

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre',)
