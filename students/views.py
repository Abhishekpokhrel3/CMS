from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404

from .models import Student


# -------------------------
# Permission functions
# -------------------------

def is_admin(user):
    return user.is_superuser


def is_staff(user):
    return user.is_superuser or hasattr(user, "teacherprofile")


# -------------------------
# Student List / Search
# -------------------------

@login_required
@user_passes_test(is_staff)
def student_list(request):

    query = request.GET.get("q", "")

    students = Student.objects.all()

    if query:
        students = students.filter(
            Q(name__icontains=query) |
            Q(email__icontains=query) |
            Q(phone__icontains=query) |
            Q(faculty__icontains=query)
        )

    return render(request, "students/student_list.html", {
        "students": students,
        "query": query
    })


# -------------------------
# Student Details
# -------------------------

@login_required
@user_passes_test(is_staff)
def student_detail(request, id):

    student = get_object_or_404(Student, id=id)

    return render(request, "students/student_detail.html", {
        "student": student
    })


# -------------------------
# Add Student
# -------------------------

@login_required
@user_passes_test(is_admin)
def student_create(request):

    if request.method == "POST":

        Student.objects.create(
            name=request.POST["name"],
            email=request.POST["email"],
            phone=request.POST["phone"],
            address=request.POST["address"],
            semester=request.POST["semester"],
            faculty=request.POST["faculty"],
        )

        return redirect("student_list")

    return render(request, "students/student_form.html")


# -------------------------
# Edit Student
# -------------------------

@login_required
@user_passes_test(is_admin)
def student_edit(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == "POST":

        student.name = request.POST["name"]
        student.email = request.POST["email"]
        student.phone = request.POST["phone"]
        student.address = request.POST["address"]
        student.semester = request.POST["semester"]
        student.faculty = request.POST["faculty"]

        student.save()

        return redirect("student_list")

    return render(request, "students/student_form.html", {
        "student": student
    })


# -------------------------
# Delete Student
# -------------------------

@login_required
@user_passes_test(is_admin)
def student_delete(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == "POST":

        student.delete()

        return redirect("student_list")

    return render(request, "students/student_confirm_delete.html", {
        "student": student
    })