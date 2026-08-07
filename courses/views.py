from django.shortcuts import render, redirect, get_object_or_404
from .models import Course, Subject


# ---------------- COURSES ----------------

def course_list(request):
    courses = Course.objects.all()

    return render(request, "courses/course_list.html", {
        "courses": courses
    })


def course_create(request):
    if request.method == "POST":
        name = request.POST.get("name")
        code = request.POST.get("code")
        description = request.POST.get("description")
        credits = request.POST.get("credits") or 3

        Course.objects.create(
            name=name,
            code=code,
            description=description,
            credits=credits
        )

        return redirect("course_list")

    return render(request, "courses/course_form.html")


def course_edit(request, id):
    course = get_object_or_404(Course, id=id)

    if request.method == "POST":
        course.name = request.POST.get("name")
        course.code = request.POST.get("code")
        course.description = request.POST.get("description")
        course.credits = request.POST.get("credits") or 3
        course.save()

        return redirect("course_list")

    return render(request, "courses/course_edit.html", {
        "course": course
    })


def course_delete(request, id):
    course = get_object_or_404(Course, id=id)

    if request.method == "POST":
        course.delete()
        return redirect("course_list")

    return render(request, "courses/course_delete.html", {
        "course": course
    })


# ---------------- SUBJECTS ----------------

def subject_list(request):
    subjects = Subject.objects.select_related("course").all()

    return render(request, "courses/subject_list.html", {
        "subjects": subjects
    })


def subject_create(request):
    courses = Course.objects.all()

    if request.method == "POST":
        course_id = request.POST.get("course")
        name = request.POST.get("name")
        code = request.POST.get("code")
        description = request.POST.get("description")
        credits = request.POST.get("credits") or 3

        Subject.objects.create(
            course_id=course_id,
            name=name,
            code=code,
            description=description,
            credits=credits
        )

        return redirect("subject_list")

    return render(request, "courses/subject_form.html", {
        "courses": courses
    })


def subject_edit(request, id):
    subject = get_object_or_404(Subject, id=id)
    courses = Course.objects.all()

    if request.method == "POST":
        subject.course_id = request.POST.get("course")
        subject.name = request.POST.get("name")
        subject.code = request.POST.get("code")
        subject.description = request.POST.get("description")
        subject.credits = request.POST.get("credits") or 3
        subject.save()

        return redirect("subject_list")

    return render(request, "courses/subject_edit.html", {
        "subject": subject,
        "courses": courses
    })


def subject_delete(request, id):
    subject = get_object_or_404(Subject, id=id)

    if request.method == "POST":
        subject.delete()
        return redirect("subject_list")

    return render(request, "courses/subject_delete.html", {
        "subject": subject
    })