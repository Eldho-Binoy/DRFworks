from rest_framework.permissions import BasePermission

class IsOwner(BasePermission):
    #obj level permission
    def has_object_permission(self,request,view,obj):
        return obj.user==request.user