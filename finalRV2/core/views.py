from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth import logout as auth_logout

from .forms import UserRegisterForm, UserProfileForm, ChatForm
from .models import ChatHistory, UserProfile
from .utils import GeminiChatBot


def index(request):
    return render(request, 'core/index.html')


def register(request):
    if request.user.is_authenticated:
        return redirect('chat')

    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            full_name = form.cleaned_data.get('full_name', '')
            UserProfile.objects.create(user=user, full_name=full_name)
            messages.success(request, "Account created successfully. You can now login.")
            return redirect('login')
    else:
        form = UserRegisterForm()

    return render(request, 'core/register.html', {'form': form})


@login_required
def profile(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully.")
            return redirect('profile')
    else:
        form = UserProfileForm(instance=profile)

    return render(request, 'core/profile.html', {'form': form})


@login_required
def chat(request):
    bot = GeminiChatBot()

    if request.method == 'POST':
        form = ChatForm(request.POST)
        if form.is_valid():
            question = form.cleaned_data['question']
            answer = bot.ask(question)
            ChatHistory.objects.create(
                user=request.user,
                question=question,
                answer=answer,
            )
            # after saving, redirect to clear POST
            return redirect('chat')
    else:
        form = ChatForm()

    history = ChatHistory.objects.filter(user=request.user).order_by('-created_at')[:20]

    return render(
        request,
        'core/chat.html',
        {
            'form': form,
            'history': history,
        }
    )


def logout_view(request):
    """
    Custom logout view that always logs the user out and redirects to home.
    """
    auth_logout(request)  # clears session & logs user out
    messages.success(request, "You have been logged out successfully.")
    return redirect('index')
