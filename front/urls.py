from . import views
from django.urls import path

app_name = 'front'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('projects/', views.projetcs, name='projects'),
    path('contact/', views.contact, name='contact'),
    path('ai/', views.ai, name='ai'),
    path('climascence/', views.climascence, name='climascence'),
    path('agrotech/', views.agrotech, name='agrotech'),
]