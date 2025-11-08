from rest_framework import serializers
from .models import Conversation, Message

class MessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = ['id', 'conversation', 'sender', 'content', 'created_at']

class ConversationListSerializer(serializers.ModelSerializer):
    last_message = serializers.SerializerMethodField()
    message_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Conversation
        fields = ['id', 'title', 'start_time', 'end_time', 'status', 'summary', 'last_message', 'message_count']
    
    def get_last_message(self, obj):
        last_msg = obj.messages.order_by('-created_at').first()
        return last_msg.content[:100] + '...' if last_msg and len(last_msg.content) > 100 else (last_msg.content if last_msg else None)
    
    def get_message_count(self, obj):
        return obj.messages.count()

class ConversationDetailSerializer(serializers.ModelSerializer):
    messages = MessageSerializer(many=True, read_only=True)
    
    class Meta:
        model = Conversation
        fields = ['id', 'title', 'participants', 'start_time', 'end_time', 'status', 'summary', 'metadata', 'messages']

class QuerySerializer(serializers.Serializer):
    query = serializers.CharField(max_length=500)
    date_from = serializers.DateTimeField(required=False)
    date_to = serializers.DateTimeField(required=False)
    topics = serializers.ListField(child=serializers.CharField(), required=False)