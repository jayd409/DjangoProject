from django.urls import path
from . import views

urlpatterns = [
    path('', views.hello_world, name='hello'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.login_view, name='login'),
    path('users/', views.get_all_users, name='get_all_users'),
    path('users/<str:email>/', views.get_user_by_email, name='get_user_by_email'),
    path('users/<str:username>/update/', views.update_user, name='update_user'),
    path('users/<str:username>/delete/', views.delete_user, name='delete_user'),
]