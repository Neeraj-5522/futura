from django.forms import ModelForm
from django.shortcuts import render, redirect

from demoapp.forms import Student, StudentForm,CollegeForm


# Create your views here.
def function(request):
    form=StudentForm()
    if request.method == 'POST':
        form=StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')

    return render(request,'index.html',{'form':form})

def student_view(request):
    data=Student.objects.all()
    return render(request,'clg_view.html',{'data':data})



def std_edit(request,id):
    data=Student.objects.get(id=id)
    form=StudentForm(instance=data)
    if request.method == 'POST':
        form=StudentForm(request.POST,instance=data)
        if form.is_valid():
            form.save()
            return redirect('clg_view')
    return render(request,'clg_edit.html',context={'form':form})

def std_delete(request,id):
    data=Student.objects.get(id=id)
    data.delete()
    return redirect('clg_view')

def Function2(request):
    form=CollegeForm()
    if request.method == 'POST':
        form=CollegeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('College')

    return render(request,'college.html',{'form':form})


def function2():
    return None