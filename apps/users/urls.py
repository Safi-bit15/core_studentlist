from django.urls import path
from .views import landing_page_view, student_list_view, student_regi_view

urlpatterns = [
    path('', landing_page_view, name='landing-page'),
    path('student-list/', student_list_view, name='student-list'),
    path('student_regi_view/', student_regi_view, name='student_regi_view'),
]

