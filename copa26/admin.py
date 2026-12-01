from django.contrib import admin
from .models import Selecao,Jogador
@admin.register(Selecao)
class SelecaoAdmin(admin.ModelAdmin):
    list_display = ("nome")
class JogadorAdmin(admin.ModelAdmin):
    list_display = ("nome", "cpf", "selecao"):