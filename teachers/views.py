from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect, get_object_or_404

from .models import TeacherProfile


def is_admin(user):
    return user.is_superuser


# Teacher List
@login_required
@user_passes_test(is_admin)
def teacher_list(request):
    teachers = TeacherProfile.objects.all()

    return render(request, "teachers/teacher_list.html", {
        "teachers": teachers
    })


# Teacher Detail
@login_required
@user_passes_test(is_admin)
def teacher_detail(request, id):
    teacher = get_object_or_404(TeacherProfile, id=id)

    return render(request, "teachers/teacher_detail.html", {
        "teacher": teacher
    })


# Add Teacher
@login_required
@user_passes_test(is_admin)
def teacher_create(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")
        phone = request.POST.get("phone")
        address = request.POST.get("address")
        department = request.POST.get("department")

        user = User.objects.create_user(
            username=username,
            password=password
        )

        TeacherProfile.objects.create(
            user=user,
            phone=phone,
            address=address,
            department=department
        )

        return redirect("teacher_list")

    return render(request, "teachers/teacher_form.html")


# Edit Teacher
@login_required
@user_passes_test(is_admin)
def teacher_edit(request, id):

    teacher = get_object_or_404(TeacherProfile, id=id)

    if request.method == "POST":

        teacher.user.username = request.POST.get("username")
        teacher.user.save()

        teacher.phone = request.POST.get("phone")
        teacher.address = request.POST.get("address")
        teacher.department = request.POST.get("department")

        teacher.save()

        return redirect("teacher_list")

    return render(request, "teachers/teacher_edit.html", {
        "teacher": teacher
    })


# Delete Teacher
@login_required
@user_passes_test(is_admin)
def teacher_delete(request, id):

    teacher = get_object_or_404(TeacherProfile, id=id)

    if request.method == "POST":
        teacher.user.delete()
        return redirect("teacher_list")

    return render(request, "teachers/teacher_delete.html", {
        "teacher": teacher
    })