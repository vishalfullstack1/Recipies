from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from flask import request
from myapp.models import Department, Recipe, Student, SubjectMarks  # Changed 'Receipe'
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator

# Add & List Recipes
@login_required(login_url='/login/')
def recipes(request):  # Changed 'receipes'
    if request.method == "POST":
        data = request.POST
        recipe_name = data.get('recipe_name')
        recipe_description = data.get('recipe_description')
        recipe_image = request.FILES.get("recipe_image")

        Recipe.objects.create(  # Changed 'Receipe'
            recipe_image=recipe_image,
            recipe_name=recipe_name,
            recipe_description=recipe_description
        )
        return redirect("recipes")

    queryset = Recipe.objects.all()
    context = {'recipes': queryset}
    return render(request, "recipe.html", context)  # Changed 'receipe.html'

# Search Recipes
def search_recipes(request):  # Changed 'search_receipes'
    query = request.GET.get('query', '')  # Changed to GET
    results = Recipe.objects.filter(recipe_name__icontains=query)
    context = {'recipes': results, 'search_query': query}
    return render(request, 'recipe.html', context)

# Update Recipe
def update_recipe(request, id):  # Changed 'update_receipe'
    recipe = get_object_or_404(Recipe, id=id)
    if request.method == "POST":
        recipe.recipe_name = request.POST.get('recipe_name')
        recipe.recipe_description = request.POST.get('recipe_description')
        if request.FILES.get('recipe_image'):
            recipe.recipe_image = request.FILES['recipe_image']
        recipe.save()
        return redirect("recipes")

    context = {'recipe': recipe}
    return render(request, "update_recipe.html", context)

# Delete Recipe
def delete_recipe(request, id):  # Changed 'delete_receipe'
    recipe = get_object_or_404(Recipe, id=id)
    recipe.delete()
    return redirect("recipes")

# Login Page
def login_page(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("recipes")
        else:
            return render(request, "login.html", {"error": "Invalid username or password"})
    
    return render(request, "login.html")

# Register Page
def register_page(request):  # Changed 'Register_page'
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        password_confirm = request.POST.get("password_confirm")

        if password != password_confirm:
            return render(request, "register.html", {"error": "Passwords do not match"})

        if User.objects.filter(username=username).exists():
            return render(request, "register.html", {"error": "Username already taken"})

        if User.objects.filter(email=email).exists():
            return render(request, "register.html", {"error": "Email already registered"})

        user = User.objects.create_user(username=username, email=email, password=password)
        login(request, user)
        return redirect("recipes")

    return render(request, "register.html")  

# Logout
def logout_user(request):
    logout(request)
    return redirect("login")

from django.core.paginator import Paginator
from django.db.models import Q

def get_student(request):
    queryset = Student.objects.all()
    search = request.GET.get('search')
    if search:
        queryset = queryset.filter(
            Q(student_name__icontains=search) |
            Q(department__department__icontains=search) |
            Q(student_email__icontains=search) |
            Q(student_age__icontains=search) |
            Q(student_address__icontains=search)
        )
    paginator = Paginator(queryset, 20)   # 20 students per page
    page_number = request.GET.get("page", 1)
    page_obj = paginator.get_page(page_number)
    return render(request, "student.html", {'page_obj': page_obj})



from django.db.models import Sum

def see_marks(request, student_id):
    queryset = SubjectMarks.objects.filter(student__student_id=student_id)
    total_marks = queryset.aggregate(total=Sum("marks"))["total"] or 0  
    students_total = (
        SubjectMarks.objects.values("student__student_id")
        .annotate(total=Sum("marks"))
        .order_by("-total")
    )

    # current student ka rank nikalna
    rank = 0
    for i, student in enumerate(students_total, start=1):
        if student["student__student_id"] == int(student_id):  # ensure int compare
            rank = i
            break
        i = i + 1    

    return render(request, "see_marks.html", {
        "queryset": queryset,
        "total_marks": total_marks,
        "rank": rank,
    })
