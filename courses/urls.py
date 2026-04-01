from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    StudentViewSet,
    CourseViewSet,
    InstructorViewSet,
    EnrollmentViewSet,
    CourseStudentsAPIView
)

router = DefaultRouter()
router.register(r'students', StudentViewSet)
router.register(r'courses', CourseViewSet)
router.register(r'instructors', InstructorViewSet)
router.register(r'enrollments', EnrollmentViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('courses/<int:course_id>/students/', CourseStudentsAPIView.as_view(), name='course-students'),
]
