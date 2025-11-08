from django.core.management.base import BaseCommand
from conversations.models import Conversation
from ai_module.manager import AIManager

class Command(BaseCommand):
    help = 'Index all conversations for semantic search'

    def handle(self, *args, **options):
        ai_manager = AIManager()
        conversations = Conversation.objects.filter(status='ended')
        
        self.stdout.write(f'Indexing {conversations.count()} conversations...')
        
        for conversation in conversations:
            try:
                ai_manager.index_conversation(conversation)
                self.stdout.write(f'Indexed conversation {conversation.id}')
            except Exception as e:
                self.stdout.write(f'Error indexing conversation {conversation.id}: {e}')
        
        self.stdout.write(self.style.SUCCESS('Successfully indexed all conversations'))