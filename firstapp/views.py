from django.shortcuts import render
from django.views import generic
from .models import Course, Teacher, Faculty  # Обновленные импорты

def index(request):
    """
    Функция отображения для домашней страницы сайта.
    """
    # Генерация "количеств" некоторых главных объектов
    num_course = Course.objects.all().count()  # Исправлено
    num_teacher = Teacher.objects.all().count()  # Исправлено
    num_faculty = Faculty.objects.all().count()  # Исправлено

    # Отрисовка HTML-шаблона index.html с данными внутри
    return render(
        request,
        'index.html',
        context={
            'num_course': num_course,
            'num_teacher': num_teacher,
            'num_faculty': num_faculty
        },
    )

class CourseListView(generic.ListView):
    model = Course  # Исправлено

class CourseDetailView(generic.DetailView):
    model = Course  # Исправлено

class TeacherListView(generic.ListView):
    model = Teacher  # Исправлено
    template_name = 'firstapp/teacher_list.html'
    context_object_name = 'teacher_list'

class TeacherDetailView(generic.DetailView):
    model = Teacher  # Исправлено
    template_name = 'firstapp/teacher_detail.html'
    context_object_name = 'teacher'

