from django.db import migrations


def forwards(apps, schema_editor):
    with schema_editor.connection.cursor() as cursor:
        cursor.execute("ALTER TABLE aminimart_account RENAME TO aminimart_account")
        cursor.execute("UPDATE django_migrations SET app = 'aminimart' WHERE app = 'aminimart'")
        cursor.execute("UPDATE django_content_type SET app_label = 'aminimart' WHERE app_label = 'aminimart'")


def backwards(apps, schema_editor):
    with schema_editor.connection.cursor() as cursor:
        cursor.execute("ALTER TABLE aminimart_account RENAME TO aminimart_account")
        cursor.execute("UPDATE django_migrations SET app = 'aminimart' WHERE app = 'aminimart'")
        cursor.execute("UPDATE django_content_type SET app_label = 'aminimart' WHERE app_label = 'aminimart'")


class Migration(migrations.Migration):

    dependencies = [
        ('aminimart', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(forwards, backwards),
    ]