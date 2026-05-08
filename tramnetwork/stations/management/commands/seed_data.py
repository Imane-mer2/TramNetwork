from django.core.management.base import BaseCommand
from stations.models import Constructeur, Ligne, Station
from datetime import date


class Command(BaseCommand):
    help = "Seed the database with sample tram network data"

    def handle(self, *args, **options):
        alstom, _ = Constructeur.objects.get_or_create(nom_societe="Alstom", defaults={"garantie_infrastructure": 15})
        siemens, _ = Constructeur.objects.get_or_create(nom_societe="Siemens Mobility", defaults={"garantie_infrastructure": 20})
        caf, _ = Constructeur.objects.get_or_create(nom_societe="CAF Group", defaults={"garantie_infrastructure": 12})

        t1, _ = Ligne.objects.get_or_create(code_ligne="T1", defaults={"couleur": "#E63946", "terminus_a": "Gare du Nord", "terminus_b": "Aéroport"})
        t2, _ = Ligne.objects.get_or_create(code_ligne="T2", defaults={"couleur": "#2196F3", "terminus_a": "Centre Ville", "terminus_b": "Université"})
        t3, _ = Ligne.objects.get_or_create(code_ligne="T3", defaults={"couleur": "#4CAF50", "terminus_a": "Port", "terminus_b": "Technopole"})

        stations_data = [
            {"nom": "Gare du Nord", "ligne": t1, "constructeur": alstom, "accessibilite": "oui", "correspondances": ["bus", "metro", "train"], "date_service": date(2010, 3, 15)},
            {"nom": "Place de la République", "ligne": t1, "constructeur": alstom, "accessibilite": "oui", "correspondances": ["bus", "metro"], "date_service": date(2010, 3, 15)},
            {"nom": "Marché Central", "ligne": t1, "constructeur": alstom, "accessibilite": "partiel", "correspondances": ["bus"], "date_service": date(2010, 3, 15)},
            {"nom": "Hôpital Général", "ligne": t1, "constructeur": siemens, "accessibilite": "oui", "correspondances": ["bus"], "date_service": date(2012, 6, 1)},
            {"nom": "Parc des Expositions", "ligne": t1, "constructeur": siemens, "accessibilite": "oui", "correspondances": ["bus", "velo"], "date_service": date(2012, 6, 1)},
            {"nom": "Aéroport Terminal 1", "ligne": t1, "constructeur": siemens, "accessibilite": "oui", "correspondances": ["bus", "train"], "date_service": date(2015, 1, 10)},
            {"nom": "Centre Ville", "ligne": t2, "constructeur": caf, "accessibilite": "oui", "correspondances": ["bus", "metro", "velo"], "date_service": date(2014, 9, 20)},
            {"nom": "Mairie", "ligne": t2, "constructeur": caf, "accessibilite": "oui", "correspondances": ["bus"], "date_service": date(2014, 9, 20)},
            {"nom": "Bibliothèque", "ligne": t2, "constructeur": caf, "accessibilite": "partiel", "correspondances": [], "date_service": date(2014, 9, 20)},
            {"nom": "Campus Nord", "ligne": t2, "constructeur": alstom, "accessibilite": "non", "correspondances": ["bus", "velo"], "date_service": date(2018, 2, 5)},
            {"nom": "Université", "ligne": t2, "constructeur": alstom, "accessibilite": "oui", "correspondances": ["bus"], "date_service": date(2018, 2, 5)},
            {"nom": "Port Vieux", "ligne": t3, "constructeur": siemens, "accessibilite": "non", "correspondances": ["bus"], "date_service": date(2020, 7, 12)},
            {"nom": "Zone Industrielle", "ligne": t3, "constructeur": siemens, "accessibilite": "non", "correspondances": [], "date_service": date(2020, 7, 12)},
            {"nom": "Stade Municipal", "ligne": t3, "constructeur": caf, "accessibilite": "oui", "correspondances": ["bus", "metro"], "date_service": date(2022, 3, 8)},
            {"nom": "Technopole", "ligne": t3, "constructeur": caf, "accessibilite": "oui", "correspondances": ["bus", "velo", "train"], "date_service": date(2022, 3, 8)},
        ]

        for data in stations_data:
            Station.objects.get_or_create(nom=data["nom"], ligne=data["ligne"], defaults={
                "constructeur": data["constructeur"], "accessibilite": data["accessibilite"],
                "correspondances": data["correspondances"], "date_service": data["date_service"],
            })

        self.stdout.write(self.style.SUCCESS(
            f"Base alimentée : {Constructeur.objects.count()} constructeurs, {Ligne.objects.count()} lignes, {Station.objects.count()} stations."
        ))
