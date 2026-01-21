# employee/serializers.py
from rest_framework import serializers
from .models import Employee

# employee/serializers.py
from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Employee

User = get_user_model()

class EmployeeCreateSerializer(serializers.ModelSerializer):
    username = serializers.CharField(write_only=True)
    password = serializers.CharField(write_only=True)

    class Meta:
        model = Employee
        fields = [
            'username', 'password',
            'employee_code', 'department',
            'designation', 'phone',
            'joining_date'
        ]

    def create(self, validated_data):
        username = validated_data.pop('username')
        password = validated_data.pop('password')

        user = User.objects.create_user(
            username=username,
            password=password,
            role='employee'
        )

        employee = Employee.objects.create(
            user=user,
            **validated_data
        )

        return employee
