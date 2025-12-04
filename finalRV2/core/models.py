from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    """
    Extra info for user (helps satisfy the '5 columns' requirement).
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    full_name = models.CharField(max_length=100, blank=True)
    college = models.CharField(max_length=150, blank=True)
    branch = models.CharField(max_length=100, blank=True)
    year_of_study = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return self.full_name or self.user.username


class ChatHistory(models.Model):
    """
    Stores Q&A for Electrical Machines questions.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='chats')
    question = models.TextField()
    answer = models.TextField()
    topic = models.CharField(max_length=100, blank=True)  # e.g., "DC Machines"
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} - {self.created_at:%Y-%m-%d %H:%M}"
