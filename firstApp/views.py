# # firstApp/views.py
# from django.http import JsonResponse
# from django.views.decorators.csrf import csrf_exempt
# from .models import Student
# import json

# @csrf_exempt  # For testing with curl, but remove in production for POST
# def get_students(request):
#     if request.method == 'GET':
#         students = Student.objects.all()
#         # select * from studnets
#         # Convert to list of dictionaries
#         students_list = []
#         for student in students:
#             students_list.append({
#                 'id': student.id,
#                 'first_name': student.first_name,
#                 'last_name': student.last_name,
#                 'email': student.email,
#                 'age': student.age,
#                 'age': student.age,
#             })
        
#         return JsonResponse({
#             'students': students_list,
#             'count': len(students_list)
#         })
    
#     return JsonResponse({'error': 'Method not allowed'}, status=405)

# @csrf_exempt
# def get_student(request, pk):
#     student = Student.objects.get(id=pk)
#     # select * from studnets wheere id = pk
#     student_data = {
#         'id': student.id,
#         'first_name': student.first_name,
#         'last_name': student.last_name,
#         'email': student.email,
#         'age': student.age,
#         'is_active': student.is_active,
#     }
#     return JsonResponse({
#         'student': student_data,
#         'success': True
#     })


# # Create new student
# @csrf_exempt
# def create_student(request):
#     data = json.loads(request.body)
    
#     # Validate required fields
#     required_fields = ['first_name', 'last_name', 'email', 'age']
#     for field in required_fields:
#         if field not in data:
#             return JsonResponse({
#                 'error': f'Missing required field: {field}',
#                 'success': False
#             }, status=400)
    
#     # Create student
#     student = Student.objects.create(
#         first_name=data['first_name'],
#         last_name=data['last_name'],
#         email=data['email'],
#         age=data['age'],
#         is_active=data.get('is_active', True)  # Default to True if not provided
#     )
#     """
#     INSERT INTO students (
#     first_name,
#     last_name,
#     email,
#     age,
#     is_active
# )
# VALUES (
#     'John',
#     'Doe',
#     'john.doe@example.com',
#     22,
#     TRUE
# );
# """
#     student_data = {
#         'id': student.id,
#         'first_name': student.first_name,
#         'last_name': student.last_name,
#         'email': student.email,
#         'age': student.age,
#         'is_active': student.is_active,
#     }
#     return JsonResponse({
#         'message': 'Student created successfully',
#         'student': student_data,
#         'success': True
#     }, status=201)

# @csrf_exempt
# def update_student(request, pk):
#     student = Student.objects.get(id=pk)
#     data = json.loads(request.body)
    
#     # Update only provided fields
#     if 'first_name' in data:
#         student.first_name = data['first_name']
#     if 'last_name' in data:
#         student.last_name = data['last_name']
#     if 'email' in data:
#         student.email = data['email']
#     if 'age' in data:
#         student.age = data['age']
#     if 'is_active' in data:
#         student.is_active = data['is_active']
    
#     student.save()
#     """
#     UPDATE student
# SET
#     first_name = 'Ahmed',
#     last_name = 'Ben Ali',
#     age = 25,
#     is_active = FALSE
# WHERE id = 3;
# """
#     student_data = {
#         'id': student.id,
#         'first_name': student.first_name,
#         'last_name': student.last_name,
#         'email': student.email,
#         'age': student.age,
#         'is_active': student.is_active,
#     }
#     return JsonResponse({
#         'message': 'Student updated successfully',
#         'student': student_data,
#         'success': True
#     })
    
    
    
# @csrf_exempt
# def delete_student(request, pk):
#     student = Student.objects.get(id=pk)
#     student.delete()
#     """
#     DELETE FROM students
# WHERE id = 1;
# """
#     return JsonResponse({
#         'message': 'Student deleted successfully',
#         'success': True
#     })

# pip install djangorestframework==3.16.0
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from .models import Student
from .serializers import StudentSerializer
import json

@csrf_exempt
@require_http_methods(["GET"])
def get_students(request):
    """GET: List all students"""
    students = Student.objects.all()
    serializer = StudentSerializer(students, many=True)
    return JsonResponse({
        'students': serializer.data,
        'count': len(serializer.data)
    })

@csrf_exempt
@require_http_methods(["GET"])
def get_student(request, pk):
    """GET: Retrieve a specific student"""
    try:
        student = Student.objects.get(id=pk)
        serializer = StudentSerializer(student)
        return JsonResponse({
            'student': serializer.data,
            'success': True
        })
    except Student.DoesNotExist:
        return JsonResponse({
            'error': 'Student not found',
            'success': False
        }, status=404)

@csrf_exempt
@require_http_methods(["POST"])
def create_student(request):
    """POST: Create a new student"""
    json_data = json.loads(request.body)
    serializer = StudentSerializer(data=json_data)
    
    if serializer.is_valid():
        # Check for duplicate email
        email = serializer.validated_data.get('email')
        if Student.objects.filter(email=email).exists():
            return JsonResponse({
                'error': {'email': ['A student with this email already exists.']},
                'success': False
            }, status=400)
        
        student = serializer.save()
        student_data = StudentSerializer(student).data
        
        return JsonResponse({
            'message': 'Student created successfully',
            'student': student_data,
            'success': True
        }, status=201)
    
    return JsonResponse({
        'error': serializer.errors,
        'success': False
    }, status=400)

@csrf_exempt
@require_http_methods(["PUT", "PATCH"])
def update_student(request, pk):
    """PUT/PATCH: Update a student"""
    json_data = json.loads(request.body)
    try:
        student = Student.objects.get(id=pk)
    except Student.DoesNotExist:
        return JsonResponse({
            'error': 'Student not found',
            'success': False
        }, status=404)
    
    # Check for duplicate email if email is being updated
    email = json_data.get('email')
    if email and email != student.email and Student.objects.filter(email=email).exists():
        return JsonResponse({
            'error': {'email': ['A student with this email already exists.']},
            'success': False
        }, status=400)
    
    # Use partial=True for PATCH requests
    partial = (request.method == 'PATCH')
    serializer = StudentSerializer(student, data=json_data, partial=partial)
    
    if serializer.is_valid():
        student = serializer.save()
        student_data = StudentSerializer(student).data
        
        return JsonResponse({
            'message': 'Student updated successfully',
            'student': student_data,
            'success': True
        })
    
    return JsonResponse({
        'error': serializer.errors,
        'success': False
    }, status=400)

@csrf_exempt
@require_http_methods(["DELETE"])
def delete_student(request, pk):
    """DELETE: Remove a student"""
    try:
        student = Student.objects.get(id=pk)
        student.delete()
        return JsonResponse({
            'message': 'Student deleted successfully',
            'success': True
        })
    except Student.DoesNotExist:
        return JsonResponse({
            'error': 'Student not found',
            'success': False
        }, status=404)