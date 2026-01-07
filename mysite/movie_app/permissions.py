from rest_framework import permissions



from rest_framework.permissions import BasePermission, SAFE_METHODS

class CheckMovieStatus(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True

        if not request.user.is_authenticated:
            return False

        return request.user.status == obj.status

