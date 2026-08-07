from django.shortcuts import render, redirect, get_object_or_404
from .models import Attendance
from students.models import Student


def attendance_list(request):
    attendances = Attendance.objects.select_related("student").order_by("-date")

    return render(request, "attendance/attendance_list.html", {
        "attendances": attendances
    })


def attendance_create(request):
    students = Student.objects.all()

    if request.method == "POST":
        student_id = request.POST.get("student")
        date = request.POST.get("date")
        status = request.POST.get("status")

        Attendance.objects.create(
            student_id=student_id,
            date=date,
            status=status
        )

        return redirect("attendance_list")

    return render(request, "attendance/attendance_form.html", {
        "students": students
    })


def attendance_delete(request, id):
    attendance = get_object_or_404(Attendance, id=id)

    if request.method == "POST":
        attendance.delete()
        return redirect("attendance_list")

    return render(request, "attendance/attendance_confirm_delete.html", {
        "attendance": attendance
    })