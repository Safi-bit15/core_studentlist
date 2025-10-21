from django.shortcuts import render


def landing_page_view(request):
    return render(request, 'index.html')

def student_list_view(request):
    return render(request, 'students/student-list.html')


def student_regi_view(request):
    return render(request, 'students/student-reg.html')
