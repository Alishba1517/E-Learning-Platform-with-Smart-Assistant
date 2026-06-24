from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('Dashboard', '0009_unify_course_model'),
        ('Home', '0005_chatbotconfig_initial_greeting'),
    ]

    operations = [
        migrations.DeleteModel(
            name='PopularCourse',
        ),
    ]
