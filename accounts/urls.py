from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('register/', views.register, name='register'),
    path('profile/', views.profile, name='profile'),
    path('lecturer/', views.lecturer_dashboard, name='lecturer_dashboard'),
    path('create-request/', views.create_request, name='create_request'),
    path('request/<int:pk>/status/', views.update_request_status, name='update_request_status'),
]
