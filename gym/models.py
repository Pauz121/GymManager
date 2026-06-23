from django.db import models


GRUPPI_MUSCOLARI = [
    'Petto',
    'Dorso',
    'Spalle',
    'Bicipiti',
    'Tricipiti',
    'Gambe',
    'Glutei',
    'Addome',
    'Polpacci',
    'Total Body',
]


class Utente(models.Model):
    id_utente = models.AutoField(primary_key=True, db_column='id_utente')
    username = models.TextField(unique=True, db_column='UserName')
    password_hash = models.TextField(db_column='Password_hash')
    email = models.TextField(unique=True, null=True, blank=True, db_column='Email')
    ruolo = models.TextField(default='cliente', db_column='Ruolo')

    class Meta:
        db_table = 'Utente'


class Cliente(models.Model):
    id_cliente = models.AutoField(primary_key=True, db_column='id_cliente')
    nome = models.TextField(db_column='Nome')
    cognome = models.TextField(db_column='Cognome')
    data_di_nascita = models.TextField(db_column='Data_di_Nascita')
    genere = models.TextField(db_column='Genere')
    telefono = models.TextField(db_column='Telefono')
    altezza = models.FloatField(db_column='Altezza')
    data_inizio = models.TextField(db_column='Data_inizio')
    utente = models.OneToOneField(
        Utente,
        models.DO_NOTHING,
        null=True,
        blank=True,
        db_column='id_utente',
    )
    codice_cliente = models.TextField(unique=True, null=True, blank=True, db_column='Codice_Cliente')

    class Meta:
        db_table = 'Cliente'
        constraints = [
            models.CheckConstraint(
                condition=models.Q(genere__in=['M', 'F', 'Altro']),
                name='Check_Genere',
            ),
        ]


class FotoProgresso(models.Model):
    id_foto = models.AutoField(primary_key=True, db_column='id_foto')
    data_foto = models.TextField(null=True, blank=True, db_column='Data_foto')
    foto = models.BinaryField(null=True, blank=True, db_column='Foto')
    cliente = models.ForeignKey(Cliente, models.DO_NOTHING, db_column='Id_Cliente')

    class Meta:
        db_table = 'Foto_Progresso'


class Macchinario(models.Model):
    id_macchinario = models.AutoField(primary_key=True, db_column='Id_Macchinario')
    nome_macchinario = models.TextField(unique=True, db_column='Nome_Macchinario')
    gruppo_muscolare = models.TextField(db_column='Gruppo_Muscolare')

    class Meta:
        db_table = 'Macchinario'
        constraints = [
            models.CheckConstraint(
                condition=models.Q(gruppo_muscolare__in=GRUPPI_MUSCOLARI),
                name='Check_Gruppo_Muscolare',
            ),
        ]


class PianoNutrizione(models.Model):
    id_piano = models.AutoField(primary_key=True, db_column='Id_piano')
    descrizione = models.TextField(null=True, blank=True, db_column='Descrizione')
    calorie_giornaliere = models.IntegerField(db_column='Calorie_Giornaliere')
    durata_settimane = models.IntegerField(null=True, blank=True, db_column='Durata_Settimane')
    note = models.TextField(null=True, blank=True, db_column='Note')
    cliente = models.ForeignKey(Cliente, models.DO_NOTHING, db_column='Id_Cliente')
    peso_iniziale = models.FloatField(null=True, blank=True, db_column='Peso_Iniziale')
    obiettivo_peso = models.FloatField(null=True, blank=True, db_column='Obiettivo_Peso')

    class Meta:
        db_table = 'Piano_Nutrizione'
        constraints = [
            models.CheckConstraint(
                condition=models.Q(calorie_giornaliere__gt=0),
                name='Check_Calorie_Giornaliere',
            ),
            models.CheckConstraint(
                condition=models.Q(durata_settimane__gt=0),
                name='Check_Durata_Settimane',
            ),
            models.CheckConstraint(
                condition=models.Q(peso_iniziale__gt=0),
                name='Check_Peso_Iniziale',
            ),
            models.CheckConstraint(
                condition=models.Q(obiettivo_peso__gt=0),
                name='Check_Obiettivo_Peso',
            ),
        ]


class Scheda(models.Model):
    id_scheda = models.AutoField(primary_key=True, db_column='Id_Scheda')
    descrizione = models.TextField(null=True, blank=True, db_column='Descrizione')
    data_inizio = models.TextField(db_column='Data_Inizio')
    durata_sett = models.IntegerField(null=True, blank=True, db_column='Durata_Sett')
    note = models.TextField(null=True, blank=True, db_column='Note')
    cliente = models.ForeignKey(Cliente, models.DO_NOTHING, db_column='Id_Cliente')
    orario_di_allenamento = models.TextField(
        null=True,
        blank=True,
        db_column='Orario_di_allenamento',
    )
    volte_settimanali = models.IntegerField(db_column='Volte_Settimanali')
    giorni_settimana = models.TextField(null=True, blank=True, db_column='Giorni_Settimana')

    class Meta:
        db_table = 'Scheda'
        constraints = [
            models.CheckConstraint(
                condition=models.Q(durata_sett__gt=0),
                name='Check_Durata_Sett',
            ),
        ]


class SchedaMacchinario(models.Model):
    id_scheda_macchinario = models.AutoField(
        primary_key=True,
        db_column='Id_Scheda_Macchinario',
    )
    scheda = models.ForeignKey(Scheda, models.DO_NOTHING, db_column='Id_Scheda')
    macchinario = models.ForeignKey(Macchinario, models.DO_NOTHING, db_column='Id_Macchinario')
    serie = models.IntegerField(db_column='Serie')
    ripetizioni = models.IntegerField(db_column='Ripetizioni')
    recupero_secondi = models.IntegerField(null=True, blank=True, db_column='Recupero_Secondi')
    note = models.TextField(null=True, blank=True, db_column='Note')
    giorno = models.TextField(null=True, blank=True, db_column='Giorno')

    class Meta:
        db_table = 'Scheda_Macchinario'
        constraints = [
            models.CheckConstraint(
                condition=models.Q(serie__gt=0),
                name='Check_Serie',
            ),
            models.CheckConstraint(
                condition=models.Q(ripetizioni__gt=0),
                name='Check_Ripetizioni',
            ),
            models.CheckConstraint(
                condition=models.Q(recupero_secondi__gte=0),
                name='Check_Recupero',
            ),
        ]
