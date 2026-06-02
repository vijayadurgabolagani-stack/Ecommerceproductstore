from django.shortcuts import render, redirect
from .forms import SignupForm, ProfileForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Profile


@login_required
def profile_view(request):
    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    return render(
        request,
        'accounts/profile.html',
        {'profile': profile}
    )


def login_view(request):

    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('/')
        else:
            return render(
                request,
                'login.html',
                {'error': 'Invalid Username or Password'}
            )

    return render(request, 'login.html')


def signup_view(request):
    return render(request, 'signup.html')


def signup_form_view(request):

    if request.method == 'POST':
        form = SignupForm(request.POST)

        if form.is_valid():
            user = form.save()

            Profile.objects.create(
                user=user,
                phone=form.cleaned_data['phone'],
                address=form.cleaned_data.get('address', '')
            )
            
            login(request, user)  
            return redirect('login')

    else:
        form = SignupForm()

    return render(request, 'accounts/signup_form.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('/')


@login_required
def edit_profile_view(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':
        form = ProfileForm(
            request.POST,
            instance=profile
        )

        if form.is_valid():
            form.save()
            return redirect('profile')

    else:
        form = ProfileForm(instance=profile)

    return render(
        request,
        'accounts/edit_profile.html',
        {'form': form}
    )
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.contrib.auth.models import User
from .serializers import RegisterSerializer

@api_view(['POST'])
def register_api(request):
    serializer = RegisterSerializer(data=request.data)

    if serializer.is_valid():
        username = serializer.validated_data['username']
        password = serializer.validated_data['password']

        if User.objects.filter(username=username).exists():
            return Response({"error": "User already exists"})

        User.objects.create_user(username=username, password=password)
        return Response({"message": "User created successfully"})

    return Response(serializer.errors)
from django.contrib.auth import authenticate
from rest_framework.decorators import api_view
from rest_framework.response import Response
@api_view(['POST'])
def login_api(request):
    username = request.data.get('username')
    password = request.data.get('password')

    user = authenticate(username=username, password=password)

    if user is not None:
        return Response({
            "message": "Login successful",
            "username": user.username
        })

    return Response({
        "error": "Invalid credentials"
    })