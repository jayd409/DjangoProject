from django.shortcuts import render, redirect
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from .models import UserDetails
import json

def hello_world(request):
    return HttpResponse("Hello, world!")

def signup(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        user = UserDetails(username=username, email=email, password=password)
        user.save()
        return redirect('login')
    return render(request, 'signup.html')

def login_view(request):
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']
        try:
            user = UserDetails.objects.get(email=email, password=password)
            return HttpResponse("Login successful! Welcome " + user.username)
        except:
            return HttpResponse("Invalid email or password!")
    return render(request, 'login.html')

def get_all_users(request):
    users = UserDetails.objects.all()
    data = list(users.values())
    return JsonResponse(data, safe=False)

def get_user_by_email(request, email):
    try:
        user = UserDetails.objects.get(email=email)
        data = {'username': user.username, 'email': user.email}
        return JsonResponse(data)
    except:
        return JsonResponse({'error': 'User not found'})

@csrf_exempt
def update_user(request, username):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user = UserDetails.objects.get(username=username)
            user.password = data.get('password', user.password)
            user.username = data.get('username', user.username)
            user.save()
            return JsonResponse({'message': 'User updated successfully'})
        except Exception as e:
            return JsonResponse({'error': str(e)})

@csrf_exempt
def delete_user(request, username):
    if request.method == 'DELETE':
        try:
            user = UserDetails.objects.get(username=username)
            user.delete()
            return JsonResponse({'message': 'User deleted successfully'})
        except Exception as e:
            return JsonResponse({'error': str(e)})