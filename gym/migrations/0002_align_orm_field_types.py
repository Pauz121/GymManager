from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('gym', '0001_initial'),
    ]

    operations = [
        migrations.AlterField(
            model_name='cliente',
            name='codice_cliente',
            field=models.TextField(blank=True, db_column='Codice_Cliente', null=True, unique=True),
        ),
        migrations.AlterField(
            model_name='scheda',
            name='orario_di_allenamento',
            field=models.TextField(blank=True, db_column='Orario_di_allenamento', null=True),
        ),
    ]
