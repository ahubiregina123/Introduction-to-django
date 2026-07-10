## How to render a string or html tag
# from django.http import HttpResponse

# def homepage(request):
#     return HttpResponse('<h1> Hello I am Home Page </h1>')

## How to render a html document
from django.shortcuts import render

def homepage(request):
    return render(request, 'home.html')


