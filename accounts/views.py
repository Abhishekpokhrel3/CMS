from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect


def home(request):
    return render(request, "index.html")

def home(request):
    return render(request, "index.html")


def login_view(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect("dashboard")

        return render(request, "login.html", {
            "error": "Invalid username or password"
        })

    return render(request, "login.html")


def logout_view(request):
    logout(request)
    return redirect("login")


def register_view(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]
        password = request.POST["password"]
        role = request.POST["role"]

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        if role == "student":
            from students.models import StudentProfile

            StudentProfile.objects.create(
                user=user,
                phone="",
                address="",
                semester=1,
                faculty="BIM"
            )

        elif role == "teacher":
            from teachers.models import TeacherProfile

            TeacherProfile.objects.create(
                user=user,
                phone="",
                address="",
                department="BIM"
            )

        return redirect("login")

    return render(request, "register.html")


@login_required
def dashboard(request):

    if request.user.is_superuser:
        return redirect("admin_dashboard")

    if hasattr(request.user, "studentprofile"):
        return redirect("student_dashboard")

    if hasattr(request.user, "teacherprofile"):
        return redirect("teacher_dashboard")

    return render(request, "dashboard.html")


@login_required
def student_dashboard(request):
    return render(request, "student_dashboard.html")


@login_required
def teacher_dashboard(request):
    return render(request, "teacher_dashboard.html")


@login_required
def admin_dashboard(request):
    if not request.user.is_superuser:
        return redirect("dashboard")

    return render(request, "admin_dashboard.html")