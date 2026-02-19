from django.shortcuts import render

def home(request):
      return render(request,template_name='home.html')
def about(request):
    return render(request, template_name='about.html')
def contact(request):
    return render(request,template_name='contact.html')
def aloqa(request):
    return render(request,template_name='aloqa.html')
def men(request):
    return render(request,template_name='men.html')