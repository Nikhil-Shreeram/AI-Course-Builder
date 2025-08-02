import uuid
from django.db import models

class Course(models.Model):
    """
    Represents a full course generated for a specific topic.
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    topic = models.CharField(max_length=255, help_text="The main topic of the course.")
    created_at = models.DateTimeField(auto_now_add=True)
    # Status field to track generation progress
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('GENERATING', 'Generating'),
        ('COMPLETED', 'Completed'),
        ('FAILED', 'Failed'),
    ]
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='PENDING')

    def __str__(self):
        return f"Course on {self.topic}"

class Lesson(models.Model):
    """
    Represents a single lesson within a course.
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    course = models.ForeignKey(Course, related_name='lessons', on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    content = models.TextField(help_text="The main text content of the lesson.")
    video_url = models.URLField(blank=True, null=True, help_text="Optional URL to a relevant video.")
    order = models.PositiveIntegerField(default=0, help_text="Order of the lesson within the course.")

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title

class Exercise(models.Model):
    """
    Represents a practice exercise for a lesson.
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    lesson = models.ForeignKey(Lesson, related_name='exercises', on_delete=models.CASCADE)
    question = models.TextField()
    # For simplicity, we'll store choices as a JSON string.
    # In a more complex app, you might use a separate model for choices.
    choices = models.JSONField(null=True, blank=True, help_text="For multiple choice questions, e.g., {'A': 'Choice 1', 'B': 'Choice 2'}")
    answer = models.TextField(help_text="The correct answer.")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"Exercise for {self.lesson.title}"