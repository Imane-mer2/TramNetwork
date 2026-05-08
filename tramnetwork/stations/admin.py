from django.contrib import admin
from .models import Station, Ligne, Constructeur


@admin.register(Constructeur)
class ConstructeurAdmin(admin.ModelAdmin):
    list_display = ['nom_societe', 'garantie_infrastructure']
    search_fields = ['nom_societe']


@admin.register(Ligne)
class LigneAdmin(admin.ModelAdmin):
    list_display = ['code_ligne', 'couleur', 'terminus_a', 'terminus_b']
    search_fields = ['code_ligne', 'terminus_a', 'terminus_b']


@admin.register(Station)
class StationAdmin(admin.ModelAdmin):
    list_display = ['nom', 'ligne', 'accessibilite', 'constructeur', 'date_service']
    list_filter = ['ligne', 'accessibilite', 'constructeur']
    search_fields = ['nom']