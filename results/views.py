from django.shortcuts import render, redirect, get_object_or_404
from .models import Result
from students.models import Student
from courses.models import Subject


def result_list(request):
    results = Result.objects.select_related(
        "student",
        "subject"
    ).order_by("-created_at")

    return render(request, "results/result_list.html", {
        "results": results
    })


def result_create(request):
    students = Student.objects.all()
    subjects = Subject.objects.all()

    if request.method == "POST":
        student_id = request.POST.get("student")
        subject_id = request.POST.get("subject")
        marks = request.POST.get("marks")
        exam = request.POST.get("exam")

        Result.objects.create(
            student_id=student_id,
            subject_id=subject_id,
            marks=marks,
            exam=exam
        )

        return redirect("result_list")

    return render(request, "results/result_form.html", {
        "students": students,
        "subjects": subjects
    })


def result_delete(request, id):
    result = get_object_or_404(Result, id=id)

    if request.method == "POST":
        result.delete()
        return redirect("result_list")

    return render(request, "results/result_confirm_delete.html", {
        "result": result
    })