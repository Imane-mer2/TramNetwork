from django.db import models


class Constructeur(models.Model):
    nom_societe = models.CharField(max_length=200, verbose_name="Nom de la société")
    garantie_infrastructure = models.PositiveIntegerField(
        verbose_name="Garantie infrastructure (années)", default=0
    )

    class Meta:
        verbose_name = "Constructeur"
        verbose_name_plural = "Constructeurs"
        ordering = ['nom_societe']

    def __str__(self):
        return self.nom_societe


class Ligne(models.Model):
    COULEUR_CHOICES = [
        ('#E63946', 'Rouge'),
        ('#2196F3', 'Bleu'),
        ('#4CAF50', 'Vert'),
        ('#FF9800', 'Orange'),
        ('#9C27B0', 'Violet'),
        ('#00BCD4', 'Cyan'),
    ]

    code_ligne = models.CharField(max_length=10, unique=True, verbose_name="Code ligne (ex: T1)")
    couleur = models.CharField(max_length=7, choices=COULEUR_CHOICES, default='#2196F3', verbose_name="Couleur")
    terminus_a = models.CharField(max_length=200, verbose_name="Terminus A")
    terminus_b = models.CharField(max_length=200, verbose_name="Terminus B")

    class Meta:
        verbose_name = "Ligne"
        verbose_name_plural = "Lignes"
        ordering = ['code_ligne']

    def __str__(self):
        return f"{self.code_ligne} ({self.terminus_a} ↔ {self.terminus_b})"


class Station(models.Model):
    CORRESPONDANCE_CHOICES = [
        ('bus', 'Bus'),
        ('metro', 'Métro'),
        ('train', 'Train'),
        ('rer', 'RER'),
        ('velo', 'Vélo'),
    ]

    ACCESSIBILITE_CHOICES = [
        ('oui', 'Accessible PMR'),
        ('partiel', 'Partiellement accessible'),
        ('non', 'Non accessible'),
    ]

    nom = models.CharField(max_length=200, verbose_name="Nom de la station")
    ligne = models.ForeignKey(Ligne, on_delete=models.CASCADE, related_name='stations', verbose_name="Ligne")
    constructeur = models.ForeignKey(
        Constructeur, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='stations', verbose_name="Constructeur"
    )
    correspondances = models.JSONField(default=list, blank=True, verbose_name="Correspondances")
    accessibilite = models.CharField(max_length=10, choices=ACCESSIBILITE_CHOICES, default='non', verbose_name="Accessibilité PMR")
    date_service = models.DateField(verbose_name="Date de mise en service")

    class Meta:
        verbose_name = "Station"
        verbose_name_plural = "Stations"
        ordering = ['ligne', 'nom']

    def __str__(self):
        return f"{self.nom} ({self.ligne.code_ligne})"

    def get_correspondances_list(self):
        labels = dict(self.CORRESPONDANCE_CHOICES)
        return [labels.get(c, c) for c in self.correspondances]
