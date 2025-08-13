# api/views.py
from rest_framework import generics, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Course, Instructor
from .serializers import CourseSerializer, InstructorSerializer

# --- Courses: Class-Based Views (List/Create + Retrieve/Update/Delete) ---

class CourseListCreateView(generics.ListCreateAPIView):
    serializer_class = CourseSerializer

    def get_queryset(self):
        qs = Course.objects.select_related('instructor').order_by('-created_at')
        instructor_id = self.request.query_params.get('instructor_id')
        if instructor_id:
            qs = qs.filter(instructor_id=instructor_id)
        return qs


class CourseDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Course.objects.select_related('instructor')
    serializer_class = CourseSerializer


# --- Instructors: Function-Based View (GET/POST) ---

@api_view(['GET', 'POST'])
def instructors_view(request):
    if request.method == 'GET':
        instructors = Instructor.objects.all().order_by('name')
        data = InstructorSerializer(instructors, many=True).data
        return Response(data)

    # POST
    serializer = InstructorSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(serializer.data, status=status.HTTP_201_CREATED)
