from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone
from django.shortcuts import get_object_or_404

from .models import Attendance
from .serializers import AttendanceSerializer, AttendanceCheckInSerializer, AttendanceCheckOutSerializer
from employee.models import Employee

# ================= Employee Attendance Views =================

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def check_in(request):
    try:
        employee = Employee.objects.get(user=request.user)
    except Employee.DoesNotExist:
        return Response({"error": "Employee profile not found"}, status=status.HTTP_404_NOT_FOUND)

    today = timezone.now().date()

    # Check if attendance already exists
    attendance, created = Attendance.objects.get_or_create(
        employee=employee,
        date=today,
        defaults={"check_in_time": timezone.now().time()}
    )

    if not created and attendance.check_in_time:
        return Response({"error": "Already checked in today"}, status=status.HTTP_400_BAD_REQUEST)

    # Update notes if provided
    serializer = AttendanceCheckInSerializer(data=request.data)
    if serializer.is_valid():
        if 'notes' in serializer.validated_data:
            attendance.notes = serializer.validated_data['notes']
            attendance.save()

        # Calculate status (present/late)
        standard_start_time = Attendance.standard_start_time
        if attendance.check_in_time > standard_start_time:
            attendance.status = 'late'
            attendance.save()
        else:
            attendance.status = 'present'
            attendance.save()

        return Response(AttendanceSerializer(attendance).data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def check_out(request):
    try:
        employee = Employee.objects.get(user=request.user)
    except Employee.DoesNotExist:
        return Response({"error": "Employee profile not found"}, status=status.HTTP_404_NOT_FOUND)

    today = timezone.now().date()
    attendance = Attendance.objects.filter(employee=employee, date=today).first()

    if not attendance or not attendance.check_in_time:
        return Response({"error": "No check-in record found for today"}, status=status.HTTP_400_BAD_REQUEST)

    if attendance.check_out_time:
        return Response({"error": "Already checked out today"}, status=status.HTTP_400_BAD_REQUEST)

    serializer = AttendanceCheckOutSerializer(data=request.data)
    if serializer.is_valid():
        attendance.check_out_time = timezone.now().time()
        if 'notes' in serializer.validated_data:
            attendance.notes += f"\nCheck-out notes: {serializer.validated_data['notes']}"
        attendance.save()  # triggers working_hours calculation
        return Response(AttendanceSerializer(attendance).data)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
