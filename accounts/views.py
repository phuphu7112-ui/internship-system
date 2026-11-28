from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.core.exceptions import PermissionDenied
from django.shortcuts import render, redirect, get_object_or_404

from .forms import CustomUserCreationForm, InternshipRequestForm
from .models import InternshipRequest


def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('dashboard')
        messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})


@login_required
def user_logout(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('login')


def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            from django.contrib.auth.models import Group
            student_group, _ = Group.objects.get_or_create(name='Student')
            user.groups.add(student_group)
            messages.success(request, 'Your account was created. Please log in.')
            return redirect('login')
    else:
        form = CustomUserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})


@login_required
def dashboard(request):
    user = request.user
    if user.is_superuser or user.groups.filter(name='Admin').exists():
        role = 'Admin'
    elif user.groups.filter(name='Lecturer').exists():
        role = 'Lecturer'
    else:
        role = 'Student'

    if role == 'Student':
        requests = InternshipRequest.objects.filter(student=user).order_by('-created_at')
    elif role == 'Lecturer':
        requests = InternshipRequest.objects.all().order_by('-created_at')
    else:
        requests = InternshipRequest.objects.all().order_by('-created_at')

    return render(request, 'accounts/dashboard.html', {
        'user': user, 'role': role, 'requests': requests
    })


@login_required
def profile(request):
    return render(request, 'accounts/profile.html', {'profile_user': request.user})


@login_required
def lecturer_dashboard(request):
    if not (request.user.groups.filter(name='Lecturer').exists() or request.user.is_superuser):
        raise PermissionDenied
    requests = InternshipRequest.objects.all().order_by('-created_at')
    return render(request, 'accounts/lecturer_dashboard.html', {'requests': requests})


@login_required
def create_request(request):
    if not request.user.groups.filter(name='Student').exists() and not request.user.is_superuser:
        raise PermissionDenied
    if request.method == 'POST':
        form = InternshipRequestForm(request.POST)
        if form.is_valid():
            internship = form.save(commit=False)
            internship.student = request.user
            internship.save()
            messages.success(request, 'Internship request submitted.')
            return redirect('dashboard')
    else:
        form = InternshipRequestForm()
    return render(request, 'accounts/create_request.html', {'form': form})


@login_required
def update_request_status(request, pk):
    if not (request.user.groups.filter(name='Lecturer').exists() or request.user.is_superuser):
        raise PermissionDenied
    internship = get_object_or_404(InternshipRequest, pk=pk)
    if request.method == 'POST':
        status = request.POST.get('status')
        if status in dict(InternshipRequest.STATUS_CHOICES):
            internship.status = status
            internship.save(update_fields=['status'])
            messages.success(request, 'Request status updated.')
    return redirect('lecturer_dashboard')
@login_required
def lecturer_dashboard(request):
    if not (
        request.user.groups.filter(name='Lecturer').exists()
        or request.user.is_superuser
    ):
        raise PermissionDenied

    return render(request, 'accounts/lecturer_dashboard.html')
