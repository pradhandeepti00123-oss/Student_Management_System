from django.shortcuts import render
# Create your views here.

from students.models import Student

def student_list(request):
    students = Student.objects.all()
    return render(request,'student_list.html', {'students': students})

def student_create(request):
    if request.method == "POST":
            name=request.POST['name']
            email=request.POST['email']
            course=request.POST['course']
            age=request.POST['age']
            STO=Student.objects.get_or_create(name=name,email=email,course=course,age=age)
            if STO[1]:
                students=Student.objects.all()
                return render(request,'student_list.html',{'students':students})
    return render(request,'student_form.html')

def student_update(request,pk):
    student = Student.objects.get(id=pk)
    if request.method == "POST":
        student.name = request.POST['name']
        student.email = request.POST['email']
        student.course = request.POST['course']
        student.age = request.POST['age']
        student.save()
        students=Student.objects.all()
        return render(request,'student_list.html',{'students':students})
    return render(request, 'student_form.html', {'student': student})

def student_delete(request,pk):
    student = Student.objects.get(id=pk)
    if request.method == "POST":
        student.delete()
        students=Student.objects.all()
        return render(request,'student_list.html',{'students':students})
    return render(request, 'student_confirm_delete.html', {'student': student})




