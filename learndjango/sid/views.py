from django.shortcuts import render

# Create your views here.
def hello_html(request):
    return render(request, 'sid/hello.html')