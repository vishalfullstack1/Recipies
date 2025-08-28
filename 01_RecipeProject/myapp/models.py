from django.db import models
from django.contrib.auth import get_user_model

# ✅ Agar tu custom user banayega to get_user_model use kar
User = get_user_model()


# ---------- Custom Manager ----------
class ReceipesManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_deleted=False)


# ---------- Recipe Model ----------
class Recipe(models.Model):  
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    recipe_name = models.CharField(max_length=200)
    recipe_description = models.TextField()
    recipe_image = models.ImageField(upload_to="recipes")
    recipe_view_count = models.IntegerField(default=1)
    is_deleted = models.BooleanField(default=False)

    objects = ReceipesManager()       # only non-deleted
    admin_objects = models.Manager()  # all objects

    def __str__(self):
        return self.recipe_name


# ---------- Department ----------
class Department(models.Model):
    department = models.CharField(max_length=100)

    def __str__(self) -> str:
        return self.department

    class Meta:
        ordering = ['department']


# ---------- Student ID ----------
class StudentID(models.Model):
    student_id = models.CharField(max_length=100)

    def __str__(self):
        return self.student_id


# ---------- Subject ----------
class Subject(models.Model):
    subject_name = models.CharField(max_length=100)

    def __str__(self):
        return self.subject_name

    class Meta:
        ordering = ['subject_name']


# ---------- Student ----------
class Student(models.Model):
    department = models.ForeignKey(Department, related_name="depart", on_delete=models.CASCADE)
    student_id = models.OneToOneField(StudentID, related_name="studentid", on_delete=models.CASCADE)
    student_name = models.CharField(max_length=100)
    student_email = models.EmailField(unique=True)
    student_age = models.IntegerField(default=18)
    student_address = models.TextField()
    is_deleted = models.BooleanField(default=False)

    objects = ReceipesManager()       # only non-deleted
    admin_objects = models.Manager()  # all objects

    def __str__(self):
        return self.student_name

    class Meta:
        ordering = ['student_name']
        verbose_name = "student"


# ---------- Subject Marks ----------
class SubjectMarks(models.Model):
    student = models.ForeignKey(Student, related_name="studentmarks", on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    marks = models.IntegerField()

    def __str__(self) -> str:
        return f'{self.student.student_name} - {self.subject.subject_name}'

    class Meta:
        unique_together = (('student', 'subject'),)
        verbose_name = "Subject Mark"
        verbose_name_plural = "Subject Marks"
        ordering = ['student']


# ---------- Report Card ----------
class ReportCard(models.Model):
    student = models.ForeignKey(Student, related_name="studentreportcard", on_delete=models.CASCADE)        
    student_rank = models.IntegerField()
    date_of_report_card_generation = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.student_name} - Rank {self.student_rank}"     

    class Meta:
        unique_together = ['student_rank', 'date_of_report_card_generation']
