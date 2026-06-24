from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('Dashboard', '0002_question_courseweek_courselecture_option_quiz_and_more'),
    ]

    operations = [
        migrations.AlterUniqueTogether(
            name='quizresult',
            unique_together={('user', 'quiz')},
        ),
    ]
