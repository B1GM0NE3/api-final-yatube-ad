from rest_framework import permissions


class IsAuthorOrReadOnly(permissions.BasePermission):
    """Изменять и удалять объект может только его автор.

    Всем остальным (в том числе неаутентифицированным пользователям)
    доступны только безопасные методы.
    """

    message = 'Изменять и удалять можно только собственный контент.'

    def has_object_permission(self, request, view, obj):
        return (
            request.method in permissions.SAFE_METHODS
            or obj.author == request.user
        )


class ReadOnlyOrAuthenticated(permissions.BasePermission):
    """Анонимным пользователям — только чтение, авторизованным — всё."""

    def has_permission(self, request, view):
        return (
            request.method in permissions.SAFE_METHODS
            or request.user.is_authenticated
        )
