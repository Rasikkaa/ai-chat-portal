from django.contrib import admin
from .models import Conversation, Message

@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'status', 'start_time', 'end_time']
    list_filter = ['status', 'start_time']
    search_fields = ['title', 'summary']
    readonly_fields = ['start_time', 'end_time']

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ['id', 'conversation', 'sender', 'created_at']
    list_filter = ['sender', 'created_at']
    search_fields = ['content']
    readonly_fields = ['created_at']