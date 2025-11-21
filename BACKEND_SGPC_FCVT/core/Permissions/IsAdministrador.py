from rest_framework.permissions import BasePermission

class IsAdministrador(BasePermission):
    """
    Permite acceso solo a usuarios con rol = 'administrador'
    """

    def has_permission(self, request, view):
        return (
            request.user 
            and request.user.is_authenticated 
            and request.user.rol == "administrador"
        )
