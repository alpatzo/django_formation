# firstApp/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('students', views.get_students, name='get_students'),
    path('student/<int:pk>', views.get_student, name='get_student'),
    path('create', views.create_student, name='create_student'),
    path('update/<int:pk>', views.update_student, name='update_student'),
    path('delete/<int:pk>', views.delete_student, name='delete_student'),
]