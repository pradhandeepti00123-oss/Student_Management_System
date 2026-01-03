from django.urls import path
from students.views import *

app_name='students'

urlpatterns = [
    path('student_list/',student_list, name='student_list'),
    path('student_create/',student_create, name='student_create'),
    path('student_update/<pk>/',student_update, name='student_update'),
    path('student_delete/<pk>/',student_delete, name='student_delete'),
]
