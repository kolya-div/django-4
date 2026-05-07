from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def ay(request):
    return HttpResponse('salom bro ')

def ai(request):
    return HttpResponse('qalay')

def ab(request):
    return HttpResponse('salom')