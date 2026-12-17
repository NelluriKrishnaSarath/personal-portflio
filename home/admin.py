from django.contrib import admin
from .models import Message


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "received")
    search_fields = ("name", "email", "message")
    ordering = ("-received",)
