

from django.contrib.auth import get_user_model
from django.contrib.auth.models import AnonymousUser
from .utils import decode_jwt
User = get_user_model()

class JWTMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        # auth_header = request.headers.get('Authorization')
        # if auth_header and auth_header.startswith("Bearer "):
        #     auth_token = auth_header.split(" ")
        #     token = auth_token[1]
        #     payload = decode_jwt(token)
        #     if payload:
        #         try:
        #             request.user = User.objects.get(id=payload['id'])
        #         except User.DoesNotExist:
        #             request.user = AnonymousUser()
        #     else:
        #         request.user = AnonymousUser()
        # else:
        #     request.user = AnonymousUser()
        return self.get_response(request)



