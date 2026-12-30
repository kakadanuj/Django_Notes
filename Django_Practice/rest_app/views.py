from rest_framework.decorators import api_view
from rest_framework.response import Response

from rest_app.models import Student
from rest_app.serializers import StudentSerializer


# Day 12: GET (read). http://127.0.0.1:8000/rest_app/display_student/
@api_view(['GET'])
def display_student(request):
    student_data = Student.objects.all()
    serializer = StudentSerializer(student_data, many=True)
    return Response(serializer.data)


# Day 14: POST (create). http://127.0.0.1:8000/rest_app/add_student/
@api_view(['POST'])
def add_student(request):
    serializer = StudentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)   # Created
    return Response(serializer.errors, status=400)     # Bad Request


# PUT (full update). http://127.0.0.1:8000/rest_app/update_student/1/
@api_view(['PUT'])
def update_student(request, pk):
    try:
        student = Student.objects.get(pk=pk)
    except Student.DoesNotExist:
        return Response(status=404)                    # Not Found

    serializer = StudentSerializer(student, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=400)


# PATCH (partial update). http://127.0.0.1:8000/rest_app/partial_update_student/1/
@api_view(['PATCH'])
def partial_update_student(request, pk):
    try:
        student = Student.objects.get(pk=pk)
    except Student.DoesNotExist:
        return Response(status=404)

    serializer = StudentSerializer(student, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=400)


# DELETE. http://127.0.0.1:8000/rest_app/delete_student/1/
@api_view(['DELETE'])
def delete_student(request, pk):
    try:
        student = Student.objects.get(pk=pk)
    except Student.DoesNotExist:
        return Response(status=404)

    student.delete()
    return Response(status=204)                        # No Content
