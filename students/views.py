from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import StudentForm
from .models import Student

def student_list(request):
    query = request.GET.get("q", "").strip()
    students = Student.objects.all()
    if query:
        students = students.filter(Q(name__icontains=query) | Q(email__icontains=query))
    return render(request, "students/student_list.html", {
        "students": students,
        "query": query,
        "total": Student.objects.count(),
    })

def student_add(request):
    form = StudentForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        student = form.save()
        messages.success(request, f"{student.name} was added to the student records.")
        return redirect("student_list")
    return render(request, "students/student_form.html", {"form": form, "heading": "Add a student", "submit_label": "Create student"})

def student_edit(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=student)
    if request.method == "POST" and form.is_valid():
        student = form.save()
        messages.success(request, f"{student.name}'s details were updated.")
        return redirect("student_list")
    return render(request, "students/student_form.html", {"form": form, "student": student, "heading": "Edit student", "submit_label": "Save changes"})

def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        name = student.name
        student.delete()
        messages.success(request, f"{name} was removed from the student records.")
        return redirect("student_list")
    return render(request, "students/student_confirm_delete.html", {"student": student})
