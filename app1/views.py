from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate, get_user_model
from django.http import JsonResponse
import json
from .decorators import login_required, role_required
from .utils import generate_jwt
# Create your views here.

User = get_user_model()

@csrf_exempt
def signin(request):
    if request.method == 'POST':
        email = request.POST.get("mail")
        password = request.POST.get("password")
        role = request.POST.get('role')
        if not request.user:
            User.objects.create_user(username=email, password=password, role=role)

        user = authenticate(request, username=email, password=password)
        token = generate_jwt(user)
        print(generate_jwt(user))
        response = JsonResponse({"message": "Login successful"})

        # ✅ Set JWT as an HttpOnly cookie
        response.set_cookie(
            key='jwt',
            value=token,
            httponly=True,
            secure=False,     # True for production (HTTPS), False for local dev if needed
            samesite=None,  # Or 'Strict'/'None' depending on your CSRF strategy
            max_age=24 * 60 * 60  # 1 day
        )
        return response
            
@role_required('buyer')
def get_products(request):
    return JsonResponse({"Prod": "Mac"})

@csrf_exempt
def signup(request):
    if request.method == "POST":
        data = json.loads(request.body)
        print(data)
        email = data['mail']
        role = data['role']
        password = data['password']
        if User.objects.filter(username=email).exists():
            return JsonResponse({'status':'failed', 'msg':'user exists'}, status = 403)
        User.objects.create_user(username=email,role=role,password=password)
        user = authenticate(username=email, password=password)
        token = generate_jwt(user)
        response = JsonResponse({'status':'Success', 'msg':'Signup Done'}, status = 200)
        response.set_cookie(
            key='jwt',
            value=token,
            httponly=True,
            samesite=False,
            max_age=60 * 60
        )
        return response

        
@login_required
@csrf_exempt
def get_user(requets):
    users = User.objects.all()
    for user in users:
        print(user.username, user.email)
    
    return JsonResponse({"status":"Success"})