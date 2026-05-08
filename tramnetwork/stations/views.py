from django.shortcuts import render, get_object_or_404
from django.db.models import Q, Count
from .models import Station, Ligne, Constructeur


def index(request):
    stats = {
        'total_stations': Station.objects.count(),
        'total_lignes': Ligne.objects.count(),
        'stations_pmr': Station.objects.filter(accessibilite='oui').count(),
        'total_constructeurs': Constructeur.objects.count(),
    }
    lignes = Ligne.objects.annotate(nb_stations=Count('stations'))
    return render(request, 'stations/index.html', {'stats': stats, 'lignes': lignes})


def liste_stations(request):
    stations = Station.objects.select_related('ligne', 'constructeur').all()

    # Filtres
    q = request.GET.get('q', '')
    ligne_id = request.GET.get('ligne', '')
    constructeur_id = request.GET.get('constructeur', '')
    accessibilite = request.GET.get('accessibilite', '')
    date_debut = request.GET.get('date_debut', '')
    date_fin = request.GET.get('date_fin', '')

    if q:
        stations = stations.filter(nom__icontains=q)
    if ligne_id:
        stations = stations.filter(ligne__id=ligne_id)
    if constructeur_id:
        stations = stations.filter(constructeur__id=constructeur_id)
    if accessibilite:
        stations = stations.filter(accessibilite=accessibilite)
    if date_debut:
        stations = stations.filter(date_service__gte=date_debut)
    if date_fin:
        stations = stations.filter(date_service__lte=date_fin)

    lignes = Ligne.objects.all()
    constructeurs = Constructeur.objects.all()

    return render(request, 'stations/liste.html', {
        'stations': stations,
        'lignes': lignes,
        'constructeurs': constructeurs,
        'q': q,
        'ligne_id': ligne_id,
        'constructeur_id': constructeur_id,
        'accessibilite': accessibilite,
        'date_debut': date_debut,
        'date_fin': date_fin,
        'accessibilite_choices': Station.ACCESSIBILITE_CHOICES,
    })


def detail_station(request, pk):
    station = get_object_or_404(Station.objects.select_related('ligne', 'constructeur'), pk=pk)
    return render(request, 'stations/detail.html', {'station': station})


def liste_lignes(request):
    lignes = Ligne.objects.annotate(nb_stations=Count('stations'))
    return render(request, 'stations/lignes.html', {'lignes': lignes})
