from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('contact/', views.contact, name='contact'),
    path('training/', views.training, name='training'),
    path('projects/', views.projects, name='projects'),
    path('blog/', views.blog, name='blog'),
]