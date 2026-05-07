from rest_framework import serializers
from .models import Task


class TaskSerializer(serializers.ModelSerializer):

    class Meta:
        model = Task
        fields = '__all__'

        read_only_fields = (
            'created_at',
            'updated_at',
        )

    def validate_title(self, value):

        if len(value) < 3:
            raise serializers.ValidationError(
                "Title минимум 3 символа"
            )

        return value

    def validate_description(self, value):

        if not value.strip():
            raise serializers.ValidationError(
                "Description не может быть пустым"
            )

        return value