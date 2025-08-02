from rest_framework import generics, status
from rest_framework.response import Response
# Use absolute import paths
from course_builder.models import Course
from course_builder.api.serializers import CourseSerializer, CourseCreateSerializer
from course_builder.services import scraping_service, ai_service, video_service

class CourseGenerateAPIView(generics.CreateAPIView):
    serializer_class = CourseCreateSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        topic = serializer.validated_data['topic']

        course = Course.objects.create(topic=topic, status='GENERATING')

        try:
            scraped_text = scraping_service.search_and_scrape_topic(topic)
            if not scraped_text:
                course.status = 'FAILED'
                course.save()
                return Response({"error": "Failed to scrape content for the topic."}, status=status.HTTP_400_BAD_REQUEST)

            course_data = ai_service.generate_course_structure_from_text(topic, scraped_text)
            if not course_data or 'lessons' not in course_data:
                course.status = 'FAILED'
                course.save()
                return Response({"error": "Failed to generate course structure with AI."}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

            video_urls = video_service.find_relevant_videos(topic, num_videos=len(course_data['lessons']))

            for i, lesson_data in enumerate(course_data['lessons']):
                from course_builder.models import Lesson, Exercise
                
                video_url = video_urls[i] if i < len(video_urls) else None

                lesson = Lesson.objects.create(
                    course=course,
                    title=lesson_data.get('title', 'Untitled Lesson'),
                    content=lesson_data.get('content', ''),
                    video_url=video_url,
                    order=i
                )

                if 'exercises' in lesson_data:
                    for j, exercise_data in enumerate(lesson_data['exercises']):
                        Exercise.objects.create(
                            lesson=lesson,
                            question=exercise_data.get('question', ''),
                            choices=exercise_data.get('choices'),
                            answer=exercise_data.get('answer', ''),
                            order=j
                        )
            
            course.status = 'COMPLETED'
            course.save()

        except Exception as e:
            course.status = 'FAILED'
            course.save()
            return Response({"error": "An unexpected error occurred during course generation."}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        response_serializer = CourseSerializer(course)
        return Response(response_serializer.data, status=status.HTTP_201_CREATED)


class CourseDetailAPIView(generics.RetrieveAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    lookup_field = 'pk'
