from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from accounts.serializers import UserSerializer
from accounts.permissions import IsAdminOrHR
from .serializers import EmployeeCreateSerializer
from .models import Employee
from departments.models import Department
from rest_framework.permissions import IsAdminUser, IsAuthenticated,AllowAny
from django.shortcuts import get_object_or_404
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken

@api_view(['POST'])
@permission_classes([IsAdminOrHR])
def create_employee(request):
    data = request.data.copy()
    data['role'] = 'employee'

    serializer = UserSerializer(data=data)
    if serializer.is_valid():
        user = serializer.save()

        Employee.objects.create(
            user=user,
            employee_code=data.get('employee_code'),
            department_id=data.get('department'),
            designation=data.get('designation'),
            phone=data.get('phone'),
            joining_date=data.get('joining_date'),
            address=data.get('address', ''),
            date_of_birth=data.get('date_of_birth')
        )

        return Response({"message": "Employee created successfully"}, status=201)

    return Response(serializer.errors, status=400)





# List all employees (authenticated users)
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def list_employees(request):
    employees = Employee.objects.all()
    serializer = EmployeeCreateSerializer(employees, many=True)
    return Response(serializer.data)

# Get employee details (authenticated users)
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_employee(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    serializer = EmployeeCreateSerializer(employee)
    return Response(serializer.data)

# Update employee (admin only)
@api_view(['PUT', 'PATCH'])
@permission_classes([IsAdminUser])
def update_employee(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    serializer = EmployeeCreateSerializer(employee, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# Delete employee (admin only)
@api_view(['DELETE'])
@permission_classes([IsAdminUser])
def delete_employee(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    employee.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)





@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):
    username = request.data.get('username')
    password = request.data.get('password')

    if not username or not password:
        return Response(
            {"error": "Username and password required"},
            status=status.HTTP_400_BAD_REQUEST
        )

    user = authenticate(request=request,username=username, password=password)

    if user is None:
        return Response(
            {"error": "Invalid credentials"},
            status=status.HTTP_401_UNAUTHORIZED
        )

    refresh = RefreshToken.for_user(user)

    return Response({
        "access": str(refresh.access_token),
        "refresh": str(refresh),
        "role": user.role,
        "username": user.username
    })
