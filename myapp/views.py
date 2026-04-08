from django.shortcuts import render,HttpResponse, redirect, get_object_or_404
from .models import *
from .forms import * 
from django.core.mail import send_mail
from django.contrib.auth.models import User
from django.contrib import messages
from django.utils.crypto import get_random_string
from django.contrib.auth.hashers import make_password
from datetime import datetime,timedelta
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.views import PasswordResetView, PasswordResetConfirmView
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required

def Home(request):
    return render(request, 'home.html')

def Aboutus(request):
    return render(request, 'aboutus.html')

def Contact(request):
    if request.method == 'POST':
        form=ContactForm(request.POST)
        if form.is_valid():
            form.save()
            name=form.cleaned_data['name']
            email=form.cleaned_data['email']
            subject=form.cleaned_data['subject']
            message=form.cleaned_data['message']
            send_mail(
                subject,
                f'Message from {name} ({email}):\n\n{message}',
                email,
                ['annuthomas.c@gmail.com'],
            )
            # messages.success(request, 'Message sent! We will get back to you soon.')
            return render(request,'contactmessage.html')
    else:
        form=ContactForm()
    return render(request,'contact.html',{'form':form})

def register(request):
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            email = form.cleaned_data['email']
            if User.objects.filter(username=email).exists():
                messages.error(request, 'Email is already registered. Please use a different email.')
                return render(request, 'register.html', {'form': form})
            else:
                user = User.objects.create_user(username=email, email=email)
                # user = User.objects.create_user(
                #     username=email,
                #     email=email,
                #     password=form.cleaned_data['password']
                # )
                user.save()
                student = form.save(commit=False)
                student.user = user
                student.save()
                send_mail(
                    'Confirm your registration',
                    f'Please click the following link to confirm your registration: http://127.0.0.1:8000/myapp/confirm/{user.id}',
                    'annuthomas.c@gmail.com',
                    [email],
                )
                # messages.success(request, 'Registration successful. Please check your email to confirm registration.')
                return render(request, 'success.html')
    else:
        form = StudentForm()
    return render(request, 'register.html', {'form': form})

def Login(request):
    if request.method == 'POST':
        form = LoginForm(request, request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, 'Login Successful')
                return redirect('studentdash')
            else:
                messages.error(request, 'Invalid username or password')
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})

@login_required
def StudentDashboard(request):
    try:
        student = request.user.student
    except Student.DoesNotExist:
        messages.error(request, 'You are not registered as a student.')
        return redirect('login')
    
    # Course search
    search_query = request.GET.get('course_search', '')
    if search_query:
        searched_courses = Course.objects.filter(name__icontains=search_query)
    else:
        searched_courses = Course.objects.none()

    all_courses=Course.objects.all()
    picked_courses = StudentProfile.objects.filter(student=student)

    # Course Signup

    if request.method == 'POST' and 'signup_course_id' in request.POST:
        course_id = request.POST['signup_course_id']
        try:
            course = Course.objects.get(id=course_id)
            if not StudentProfile.objects.filter(student=student, course=course).exists():
                StudentProfile.objects.create(student=student, course=course)
                messages.success(request, f'Signed up for course: {course.name}')
            else:
                messages.info(request, f'You are already signed up for the course: {course.name}')
        except Course.DoesNotExist:
            messages.error(request, 'Selected course does not exist.')
        return redirect('studentdash')

    return render(request, 'studentdash.html', {
        'student':student,
        'user':request.user,
        'courses': all_courses,
        'searched_courses':searched_courses,
        'picked_courses': picked_courses,
        'search_query': search_query
    })

def password_change(request):
    if request.method == 'POST':
        current_password = request.POST['current_password']
        new_password1 = request.POST['new_password1']
        new_password2 = request.POST['new_password2']
        if new_password1 == new_password2:
            user = request.user
            if user.check_password(current_password):
                user.set_password(new_password1)
                user.save()
                messages.success(request, 'Password changed successfully. Please log in again.')
                logout(request)
                return redirect('login')
            else:
                messages.error(request, 'Current password is incorrect')
        else:
            messages.error(request, 'New passwords do not match')
    return render(request, 'change_password.html')

def logout_view(request):
    logout(request)
    return redirect('login')
    

def TaskEmailSend(request):
    if request.method == 'POST':
        form = RequestPasswordForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            try:
                user = User.objects.get(username=email)
                temp_password = get_random_string(length=8)
                user.set_password(temp_password)
                user.save()
                send_mail(
                    'Temporary Password',
                    f'Your temporary password is {temp_password}',
                    'annuthomas.c@gmail.com',
                    [email],
                    fail_silently=False,
                )
                messages.success(request, 'Temporary password sent to your email.')
                return redirect('login')
            except User.DoesNotExist:
                messages.error(request, 'Email not found.')
    else:
        form = RequestPasswordForm()
    return render(request, 'requestpassword.html', {'form': form})

class CustomPasswordResetView(PasswordResetView):
    form_class = PasswordResetRequestForm
    template_name = 'password_reset_form.html'
    email_template_name = 'password_reset_email.html'
    

def password_reset_done(request):
    return render(request, 'password_reset_done.html')

class CustomPasswordResetConfirmView(PasswordResetConfirmView):
    form_class = SetNewPasswordForm
    template_name = 'password_reset_confirm.html'
    success_url = reverse_lazy('password_reset_complete')

def password_reset_complete(request):
    return render(request, 'password_reset_complete.html')

def edit_profile(request):
    try:
        student=request.user.student
    except Student.DoesNotExist:
        messages.error(request,'You are not registred as a student!')
        return redirect('login')
    if request.method == 'POST':
        form = EditProfileForm(request.POST, request.FILES, instance=request.user.student)
        if form.is_valid():
            form.save()
            messages.success(request,'Profile updated successfully')
            return redirect('studentdash')
    else:
        form = EditProfileForm(instance=request.user.student)
    return render(request, 'edit_profile.html', {'form': form,'student':student})

def remove_course(request):
    if request.method == 'POST':
        course_id = request.POST.get('remove_course_id')
        picked_course = StudentProfile.objects.get(course_id=course_id, student=request.user.student)
        picked_course.delete()
        return redirect('studentdash')
    

def confirm_registration(request, user_id):
    user = get_object_or_404(User, id=user_id)
    user.is_active = True
    user.save()
    messages.success(request, 'Registration confirmed! You can now log in.')
    return render(request,'confirm.html')

