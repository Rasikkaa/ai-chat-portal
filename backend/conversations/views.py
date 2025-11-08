from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from .models import Conversation, Message
from .serializers import ConversationDetailSerializer, ConversationListSerializer, MessageSerializer

class ConversationViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing conversations and messages
    Provides CRUD operations and custom actions for chat functionality
    """
    queryset = Conversation.objects.all().order_by('-start_time')
    
    def get_serializer_class(self):
        if self.action == 'list':
            return ConversationListSerializer
        return ConversationDetailSerializer
    
    def create(self, request):
        """Create new conversation"""
        conversation = Conversation.objects.create(
            title=request.data.get('title', f'Conversation {timezone.now().strftime("%Y-%m-%d %H:%M")}'),
            participants=['user']
        )
        serializer = ConversationDetailSerializer(conversation)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    @action(detail=True, methods=['post'])
    def messages(self, request, pk=None):
        """Add message to conversation and get AI response"""
        conversation = self.get_object()
        content = request.data.get('content')
        sender = request.data.get('sender', 'user')
        
        # Create user message
        user_message = Message.objects.create(
            conversation=conversation,
            content=content,
            sender=sender
        )
        
        ai_response = None
        if sender == 'user' and conversation.status == 'active':
            # AI Integration: Replace with real AI when ready
            try:
                from ai_module.manager import AIManager
                ai_manager = AIManager()
                ai_content = ai_manager.generate_reply(conversation, user_message)
            except ImportError:
                # Demo AI response
                ai_content = self._generate_demo_response(content)
            
            # Create AI message
            ai_message = Message.objects.create(
                conversation=conversation,
                content=ai_content,
                sender='ai'
            )
            ai_response = MessageSerializer(ai_message).data
        
        return Response({
            'user_message': MessageSerializer(user_message).data,
            'ai_response': ai_response
        }, status=status.HTTP_201_CREATED)
    
    @action(detail=True, methods=['post'])
    def end(self, request, pk=None):
        """End conversation and generate summary"""
        conversation = self.get_object()
        conversation.status = 'ended'
        conversation.end_time = timezone.now()
        
        # AI Integration: Replace with real AI when ready
        try:
            from ai_module.manager import AIManager
            ai_manager = AIManager()
            summary = ai_manager.summarize_conversation(conversation)
            # Index for semantic search
            ai_manager.index_conversation(conversation)
        except ImportError:
            # Demo summary
            summary = f"Conversation ended with {conversation.messages.count()} messages covering various topics."
        
        conversation.summary = summary
        conversation.save()
        
        return Response({
            'summary': summary,
            'status': 'ended'
        })
    
    def _generate_demo_response(self, user_content):
        """Generate contextual demo AI responses"""
        content_lower = user_content.lower()
        
        if any(word in content_lower for word in ['hello', 'hi', 'hey']):
            return "Hello! I'm your AI assistant. How can I help you today?"
        elif any(word in content_lower for word in ['travel', 'trip', 'vacation']):
            return "I'd be happy to help with travel planning! What destination are you considering?"
        elif any(word in content_lower for word in ['code', 'programming', 'python', 'javascript']):
            return "Great! I can help with programming questions. What specific topic would you like to explore?"
        elif any(word in content_lower for word in ['recipe', 'cooking', 'food']):
            return "I love helping with cooking! What type of cuisine or dish interests you?"
        elif any(word in content_lower for word in ['work', 'project', 'business']):
            return "I can assist with work-related topics and project planning. What's your current challenge?"
        else:
            return f"I understand you're asking about '{user_content}'. Let me help you with that topic. Could you provide more specific details?"

class QueryViewSet(viewsets.GenericViewSet):
    """
    ViewSet for intelligent conversation queries
    Handles semantic search and conversation intelligence
    """
    
    @action(detail=False, methods=['post'])
    def search(self, request):
        """Query past conversations using AI"""
        query = request.data.get('query', '')
        filters = request.data.get('filters', {})
        
        try:
            from ai_module.manager import AIManager
            ai_manager = AIManager()
            result = ai_manager.answer_query_about_past(query, filters)
            return Response(result)
        except ImportError:
            # Demo response for conversation intelligence
            return Response({
                'answer': f"Based on your query '{query}', I found relevant discussions in your past conversations. This feature will be enhanced with semantic search when AI integration is complete.",
                'sources': [
                    {
                        'conversation_id': 1,
                        'title': 'Sample Conversation',
                        'excerpt': 'This is a demo excerpt that would match your query.',
                        'relevance_score': 0.85
                    }
                ]
            })