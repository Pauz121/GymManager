# Generated manually to match the existing SQLite schema.

from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='Macchinario',
            fields=[
                ('id_macchinario', models.AutoField(db_column='Id_Macchinario', primary_key=True, serialize=False)),
                ('nome_macchinario', models.TextField(db_column='Nome_Macchinario', unique=True)),
                ('gruppo_muscolare', models.TextField(db_column='Gruppo_Muscolare')),
            ],
            options={
                'db_table': 'Macchinario',
            },
        ),
        migrations.CreateModel(
            name='Utente',
            fields=[
                ('id_utente', models.AutoField(db_column='id_utente', primary_key=True, serialize=False)),
                ('username', models.TextField(db_column='UserName', unique=True)),
                ('password_hash', models.TextField(db_column='Password_hash')),
                ('email', models.TextField(blank=True, db_column='Email', null=True, unique=True)),
                ('ruolo', models.TextField(db_column='Ruolo', default='cliente')),
            ],
            options={
                'db_table': 'Utente',
            },
        ),
        migrations.CreateModel(
            name='Cliente',
            fields=[
                ('id_cliente', models.AutoField(db_column='id_cliente', primary_key=True, serialize=False)),
                ('nome', models.TextField(db_column='Nome')),
                ('cognome', models.TextField(db_column='Cognome')),
                ('data_di_nascita', models.TextField(db_column='Data_di_Nascita')),
                ('genere', models.TextField(db_column='Genere')),
                ('telefono', models.TextField(db_column='Telefono')),
                ('altezza', models.FloatField(db_column='Altezza')),
                ('data_inizio', models.TextField(db_column='Data_inizio')),
                ('codice_cliente', models.TextField(db_column='Codice_Cliente', unique=True)),
                ('utente', models.OneToOneField(blank=True, db_column='id_utente', null=True, on_delete=django.db.models.deletion.DO_NOTHING, to='gym.utente')),
            ],
            options={
                'db_table': 'Cliente',
            },
        ),
        migrations.CreateModel(
            name='FotoProgresso',
            fields=[
                ('id_foto', models.AutoField(db_column='id_foto', primary_key=True, serialize=False)),
                ('data_foto', models.TextField(blank=True, db_column='Data_foto', null=True)),
                ('foto', models.BinaryField(blank=True, db_column='Foto', null=True)),
                ('cliente', models.ForeignKey(db_column='Id_Cliente', on_delete=django.db.models.deletion.DO_NOTHING, to='gym.cliente')),
            ],
            options={
                'db_table': 'Foto_Progresso',
            },
        ),
        migrations.CreateModel(
            name='PianoNutrizione',
            fields=[
                ('id_piano', models.AutoField(db_column='Id_piano', primary_key=True, serialize=False)),
                ('descrizione', models.TextField(blank=True, db_column='Descrizione', null=True)),
                ('calorie_giornaliere', models.IntegerField(db_column='Calorie_Giornaliere')),
                ('durata_settimane', models.IntegerField(blank=True, db_column='Durata_Settimane', null=True)),
                ('note', models.TextField(blank=True, db_column='Note', null=True)),
                ('peso_iniziale', models.FloatField(blank=True, db_column='Peso_Iniziale', null=True)),
                ('obiettivo_peso', models.FloatField(blank=True, db_column='Obiettivo_Peso', null=True)),
                ('cliente', models.ForeignKey(db_column='Id_Cliente', on_delete=django.db.models.deletion.DO_NOTHING, to='gym.cliente')),
            ],
            options={
                'db_table': 'Piano_Nutrizione',
            },
        ),
        migrations.CreateModel(
            name='Scheda',
            fields=[
                ('id_scheda', models.AutoField(db_column='Id_Scheda', primary_key=True, serialize=False)),
                ('descrizione', models.TextField(blank=True, db_column='Descrizione', null=True)),
                ('data_inizio', models.TextField(db_column='Data_Inizio')),
                ('durata_sett', models.IntegerField(blank=True, db_column='Durata_Sett', null=True)),
                ('note', models.TextField(blank=True, db_column='Note', null=True)),
                ('orario_di_allenamento', models.FloatField(blank=True, db_column='Orario_di_allenamento', null=True)),
                ('volte_settimanali', models.IntegerField(db_column='Volte_Settimanali')),
                ('giorni_settimana', models.TextField(blank=True, db_column='Giorni_Settimana', null=True)),
                ('cliente', models.ForeignKey(db_column='Id_Cliente', on_delete=django.db.models.deletion.DO_NOTHING, to='gym.cliente')),
            ],
            options={
                'db_table': 'Scheda',
            },
        ),
        migrations.CreateModel(
            name='SchedaMacchinario',
            fields=[
                ('id_scheda_macchinario', models.AutoField(db_column='Id_Scheda_Macchinario', primary_key=True, serialize=False)),
                ('serie', models.IntegerField(db_column='Serie')),
                ('ripetizioni', models.IntegerField(db_column='Ripetizioni')),
                ('recupero_secondi', models.IntegerField(blank=True, db_column='Recupero_Secondi', null=True)),
                ('note', models.TextField(blank=True, db_column='Note', null=True)),
                ('giorno', models.TextField(blank=True, db_column='Giorno', null=True)),
                ('macchinario', models.ForeignKey(db_column='Id_Macchinario', on_delete=django.db.models.deletion.DO_NOTHING, to='gym.macchinario')),
                ('scheda', models.ForeignKey(db_column='Id_Scheda', on_delete=django.db.models.deletion.DO_NOTHING, to='gym.scheda')),
            ],
            options={
                'db_table': 'Scheda_Macchinario',
            },
        ),
        migrations.AddConstraint(
            model_name='cliente',
            constraint=models.CheckConstraint(condition=models.Q(('genere__in', ['M', 'F', 'Altro'])), name='Check_Genere'),
        ),
        migrations.AddConstraint(
            model_name='macchinario',
            constraint=models.CheckConstraint(condition=models.Q(('gruppo_muscolare__in', ['Petto', 'Dorso', 'Spalle', 'Bicipiti', 'Tricipiti', 'Gambe', 'Glutei', 'Addome', 'Polpacci', 'Total Body'])), name='Check_Gruppo_Muscolare'),
        ),
        migrations.AddConstraint(
            model_name='pianonutrizione',
            constraint=models.CheckConstraint(condition=models.Q(('calorie_giornaliere__gt', 0)), name='Check_Calorie_Giornaliere'),
        ),
        migrations.AddConstraint(
            model_name='pianonutrizione',
            constraint=models.CheckConstraint(condition=models.Q(('durata_settimane__gt', 0)), name='Check_Durata_Settimane'),
        ),
        migrations.AddConstraint(
            model_name='pianonutrizione',
            constraint=models.CheckConstraint(condition=models.Q(('peso_iniziale__gt', 0)), name='Check_Peso_Iniziale'),
        ),
        migrations.AddConstraint(
            model_name='pianonutrizione',
            constraint=models.CheckConstraint(condition=models.Q(('obiettivo_peso__gt', 0)), name='Check_Obiettivo_Peso'),
        ),
        migrations.AddConstraint(
            model_name='scheda',
            constraint=models.CheckConstraint(condition=models.Q(('durata_sett__gt', 0)), name='Check_Durata_Sett'),
        ),
        migrations.AddConstraint(
            model_name='schedamacchinario',
            constraint=models.CheckConstraint(condition=models.Q(('serie__gt', 0)), name='Check_Serie'),
        ),
        migrations.AddConstraint(
            model_name='schedamacchinario',
            constraint=models.CheckConstraint(condition=models.Q(('ripetizioni__gt', 0)), name='Check_Ripetizioni'),
        ),
        migrations.AddConstraint(
            model_name='schedamacchinario',
            constraint=models.CheckConstraint(condition=models.Q(('recupero_secondi__gte', 0)), name='Check_Recupero'),
        ),
    ]
