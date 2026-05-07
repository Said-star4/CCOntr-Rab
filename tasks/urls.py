from django.urls import path

from .views import (
    TaskListCreateAPIView,
    TaskDetailAPIView,
)

urlpatterns = [

    path(
        'tasks/',
        TaskListCreateAPIView.as_view(),
        name='task-list'
    ),

    path(
        'tasks/<int:pk>/',
        TaskDetailAPIView.as_view(),
        name='task-detail'
    ),
]

from django.contrib import admin
from django.urls import path, include

urlpatterns = [

    path('admin/', admin.site.urls),

    path('api/', include('tasks.urls')),
]