import os
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from django.core.mail import send_mail
from django.conf import settings
from django.views.decorators.http import require_POST

from .forms import userForm
from .models import userinfo
from django.core.mail import send_mail
from django.urls import reverse


# Landing Page
def landing(request):
    return render(request, 'accounts/landing.html')


# Signup

def signup(request):
    if request.method == 'POST':
        form = userForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)

            # Hash the password before saving
            user.password = make_password(
                form.cleaned_data['password']
            )

            user.save()

            # Generate login page URL
            login_url = request.build_absolute_uri(
                reverse('user_login')
            )

            # Send welcome email
            try:
                send_mail(
                    subject='Welcome to CampusFind!',

                    message=f"""
Hello {user.username},

Welcome to CampusFind!

Your account has been successfully created.

You can now log in to CampusFind using your registered username and password.

Login here:
{login_url}

We are happy to have you as part of our campus community!

Regards,
Team CampusFind
                    """,

                    from_email=os.environ["EMAIL_HOST_USER"],

                    recipient_list=[user.email],

                    fail_silently=False
                )

                messages.success(
                    request,
                    "Account created successfully! "
                    "A welcome email has been sent to your Gmail."
                )

            except Exception as e:

                print("Email sending error:", e)

                messages.warning(
                    request,
                    "Your account was created, but the welcome "
                    "email could not be sent."
                )

            return redirect('user_login')

    else:
        form = userForm()

    return render(
        request,
        'accounts/signup.html',
        {'form': form}
    )


# Login
def user_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = userinfo.objects.filter(
            username=username
        ).first()

        if user and check_password(password, user.password):

            request.session['user_id'] = user.id

            messages.success(
                request,
                "Login successful!"
            )

            return redirect('dashboard')

        else:

            messages.error(
                request,
                "Invalid username or password."
            )

    return render(request, 'accounts/login.html')


# Dashboard
def dashboard(request):

    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('user_login')

    user = userinfo.objects.filter(
        id=user_id
    ).first()

    if not user:
        request.session.flush()
        return redirect('user_login')

    return render(
        request,
        'accounts/dashboard.html',
        {'user': user}
    )


# Logout
@require_POST
def user_logout(request):

    request.session.flush()

    return redirect('landing')
