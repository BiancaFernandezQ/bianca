from rest_framework import viewsets, views
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Student, Course, Instructor, Enrollment
from .serializers import (
    StudentSerializer, 
    CourseSerializer, 
    InstructorSerializer, 
    EnrollmentSerializer,
    CourseStudentListSerializer
)

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

class InstructorViewSet(viewsets.ModelViewSet):
    queryset = Instructor.objects.all()
    serializer_class = InstructorSerializer

class EnrollmentViewSet(viewsets.ModelViewSet):
    queryset = Enrollment.objects.all()
    serializer_class = EnrollmentSerializer

class CourseStudentsAPIView(views.APIView):
    """
    Custom API endpoint that retrieves a single course and all its currently enrolled students.
    """
    def get(self, request, course_id):
        course = get_object_or_404(Course, id=course_id)
        serializer = CourseStudentListSerializer(course)
        return Response(serializer.data)
