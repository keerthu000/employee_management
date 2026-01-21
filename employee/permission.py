from rest_framework.permissions import BasePermission

class IsEmployee(BasePermission):
    """
    Allows access only to users with role 'employee'.
    """

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.role == 'employee')
