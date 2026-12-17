from django.urls import path
from .views import *

urlpatterns = [
    path('tasks/', task_list, name='task_list'),
    path('tasks/<int:pk>/', task_detail_api_view, name='task_detail'),
    path('tasks_no_serializer/', task_list_without_serializer, name='task_list_no_serializer'),
    path('tasks_no_serializer/create/', task_create_without_serializer, name='task_create_no_serializer'),
    path('tasks_no_serializer/<int:pk>/', task_detail_without_serializer, name='task_detail_no_serializer'),
    path('tasks_no_serializer/<int:pk>/update/', task_update_without_serializer, name='task_update_no_serializer'),
    path('tasks_no_serializer/<int:pk>/delete/', task_delete_without_serializer, name='task_delete_no_serializer'),
    path('tasks/', ReviewAPIView.as_view()),
    path('tasks/<int:pk>/', ReviewDetailAPIView.as_view()),

]
