from django.db import migrations

def copy_fk_to_m2m(apps, schema_editor):
    Student = apps.get_model("school", "Student")
    for student in Student.objects.all():
        if student.teacher_id:
            student.teachers.add(student.teacher_id)

class Migration(migrations.Migration):

    dependencies = [        ("school", "0003_auto_20250821_1916"),
    ]
    operations = [        migrations.RunPython(copy_fk_to_m2m),
    ]
