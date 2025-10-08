
from django.http import JsonResponse


def login_required(view_func):
    def wrapper(request, *args, **kwargs):
        user = getattr(request, 'user', None)
        if not user:
            return JsonResponse({"error":'unauthorized'}, status=401)
        return view_func(request, *args, **kwargs)
    return wrapper

def role_required(required_role):
    def decorator(view_func):
        def wrapper(request, *args, **kwargs):
            user = getattr(request, 'user', None)
            if not user:
                return JsonResponse({"error":'unauthorized'}, status=401)
            if user.role != required_role:
                return JsonResponse({"error": "Forbidden"}, status=403)
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator

            

