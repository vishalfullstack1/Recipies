from django.contrib import admin
from .models import Recipe, Department, StudentID, Student, Subject, SubjectMarks,ReportCard


@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ('id', 'recipe_name', 'user', 'recipe_view_count')
    search_fields = ('recipe_name',)
    list_filter = ('user',)


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'department')
    search_fields = ('department',)


@admin.register(StudentID)
class StudentIDAdmin(admin.ModelAdmin):
    list_display = ('id', 'student_id')


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('id', 'student_name', 'student_email', 'student_age', 'department', 'student_id')
    search_fields = ('student_name', 'student_email')
    list_filter = ('department', 'student_age')


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('id', 'subject_name')
    search_fields = ('subject_name',)


@admin.register(SubjectMarks)
class SubjectMarkAdmin(admin.ModelAdmin):
    list_display = ('id', 'student', 'subject', 'marks')
    search_fields = ('student__student_name', 'subject__subject')  # related search
    list_filter = ('subject', 'marks')

@admin.register(ReportCard)
class ReportCardAdmin(admin.ModelAdmin):
    list_display = ('id', 'student', 'student_rank', 'date_of_report_card_generation')
    search_fields = ('student__student_name',)  
    list_filter = ('student_rank', 'date_of_report_card_generation')

