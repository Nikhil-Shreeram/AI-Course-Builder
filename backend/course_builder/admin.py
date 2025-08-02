from django.contrib import admin
from .models import Course, Lesson, Exercise

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('topic', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('topic',)

class ExerciseInline(admin.TabularInline):
    model = Exercise
    extra = 1

@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('title', 'course', 'order')
    list_filter = ('course',)
    search_fields = ('title', 'content')
    inlines = [ExerciseInline]

@admin.register(Exercise)
class ExerciseAdmin(admin.ModelAdmin):
    list_display = ('question', 'lesson')
    list_filter = ('lesson__course',)
    search_fields = ('question',)
