# Gerado pelo Django 6.1.3

import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models

class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='Categoria',
            fields=[
                ('id_categoria', models.AutoField(primary_key=True, serialize=False)),
                ('nome', models.CharField(max_length=50)),
                ('descricao', models.CharField(blank=True, max_length=200, null=True)),
                ('cor_identificacao', models.CharField(blank=True, max_length=7, null=True)),
            ],
            options={
                'verbose_name': 'Categoria',
                'verbose_name_plural': 'Categorias',
                'db_table': 'tb_categoria',
                'ordering': ['nome'],
            },
        ),
        migrations.CreateModel(
            name='Assinatura',
            fields=[
                ('id_assinatura', models.AutoField(primary_key=True, serialize=False)),
                ('nome_servico', models.CharField(max_length=100)),
                ('valor', models.DecimalField(decimal_places=2, max_digits=10)),
                ('moeda', models.CharField(choices=[('BRL', 'Real (BRL)'), ('USD', 'Dólar (USD)'), ('EUR', 'Euro (EUR)')], default='BRL', max_length=3)),
                ('ciclo_cobranca', models.CharField(choices=[('MENSAL', 'Mensal'), ('ANUAL', 'Anual')], default='MENSAL', max_length=10)),
                ('data_vencimento', models.DateField()),
                ('eh_free_trial', models.BooleanField(default=False)),
                ('data_limite_trial', models.DateField(blank=True, null=True)),
                ('usuario', models.ForeignKey(db_column='id_usuario', on_delete=django.db.models.deletion.CASCADE, related_name='assinaturas', to=settings.AUTH_USER_MODEL)),
                ('categoria', models.ForeignKey(db_column='id_categoria', on_delete=django.db.models.deletion.PROTECT, related_name='assinaturas', to='assinaturas.categoria')),
            ],
            options={
                'verbose_name': 'Assinatura',
                'verbose_name_plural': 'Assinaturas',
                'db_table': 'tb_assinatura',
                'ordering': ['data_vencimento'],
            },
        ),
        migrations.CreateModel(
            name='PessoaVinculada',
            fields=[
                ('id_pessoa', models.AutoField(primary_key=True, serialize=False)),
                ('nome', models.CharField(max_length=100)),
                ('email', models.EmailField(blank=True, max_length=150, null=True)),
                ('usuario_dono', models.ForeignKey(db_column='id_usuario_dono', on_delete=django.db.models.deletion.CASCADE, related_name='pessoas_vinculadas', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'verbose_name': 'Pessoa vinculada',
                'verbose_name_plural': 'Pessoas vinculadas',
                'db_table': 'tb_pessoa_vinculada',
                'ordering': ['nome'],
            },
        ),
        migrations.CreateModel(
            name='DivisaoAssinatura',
            fields=[
                ('id_divisao', models.AutoField(primary_key=True, serialize=False)),
                ('tipo_divisao', models.CharField(default='IGUALITARIA', max_length=20)),
                ('percentual_cota', models.DecimalField(decimal_places=2, default=0, max_digits=5)),
                ('assinatura', models.ForeignKey(db_column='id_assinatura', on_delete=django.db.models.deletion.CASCADE, related_name='divisoes', to='assinaturas.assinatura')),
                ('pessoa', models.ForeignKey(db_column='id_pessoa', on_delete=django.db.models.deletion.CASCADE, related_name='divisoes', to='assinaturas.pessoavinculada')),
            ],
            options={
                'verbose_name': 'Divisão de assinatura',
                'verbose_name_plural': 'Divisões de assinaturas',
                'db_table': 'tb_divisao_assinatura',
            },
        ),
    ]
