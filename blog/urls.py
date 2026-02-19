from django.urls import path
from .views import home ,about, contact, aloqa, men


urlpatterns = [
    path('home/',home,name='home'),
    path('about/',about,name='about'),
    path('contact/',contact,name='contact'),
    path('aloqa/',aloqa,name='aloqa'),
    path('men/',men,name='men'),
]