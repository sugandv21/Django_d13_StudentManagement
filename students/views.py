from django.shortcuts import render, redirect
from .models import Student
from .forms import StudentForm

# Template view (MTV) — shows form + list
def home(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = StudentForm()

    students = Student.objects.all().order_by('-created_at')
    return render(request, 'students/home.html', {'form': form, 'students': students})


# DRF ViewSet
from rest_framework import viewsets
from .serializers import StudentSerializer

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all().order_by('-created_at')
    serializer_class = StudentSerializer
