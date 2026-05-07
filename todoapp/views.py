from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Task
from .serializers import TaskSerializer


class TaskListCreateAPIView(APIView):

    def get(self, request):

        tasks = Task.objects.all()

        # FILTER
        is_completed = request.GET.get('is_completed')
        priority = request.GET.get('priority')

        if is_completed:
            tasks = tasks.filter(
                is_completed=is_completed.lower() == 'true'
            )

        if priority:
            tasks = tasks.filter(priority=priority)

        # SEARCH
        search = request.GET.get('search')

        if search:
            tasks = tasks.filter(
                title__icontains=search
            )

        # ORDERING
        ordering = request.GET.get('ordering')

        if ordering:
            tasks = tasks.order_by(ordering)

        serializer = TaskSerializer(tasks, many=True)

        return Response(serializer.data)

    def post(self, request):

        serializer = TaskSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class TaskDetailAPIView(APIView):

    def get_object(self, pk):

        try:
            return Task.objects.get(pk=pk)

        except Task.DoesNotExist:
            return None

    def get(self, request, pk):

        task = self.get_object(pk)

        if not task:
            return Response(
                {"error": "Task not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = TaskSerializer(task)

        return Response(serializer.data)

    def put(self, request, pk):

        task = self.get_object(pk)

        if not task:
            return Response(
                {"error": "Task not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = TaskSerializer(
            task,
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):

        task = self.get_object(pk)

        if not task:
            return Response(
                {"error": "Task not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        task.delete()

        return Response(
            {"message": "Deleted"},
            status=status.HTTP_204_NO_CONTENT
        )