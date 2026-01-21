from datetime import time, datetime
from django.db import models
from employee.models import Employee

class Attendance(models.Model):
    STATUS_CHOICES = [
        ('present', 'Present'),
        ('absent', 'Absent'),
        ('late', 'Late'),
        ('half_day', 'Half Day'),
    ]

    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='attendances')
    date = models.DateField(auto_now_add=True)  # automatically set today
    check_in_time = models.TimeField(null=True, blank=True)
    check_out_time = models.TimeField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='present')
    working_hours = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Standard office start time
    standard_start_time = time(9, 0)  # 9:00 AM

    class Meta:
        unique_together = ['employee', 'date']
        ordering = ['-date', '-created_at']

    def __str__(self):
        return f"{self.employee.employee_code} - {self.date} - {self.status}"

    def calculate_working_hours(self):
        if self.check_in_time and self.check_out_time:
            check_in = datetime.combine(datetime.today(), self.check_in_time)
            check_out = datetime.combine(datetime.today(), self.check_out_time)
            duration = check_out - check_in
            hours = duration.total_seconds() / 3600
            return round(hours, 2)
        return None

    def save(self, *args, **kwargs):
        # If check-in time is set and status is not manually set
        if self.check_in_time and not self.status:
            if self.check_in_time > self.standard_start_time:
                self.status = 'late'
            else:
                self.status = 'present'
        # Calculate working hours automatically
        if not self.working_hours:
            self.working_hours = self.calculate_working_hours()
        super().save(*args, **kwargs)
