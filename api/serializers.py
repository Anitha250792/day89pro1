# api/serializers.py
from rest_framework import serializers
from .models import Course, Instructor

class InstructorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Instructor
        fields = ['id', 'name', 'email']


class CourseSerializer(serializers.ModelSerializer):
    instructor = InstructorSerializer(read_only=True)
    instructor_id = serializers.PrimaryKeyRelatedField(
        source='instructor',
        queryset=Instructor.objects.all(),
        write_only=True
    )
    total_lessons = serializers.SerializerMethodField()

    class Meta:
        model = Course
        fields = [
            'id', 'title', 'description', 'lessons',
            'instructor', 'instructor_id',
            'total_lessons', 'created_at'
        ]
        read_only_fields = ['id', 'created_at', 'instructor', 'total_lessons']

    def get_total_lessons(self, obj):
        # Demonstration of SerializerMethodField
        return obj.lessons

    def validate_title(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError("Course title cannot be empty.")
        return value
