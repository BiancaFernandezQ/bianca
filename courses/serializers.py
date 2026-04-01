from rest_framework import serializers
from .models import Student, Course, Instructor, Enrollment

class InstructorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Instructor
        fields = '__all__'

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'
    
    def validate(self, data):
        from datetime import date
        date_of_birth = data.get('date_of_birth')
        if date_of_birth:
            today = date.today()
            age = today.year - date_of_birth.year - ((today.month, today.day) < (date_of_birth.month, date_of_birth.day))
            if age < 15:
                raise serializers.ValidationError({"date_of_birth": "Student must be at least 15 years old."})
        return data

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'
    
    def validate(self, data):
        start_date = data.get('start_date')
        end_date = data.get('end_date')
        if start_date and end_date and start_date >= end_date:
            raise serializers.ValidationError({"end_date": "End date must be after the start date."})
        return data

class EnrollmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enrollment
        fields = '__all__'

class CourseStudentListSerializer(serializers.ModelSerializer):
    students = serializers.SerializerMethodField()
    
    class Meta:
        model = Course
        fields = ['id', 'title', 'description', 'start_date', 'end_date', 'students']

    def get_students(self, obj):
        enrollments = obj.enrollments.all()
        students = [enrollment.student for enrollment in enrollments]
        return StudentSerializer(students, many=True).data
