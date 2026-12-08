from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Task
from .serializers import *

# Create your views here.


@api_view(['GET', 'POST'])
def task_list(request):
    if request.method == 'GET':
        tasks = Task.objects.all()
        serializers = TaskSerializer(tasks, many=True)
        return Response(serializers.data, status=status.HTTP_200_OK)
    
    if request.method == 'POST':
        serializers = TaskSerializer(data=request.data)
        if serializers.is_valid():
            serializers.save()
            return Response(serializers.data, status=status.HTTP_200_OK)
    return Response(serializers.errors, status=status.HTTP_400_BAD_REQUEST)
        





@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def task_detail_api_view(request, pk):
    task = Task.objects.filter(id=pk).first()
    if task is None:
        return Response({'error': 'Task doesnt exist'}, status=status.HTTP_404_NOT_FOUND)
    if request.method == 'GET':
        serializer = TaskSerializer(task)
        return Response(serializer.data)
    if request.method == 'PUT' or request.method == 'PATCH':
        is_partial = request.method == 'PATCH'
        serializer = TaskSerializer(task, data= request.data, partial=is_partial)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    if request.method == 'DELETE':
        task.delete()
        return Response({'message': 'TASK deleted'})




@api_view(['GET'])
def task_list_without_serializer(request):
    tasks = Task.objects.all()
    data = []
    for task in tasks:
        data.append({
            'id': task.id,
            'title': task.title,
            'description': task.description,
            'is_completed': task.is_completed
        })

    return Response(data, status=status.HTTP_200_OK)





@api_view(['POST'])
def task_create_without_serializer(request):
    task = Task()
    task.title = request.data['title']
    task.description = request.data['description']
    task.is_completed = request.data.get('is_completed', False)
    task.save()
    return Response({'message': 'Task created successfully'})






@api_view(['GET'])
def task_detail_without_serializer(request, pk):
    task = Task.objects.filter(id=pk).first()
    if task is None:
        return Response({'error': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)

    data = {
        'id': task.id,
        'title': task.title,
        'description': task.description,
        'is_completed': task.is_completed
    }
    return Response(data, status=status.HTTP_200_OK)







@api_view(['PUT', 'PATCH'])
def task_update_without_serializer(request, pk):
    task = Task.objects.filter(id=pk).first()
    if task is None:
        return Response({'error': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)

    task.title = request.data.get('title', task.title)
    task.description = request.data.get('description', task.description)
    task.is_completed = request.data.get('is_completed', task.is_completed)
    task.save()
    return Response({'message': 'Task updated successfully'})






@api_view(['DELETE'])
def task_delete_without_serializer(request, pk):
    task = Task.objects.filter(id=pk).first()
    if task is None:
        return Response({'error': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)

    task.delete()
    return Response({'message': 'Task deleted successfully'}, status=status.HTTP_200_OK)