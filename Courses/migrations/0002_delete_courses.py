from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('Dashboard', '0009_unify_course_model'),
        ('Courses', '0001_initial'),
    ]

    operations = [
        migrations.DeleteModel(
            name='Courses',
        ),
    ]
