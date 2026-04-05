from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from .forms import RegisterForm, LoginForm, ProfileForm, CalorieForm
from .models import UserProfile, DailyCalorie


# 🔹 Register
def register_view(request):
    form = RegisterForm(request.POST or None)

    if form.is_valid():
        user = form.save(commit=False)
        user.set_password(form.cleaned_data['password'])
        user.save()
        return redirect('login')

    return render(request, 'register.html', {'form': form})


# 🔹 Login
def login_view(request):
    form = LoginForm(request.POST or None)

    if form.is_valid():
        user = authenticate(
            username=form.cleaned_data['username'],
            password=form.cleaned_data['password']
        )
        if user:
            login(request, user)
            return redirect('dashboard')

    return render(request, 'login.html', {'form': form})


# 🔹 Logout
def logout_view(request):
    logout(request)
    return redirect('login')


def profile_view(request):
    profile = UserProfile.objects.filter(user=request.user).first()

    form = ProfileForm(request.POST or None, instance=profile)

    if form.is_valid():
        profile = form.save(commit=False)
        profile.user = request.user
        profile.save()
        return redirect('dashboard')

    return render(request, 'profile.html', {'form': form})


# 🔹 Add Calorie
def add_calorie(request):
    form = CalorieForm(request.POST or None)

    if form.is_valid():
        cal = form.save(commit=False)
        cal.user = request.user
        cal.save()
        return redirect('dashboard')

    return render(request, 'add_calorie.html', {'form': form})


# 🔹 BMR + Goal Calculation
def calculate_bmr(profile):
    if not profile:
        return 0

    # 🔸 Base BMR
    if profile.gender == 'male':
        bmr = 66.47 + (13.75 * profile.weight) + (5.003 * profile.height) - (6.755 * profile.age)
    else:
        bmr = 655.1 + (9.563 * profile.weight) + (1.850 * profile.height) - (4.676 * profile.age)

    # 🔸 Apply Goal
    if profile.goal == 'lose':
        bmr -= 500
    elif profile.goal == 'gain':
        bmr += 500
    # maintain = no change

    return bmr


# 🔹 Dashboard
def dashboard(request):
    profile = UserProfile.objects.filter(user=request.user).first()
    calories = DailyCalorie.objects.filter(user=request.user)

    # 🔸 Total consumed calories
    total_calories = sum(c.calories for c in calories)

    # 🔸 Required calories (BMR + goal)
    bmr = calculate_bmr(profile)

    # 🔸 Remaining calories
    remaining = bmr - total_calories

    return render(request, 'dashboard.html', {
        'bmr': round(bmr, 2),
        'total_calories': total_calories,
        'remaining': round(remaining, 2),
        'goal': profile.goal if profile else "Not Set",
        'calories': calories
    })
    
    
# 🔹 Delete Calorie
def delete_calorie(request, pk):
    calorie = DailyCalorie.objects.filter(id=pk, user=request.user).first()
    if calorie:
        calorie.delete()
    return redirect('dashboard')