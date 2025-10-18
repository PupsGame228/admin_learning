from django.urls import path
from . import views

app_name = 'firstapp'  # Определите пространство имен приложения

urlpatterns = [
    path('', views.index, name='index'),  # Убедитесь, что эта строка есть
    path('course/', views.CourseListView.as_view(), name='course'),
    path('teachers/', views.TeacherListView.as_view(), name='teachers'),
    path('teacher/<int:pk>/', views.TeacherDetailView.as_view(), name='teacher-detail'),  # <--- ДОБАВЬ ЭТУ СТРОКУ!
    path('course/<int:pk>/', views.CourseDetailView.as_view(), name='course-detail'),
]
