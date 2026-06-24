from django.db import migrations, models
import tinymce.models


def _table_exists(connection, table_name):
    return table_name in connection.introspection.table_names()


def _column_names(cursor, table_name):
    return [column.name for column in cursor.connection.introspection.get_table_description(cursor, table_name)]


def _normalize(value):
    return ''.join(char.lower() for char in str(value or '') if char.isalnum())


def migrate_course_data(apps, schema_editor):
    Course = apps.get_model('Dashboard', 'Course')
    connection = schema_editor.connection

    def existing_keys():
        return {_normalize(course.title) for course in Course.objects.all()}

    keys = existing_keys()

    if _table_exists(connection, 'Home_popularcourse'):
        with connection.cursor() as cursor:
            columns = _column_names(cursor, 'Home_popularcourse')
            cursor.execute(f"SELECT {', '.join(columns)} FROM Home_popularcourse")
            for row in cursor.fetchall():
                data = dict(zip(columns, row))
                title = data.get('courseDes') or data.get('courseName') or 'Learnify Course'
                key = _normalize(title)
                if key in keys:
                    course = Course.objects.filter(title__iexact=title).first()
                    if course:
                        course.is_top = True
                        course.is_active = True
                        course.save(update_fields=['is_top', 'is_active'])
                    continue

                Course.objects.create(
                    title=title,
                    description=data.get('courseDes') or title,
                    price=data.get('coursePrice') or 'Free',
                    is_top=True,
                    is_active=True,
                    image=data.get('topCourseImg') or '',
                    category=data.get('courseName') or 'Featured',
                    level=data.get('course_level') or 'Beginner Friendly',
                    instructor_name=data.get('instructName') or 'Learnify Instructor',
                    duration=data.get('course_duration') or '8 Weeks',
                    total_lessons=data.get('total_lessons') or '24 Lessons',
                    detail_description=data.get('detail_description') or '',
                    learning_outcomes=data.get('learning_outcomes') or '',
                    requirements=data.get('requirements') or '',
                    certificate_text=data.get('certificate_text') or '',
                )
                keys.add(key)

    if _table_exists(connection, 'Courses_courses'):
        with connection.cursor() as cursor:
            columns = _column_names(cursor, 'Courses_courses')
            cursor.execute(f"SELECT {', '.join(columns)} FROM Courses_courses")
            for row in cursor.fetchall():
                data = dict(zip(columns, row))
                title = data.get('course_name') or 'Learnify Course'
                key = _normalize(title)
                if key in keys:
                    continue

                Course.objects.create(
                    title=title,
                    description=title,
                    price=data.get('course_price') or 'Free',
                    is_top=False,
                    is_active=True,
                    image=data.get('course_img') or '',
                    category=data.get('course_tag') or 'General',
                    level=data.get('course_level') or 'Beginner Friendly',
                )
                keys.add(key)


class Migration(migrations.Migration):

    dependencies = [
        ('Courses', '0001_initial'),
        ('Home', '0005_chatbotconfig_initial_greeting'),
        ('Dashboard', '0008_importantlink_newsevent_discussionthread_and_more'),
    ]

    operations = [
        migrations.RenameModel(
            old_name='MyCourse',
            new_name='Course',
        ),
        migrations.RenameField(
            model_name='course',
            old_name='c_icon',
            new_name='icon',
        ),
        migrations.RenameField(
            model_name='course',
            old_name='c_title',
            new_name='title',
        ),
        migrations.RenameField(
            model_name='course',
            old_name='c_fees',
            new_name='price',
        ),
        migrations.RenameField(
            model_name='enrollment',
            old_name='is_paid',
            new_name='payment_status',
        ),
        migrations.AlterField(
            model_name='course',
            name='title',
            field=models.CharField(max_length=255),
        ),
        migrations.AlterField(
            model_name='course',
            name='price',
            field=models.CharField(default='Free', max_length=55),
        ),
        migrations.AddField(
            model_name='course',
            name='description',
            field=models.TextField(blank=True),
        ),
        migrations.AddField(
            model_name='course',
            name='is_top',
            field=models.BooleanField(default=False),
        ),
        migrations.AddField(
            model_name='course',
            name='is_active',
            field=models.BooleanField(default=True),
        ),
        migrations.AddField(
            model_name='course',
            name='image',
            field=models.ImageField(blank=True, null=True, upload_to='App1/courses/'),
        ),
        migrations.AddField(
            model_name='course',
            name='category',
            field=models.CharField(blank=True, default='General', max_length=100),
        ),
        migrations.AddField(
            model_name='course',
            name='level',
            field=models.CharField(blank=True, default='Beginner Friendly', max_length=100),
        ),
        migrations.AddField(
            model_name='course',
            name='instructor_name',
            field=models.CharField(blank=True, default='Learnify Instructor', max_length=255),
        ),
        migrations.AddField(
            model_name='course',
            name='duration',
            field=models.CharField(blank=True, default='8 Weeks', max_length=100),
        ),
        migrations.AddField(
            model_name='course',
            name='total_lessons',
            field=models.CharField(blank=True, default='24 Lessons', max_length=100),
        ),
        migrations.AddField(
            model_name='course',
            name='detail_description',
            field=tinymce.models.HTMLField(blank=True, default=''),
        ),
        migrations.AddField(
            model_name='course',
            name='learning_outcomes',
            field=models.TextField(blank=True, default='Core concepts explained step by step.\nPractical lessons and examples.\nQuiz and progress support.\nDashboard access after enrollment.'),
        ),
        migrations.AddField(
            model_name='course',
            name='requirements',
            field=models.TextField(blank=True, default='Basic computer knowledge.\nA laptop or mobile device.\nInterest in learning consistently.'),
        ),
        migrations.AddField(
            model_name='course',
            name='certificate_text',
            field=models.CharField(blank=True, default='Certificate available after course completion.', max_length=255),
        ),
        migrations.AlterModelOptions(
            name='course',
            options={'ordering': ['title']},
        ),
        migrations.RunPython(migrate_course_data, migrations.RunPython.noop),
    ]
