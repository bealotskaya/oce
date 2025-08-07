from django.shortcuts import render
from django.http import HttpResponse
from django.template.context_processors import request


def index (request):
    return render (request, 'main/main.html')

def about (request):
    return render (request, 'main/about.html')
