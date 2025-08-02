from rest_framework import serializers
# Use absolute import path to prevent circular dependencies
from course_builder.models import Course, Lesson, Exercise

class ExerciseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Exercise
        fields = ['question', 'choices', 'answer', 'order']

class LessonSerializer(serializers.ModelSerializer):
    exercises = ExerciseSerializer(many=True, read_only=True)
    class Meta:
        model = Lesson
        fields = ['title', 'content', 'video_url', 'order', 'exercises']

class CourseSerializer(serializers.ModelSerializer):
    lessons = LessonSerializer(many=True, read_only=True)
    class Meta:
        model = Course
        fields = ['id', 'topic', 'status', 'created_at', 'lessons']

class CourseCreateSerializer(serializers.Serializer):
    topic = serializers.CharField(max_length=255, help_text="The topic you want to learn.")
