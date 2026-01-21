from rest_framework import serializers
from .models import Attendance

class AttendanceSerializer(serializers.ModelSerializer):
    employee_code = serializers.CharField(source='employee.employee_code', read_only=True)
    employee_name = serializers.CharField(source='employee.user.get_full_name', read_only=True)
    department_name = serializers.CharField(source='employee.department.name', read_only=True)

    class Meta:
        model = Attendance
        fields = [
            'id', 'employee', 'employee_code', 'employee_name', 'department_name',
            'date', 'check_in_time', 'check_out_time', 'status', 'working_hours',
            'notes', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'status', 'working_hours', 'created_at', 'updated_at', 'employee_code', 'employee_name', 'department_name']

class AttendanceCheckInSerializer(serializers.Serializer):
    """Serializer for employee check-in (automatic time)"""
    notes = serializers.CharField(required=False, allow_blank=True)

class AttendanceCheckOutSerializer(serializers.Serializer):
    """Serializer for employee check-out"""
    notes = serializers.CharField(required=False, allow_blank=True)
