# firstApp/views.py
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Student
import json

@csrf_exempt  # For testing with curl, but remove in production for POST
def get_students(request):
    if request.method == 'GET':
        students = Student.objects.all()
        # select * from studnets
        # Convert to list of dictionaries
        students_list = []
        for student in students:
            students_list.append({
                'id': student.id,
                'first_name': student.first_name,
                'last_name': student.last_name,
                'email': student.email,
                'age': student.age,
                'age': student.age,
            })
        
        return JsonResponse({
            'students': students_list,
            'count': len(students_list)
        })
    
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def get_student(request, pk):
    student = Student.objects.get(id=pk)
    # select * from studnets wheere id = pk
    student_data = {
        'id': student.id,
        'first_name': student.first_name,
        'last_name': student.last_name,
        'email': student.email,
        'age': student.age,
        'is_active': student.is_active,
    }
    return JsonResponse({
        'student': student_data,
        'success': True
    })


# Create new student
@csrf_exempt
def create_student(request):
    data = json.loads(request.body)
    
    # Validate required fields
    required_fields = ['first_name', 'last_name', 'email', 'age']
    for field in required_fields:
        if field not in data:
            return JsonResponse({
                'error': f'Missing required field: {field}',
                'success': False
            }, status=400)
    
    # Create student
    student = Student.objects.create(
        first_name=data['first_name'],
        last_name=data['last_name'],
        email=data['email'],
        age=data['age'],
        is_active=data.get('is_active', True)  # Default to True if not provided
    )
    """
    INSERT INTO students (
    first_name,
    last_name,
    email,
    age,
    is_active
)
VALUES (
    'John',
    'Doe',
    'john.doe@example.com',
    22,
    TRUE
);
"""
    student_data = {
        'id': student.id,
        'first_name': student.first_name,
        'last_name': student.last_name,
        'email': student.email,
        'age': student.age,
        'is_active': student.is_active,
    }
    return JsonResponse({
        'message': 'Student created successfully',
        'student': student_data,
        'success': True
    }, status=201)

@csrf_exempt
def update_student(request, pk):
    student = Student.objects.get(id=pk)
    data = json.loads(request.body)
    
    # Update only provided fields
    if 'first_name' in data:
        student.first_name = data['first_name']
    if 'last_name' in data:
        student.last_name = data['last_name']
    if 'email' in data:
        student.email = data['email']
    if 'age' in data:
        student.age = data['age']
    if 'is_active' in data:
        student.is_active = data['is_active']
    
    student.save()
    """
    UPDATE student
SET
    first_name = 'Ahmed',
    last_name = 'Ben Ali',
    age = 25,
    is_active = FALSE
WHERE id = 3;
"""
    student_data = {
        'id': student.id,
        'first_name': student.first_name,
        'last_name': student.last_name,
        'email': student.email,
        'age': student.age,
        'is_active': student.is_active,
    }
    return JsonResponse({
        'message': 'Student updated successfully',
        'student': student_data,
        'success': True
    })
    
    
    
@csrf_exempt
def delete_student(request, pk):
    student = Student.objects.get(id=pk)
    student.delete()
    """
    DELETE FROM students
WHERE id = 1;
"""
    return JsonResponse({
        'message': 'Student deleted successfully',
        'success': True
    })



