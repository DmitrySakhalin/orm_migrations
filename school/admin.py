from django.contrib import admin
from django import forms
from .models import Student, Teacher

class StudentAdminForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['teachers'].queryset = Teacher.objects.all()

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('name', 'subject')
    search_fields = ('name',)

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    form = StudentAdminForm
    list_display = ('name', 'get_teachers', 'group')
    search_fields = ('name',)

    def get_teachers(self, obj):
        return ", ".join([teacher.name for teacher in obj.teachers.all()])
    get_teachers.short_description = 'Учителя'
