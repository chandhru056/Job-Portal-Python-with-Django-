from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('register/', views.register, name='register'),

    path(
        'job/<int:pk>/',
        views.job_detail,
        name='job_detail'
    ),

    path(
        'apply/<int:pk>/',
        views.apply_job,
        name='apply_job'
    ),

    path(
        'my-applications/',
        views.my_applications,
        name='my_applications'
    ),
]