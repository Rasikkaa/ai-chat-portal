import os
import json
import faiss
import numpy as np
from typing import List, Dict, Any
from sentence_transformers import SentenceTransformer
from django.conf import settings
import openai
import requests

class AIManager:
    def __init__(self):
        self.provider = getattr(settings, 'AI_PROVIDER', 'openai')
        self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
        self.faiss_index = None
        self.conversation_chunks = []
        self._load_faiss_index()
        
        if self.provider == 'openai':
            openai.api_key = settings.OPENAI_API_KEY
        elif self.provider == 'lmstudio':
            self.lm_studio_url = settings.LM_STUDIO_BASE_URL
    
    def _load_faiss_index(self):
        """Load FAISS index from disk or create new one"""
        try:
            self.faiss_index = faiss.read_index(f"{settings.FAISS_INDEX_PATH}.index")
            with open(f"{settings.FAISS_INDEX_PATH}_metadata.json", 'r') as f:
                self.conversation_chunks = json.load(f)
        except:
            # Create new index
            self.faiss_index = faiss.IndexFlatIP(384)  # MiniLM embedding dimension
            self.conversation_chunks = []
    
    def _save_faiss_index(self):
        """Save FAISS index to disk"""
        faiss.write_index(self.faiss_index, f"{settings.FAISS_INDEX_PATH}.index")
        with open(f"{settings.FAISS_INDEX_PATH}_metadata.json", 'w') as f:
            json.dump(self.conversation_chunks, f)
    
    def _call_llm(self, messages: List[Dict], max_tokens: int = 1000) -> str:
        """Call LLM based on provider"""
        if self.provider == 'openai':
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=messages,
                max_tokens=max_tokens,
                temperature=0.7
            )
            return response.choices[0].message.content
        
        elif self.provider == 'lmstudio':
            response = requests.post(
                f"{self.lm_studio_url}/chat/completions",
                json={
                    "model": "local-model",
                    "messages": messages,
                    "max_tokens": max_tokens,
                    "temperature": 0.7
                }
            )
            return response.json()['choices'][0]['message']['content']
    
    def generate_reply(self, conversation, message) -> str:
        """Generate AI reply for conversation"""
        # Get recent messages for context
        recent_messages = conversation.messages.order_by('-created_at')[:10]
        context = []
        
        for msg in reversed(recent_messages):
            context.append({
                "role": "user" if msg.sender == "user" else "assistant",
                "content": msg.content
            })
        
        # Add system message
        system_msg = {
            "role": "system",
            "content": "You are a helpful AI assistant. Provide clear, concise, and helpful responses."
        }
        
        messages = [system_msg] + context
        return self._call_llm(messages)
    
    def summarize_conversation(self, conversation) -> str:
        """Generate conversation summary"""
        messages_text = "\n".join([
            f"{msg.sender}: {msg.content}" 
            for msg in conversation.messages.all()
        ])
        
        prompt = f"""Analyze the following conversation and provide:
1. A concise summary (2-3 sentences)
2. Key topics (3-6 keywords)
3. Action items (if any)
4. Overall tone/sentiment

Conversation:
{messages_text}

Format your response as JSON with keys: summary, topics, action_items, sentiment"""
        
        messages = [
            {"role": "system", "content": "You are a conversation analyzer. Respond only with valid JSON."},
            {"role": "user", "content": prompt}
        ]
        
        try:
            response = self._call_llm(messages, max_tokens=500)
            summary_data = json.loads(response)
            return summary_data.get('summary', 'Conversation completed.')
        except:
            return "Conversation completed."
    
    def index_conversation(self, conversation):
        """Add conversation to FAISS index for semantic search"""
        messages_text = " ".join([msg.content for msg in conversation.messages.all()])
        
        # Chunk the conversation (simple sentence splitting)
        chunks = self._chunk_text(messages_text, max_length=200)
        
        for i, chunk in enumerate(chunks):
            embedding = self.embedding_model.encode([chunk])
            
            # Add to FAISS index
            self.faiss_index.add(embedding.astype('float32'))
            
            # Store metadata
            self.conversation_chunks.append({
                'conversation_id': conversation.id,
                'chunk_id': len(self.conversation_chunks),
                'text': chunk,
                'title': conversation.title,
                'start_time': conversation.start_time.isoformat()
            })
        
        self._save_faiss_index()
    
    def _chunk_text(self, text: str, max_length: int = 200) -> List[str]:
        """Simple text chunking by sentences"""
        sentences = text.split('. ')
        chunks = []
        current_chunk = ""
        
        for sentence in sentences:
            if len(current_chunk + sentence) < max_length:
                current_chunk += sentence + ". "
            else:
                if current_chunk:
                    chunks.append(current_chunk.strip())
                current_chunk = sentence + ". "
        
        if current_chunk:
            chunks.append(current_chunk.strip())
        
        return chunks
    
    def semantic_search(self, query: str, top_k: int = 5) -> List[Dict]:
        """Search conversations semantically"""
        if self.faiss_index.ntotal == 0:
            return []
        
        query_embedding = self.embedding_model.encode([query]).astype('float32')
        scores, indices = self.faiss_index.search(query_embedding, top_k)
        
        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx < len(self.conversation_chunks):
                chunk = self.conversation_chunks[idx]
                chunk['score'] = float(score)
                results.append(chunk)
        
        return results
    
    def answer_query_about_past(self, query: str, filters: Dict = None) -> Dict:
        """Answer questions about past conversations"""
        # Get relevant chunks
        relevant_chunks = self.semantic_search(query, top_k=5)
        
        if not relevant_chunks:
            return {
                'answer': 'No relevant conversations found.',
                'sources': []
            }
        
        # Build context from chunks
        context = "\n\n".join([
            f"Conversation {chunk['conversation_id']} ({chunk['start_time']}):\n{chunk['text']}"
            for chunk in relevant_chunks
        ])
        
        prompt = f"""Based on the following conversation excerpts, answer the user's question. 
Be specific and cite which conversation(s) you're referencing.

Conversation excerpts:
{context}

Question: {query}

Provide a clear answer and mention which conversations you referenced."""
        
        messages = [
            {"role": "system", "content": "You are a helpful assistant analyzing past conversations."},
            {"role": "user", "content": prompt}
        ]
        
        answer = self._call_llm(messages, max_tokens=800)
        
        return {
            'answer': answer,
            'sources': relevant_chunks[:3]  # Return top 3 sources
        }