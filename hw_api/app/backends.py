from django.contrib.auth.backends import BaseBackend
from django.contrib.auth.models import User

class EmailBackend(BaseBackend):
    def authenticated(self,request,username,password):
        u=User.objects.get(email=username)

        if u:
            if u.check_password(password):
                return u
            else:
                return None
        else:
            return None