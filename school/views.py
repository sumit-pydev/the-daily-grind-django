from django.shortcuts import render
from .models import Student
# Create your views here.

def home(request):
  #  student_data = Student.objects.all()
  #  student_data = Student.objects.filter(name__exact='Sumit')
  #  student_data = Student.objects.filter(name__iexact='sumit')
  #  student_data = Student.objects.filter(name__contains='t')
  #  student_data = Student.objects.filter(name__icontains='t') 
  #  student_data = Student.objects.filter(id__in = [1, 3, 4])
  #  student_data = Student.objects.filter(marks__in = [60, 90]) 
  #  student_data = Student.objects.filter(marks__gt = 60)
  #  student_data = Student.objects.filter(marks__gte = 60)
  #  student_data = Student.objects.filter(marks__lt = 60)
  #  student_data = Student.objects.filter(marks__lte = 60)
  #  student_data = Student.objects.filter(name__startswith='S')
  #  student_data = Student.objects.filter(name__istartswith='s')
  #  student_data = Student.objects.filter(name__endswith='m')

  print("Return:", student_data)
  print()
  print("SQL Query:", student_data.query)
  return render(request, 'school/home.html', {'students':student_data})
    