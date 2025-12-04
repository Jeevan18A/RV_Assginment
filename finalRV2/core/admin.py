from django.contrib import admin
from .models import UserProfile, ChatHistory


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'full_name', 'college', 'branch', 'year_of_study')
    search_fields = ('user__username', 'full_name', 'college', 'branch')


@admin.register(ChatHistory)
class ChatHistoryAdmin(admin.ModelAdmin):
    list_display = ('user', 'topic', 'created_at')
    search_fields = ('user__username', 'question', 'answer', 'topic')
    list_filter = ('topic', 'created_at')
