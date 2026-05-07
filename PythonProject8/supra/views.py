from django.shortcuts import HttpResponse
from django.shortcuts import render

def function1(request):
    return render(request ,'index.html')

def function2(request):
    return render(request ,'index.html')