from faker import Faker
import random
from django.utils import timezone
from .models import Department, StudentID, Student, Subject, SubjectMarks, ReportCard
from django.db.models import Sum

fake = Faker()

# 1️⃣ Departments create
def create_departments(n=3):
    for _ in range(n):
        Department.objects.get_or_create(department=fake.word().capitalize())

# 2️⃣ Students create
def create_students(n=10):
    departments = list(Department.objects.all())
    for _ in range(n):
        dept = random.choice(departments)
        student_id = StudentID.objects.create()  # auto-generated unique id
        Student.objects.create(
            student_id=student_id,
            student_name=fake.name(),
            student_email=fake.email(),
            student_age=random.randint(18, 25),
            department=dept
        )

# 3️⃣ Subjects create
def create_subjects(n=5):
    for _ in range(n):
        Subject.objects.get_or_create(subject_name=fake.word().capitalize())

# 4️⃣ Subject Marks assign
def assign_subject_marks():
    students = Student.objects.all()
    subjects = Subject.objects.all()
    for student in students:
        for subject in subjects:
            SubjectMarks.objects.create(
                student=student,
                subject=subject,
                marks=random.randint(30, 100)
            )

# 5️⃣ Report Card generate (rank + total marks)
def generate_report_cards():
    students_total = (
        SubjectMarks.objects.values("student__student_id")
        .annotate(total=Sum("marks"))
        .order_by("-total")
    )

    for i, student in enumerate(students_total, start=1):
        student_instance = Student.objects.get(student_id=student["student__student_id"])
        ReportCard.objects.update_or_create(
            student=student_instance,
            defaults={
                "student_rank": i,
                "date_of_report_card_generation": timezone.now().date()
            }
        )

# 🚀 Run everything
def run_fake_data():
    create_departments(3)
    create_students(10)
    create_subjects(5)
    assign_subject_marks()
    generate_report_cards()
    print("✅ Fake data generated successfully!")

fake = Faker()

def create_subject_marks(n):
    try:
        student_objs = Student.objects.all()
        for student in student_objs:
            subject = Subject.objects.all()
            for subject in subject:
                SubjectMarks.objects.create(
                    subject = subject,
                    student = student,
                    marks = random.randint(0,100)
                )
    except Exception as e:
        print("❌ Error while seeding db:", e)
def seed_db(n=10) -> None:
    try:
        department_objs = Department.objects.all()

        if not department_objs.exists():
            print("⚠️ No departments found in DB. Please add departments first.")
            return

        for i in range(n):
            # random department pick
            random_index = random.randint(0, len(department_objs) - 1)
            department = department_objs[random_index]

            # student data generate
            student_id_value = f'stu_{random.randint(100, 999)}'
            student_name = fake.name()
            student_email = fake.unique.email()
            student_age = random.randint(20, 30)
            student_address = fake.address()

            # StudentID object create
            student_id_obj = StudentID.objects.create(student_id=student_id_value)   # ✅

            # Student object create
            Student.objects.create(
                department=department,
                student_id=student_id_obj,
                student_name=student_name,
                student_email=student_email,
                student_age=student_age,
                student_address=student_address
            )

        print(f"✅ {n} students created successfully!")

    except Exception as e:
        print("❌ Error while seeding DB:", e)



def generate_report_card(student_id):
    # 1️⃣ Current student ke marks nikal lo
    queryset = SubjectMarks.objects.filter(student__student_id=student_id)
    total_marks = queryset.aggregate(total=Sum("marks"))["total"] or 0  

    # 2️⃣ Sabhi students ke total marks + order by descending
    students_total = (
        SubjectMarks.objects.values("student__student_id")
        .annotate(total=Sum("marks"))
        .order_by("-total")
    )

    # 3️⃣ Current student ka rank nikalna
    current_rank = None
    for i, student in enumerate(students_total, start=1):
        if student["student__student_id"] == student_id:
            current_rank = i
            break

    # 4️⃣ ReportCard save kar dena (overwrite agar pehle se hai)
    student_instance = Student.objects.get(student_id=student_id)
    report_card, created = ReportCard.objects.update_or_create(
        student=student_instance,
        defaults={
            "student_rank": current_rank,
            "date_of_report_card_generation": timezone.now().date()
        }
    )

    return report_card
