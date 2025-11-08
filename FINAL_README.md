# AI Chat Portal with Conversation Intelligence

A complete full-stack web application for AI-powered conversations with intelligent chat management and conversation analysis.

## 🎯 Project Overview

This application enables users to:
- Have real-time conversations with AI assistants
- Store and organize all chat histories
- Query past conversations using intelligent search
- Generate automatic summaries and insights
- Analyze conversation patterns and topics

## 🏗️ Architecture

```
Frontend (React + Tailwind CSS)
    ↓ HTTP/REST API
Backend (Django REST Framework)
    ↓ Database Operations
SQLite/PostgreSQL Database
    ↓ AI Processing
AI Module (OpenAI/LM Studio + FAISS)
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+
- Git

### Installation

1. **Clone Repository**
```bash
git clone <your-repo-url>
cd ai-chat-portal
```

2. **Backend Setup**
```bash
cd backend
python -m pip install -r requirements.txt
python manage.py migrate
python create_demo_data.py
```

3. **Frontend Setup**
```bash
cd frontend
npm install
```

4. **Start Application**
```bash
# Use the quick start script
start.bat

# Or manually:
# Terminal 1: cd backend && python manage.py runserver
# Terminal 2: cd frontend && npm start
```

5. **Access Application**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000/api/

## 📱 Features

### Core Functionality
- **Real-time Chat**: Interactive conversations with AI
- **Conversation Management**: Create, view, search, and organize chats
- **Auto-Summarization**: Generate summaries when conversations end
- **Intelligent Search**: Find conversations by content and context
- **Responsive UI**: Modern, mobile-friendly interface

### Advanced Features
- **Semantic Search**: FAISS-powered conversation intelligence
- **Context Awareness**: AI maintains conversation history
- **Sentiment Analysis**: Analyze conversation tone and mood
- **Topic Extraction**: Identify key themes and subjects
- **Export Options**: Download conversations in multiple formats

## 🔧 API Documentation

### Conversations
- `GET /api/conversations/` - List all conversations
- `GET /api/conversations/{id}/` - Get conversation details
- `POST /api/conversations/` - Create new conversation
- `POST /api/conversations/{id}/messages/` - Send message
- `POST /api/conversations/{id}/end/` - End conversation

### Intelligence
- `POST /api/query/search/` - Query past conversations

### Example API Usage
```bash
# Create conversation
curl -X POST http://localhost:8000/api/conversations/ \
  -H "Content-Type: application/json" \
  -d '{"title": "My Chat"}'

# Send message
curl -X POST http://localhost:8000/api/conversations/1/messages/ \
  -H "Content-Type: application/json" \
  -d '{"content": "Hello AI!", "sender": "user"}'
```

## 🗄️ Database Schema

### Conversations Table
```sql
- id (Primary Key)
- title (VARCHAR)
- participants (JSON)
- start_time (DATETIME)
- end_time (DATETIME)
- status (VARCHAR: active/ended)
- summary (TEXT)
- metadata (JSON)
```

### Messages Table
```sql
- id (Primary Key)
- conversation_id (Foreign Key)
- sender (VARCHAR: user/ai)
- content (TEXT)
- created_at (DATETIME)
```

## 🤖 AI Integration

### Current Implementation
- Demo AI responses with contextual awareness
- Conversation summarization
- Framework for semantic search

### Production Ready
```python
# Add your API key
OPENAI_API_KEY = "your-key-here"

# Install AI dependencies
pip install openai sentence-transformers faiss-cpu

# Enable real AI in views.py
from ai_module.manager import AIManager
```

### LM Studio Integration
1. Download LM Studio from https://lmstudio.ai/
2. Load a model (Llama 2, Mistral, etc.)
3. Start local server on port 1234
4. Set `AI_PROVIDER=lmstudio` in settings

## 📊 Sample Data

The application includes 4 demo conversations:
1. **Travel Planning** - Japan trip discussion
2. **Work Project** - Website redesign planning
3. **Learning** - Python programming guidance
4. **Lifestyle** - Healthy cooking tips

Run `python create_demo_data.py` to populate sample data.

## 🎨 UI Screenshots

### Dashboard
- Clean conversation list with search
- Status indicators and message counts
- Responsive grid layout

### Chat Interface
- Real-time messaging
- Message bubbles with timestamps
- End conversation functionality

### Intelligence Page
- Query interface for past conversations
- AI-powered search results
- Relevant conversation excerpts

## 🔧 Development

### Project Structure
```
backend/
├── chat_portal/          # Django project
├── conversations/        # Main app
├── ai_module/           # AI integration
└── requirements.txt     # Dependencies

frontend/
├── src/
│   ├── components/      # React components
│   ├── pages/          # Main pages
│   └── api/            # API integration
└── package.json        # Dependencies
```

### Key Components
- **ConversationViewSet**: REST API for conversations
- **AIManager**: AI integration and processing
- **ChatWindow**: Real-time messaging component
- **Dashboard**: Conversation management interface

## 🚀 Production Deployment

### Database
```python
# Switch to PostgreSQL
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'chat_portal',
        'USER': 'your_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### Environment Variables
```bash
SECRET_KEY=your-secret-key
OPENAI_API_KEY=your-openai-key
DATABASE_URL=your-database-url
```

### Docker Deployment
```dockerfile
# Dockerfile included for containerization
# docker-compose.yml for full stack deployment
```

## 🧪 Testing

### Backend Tests
```bash
cd backend
python test_api.py
python manage.py test
```

### Frontend Tests
```bash
cd frontend
npm test
```

### Full System Test
```bash
python test_full_system.py
```

## 📈 Performance

- **Database**: Indexed queries for fast retrieval
- **API**: Paginated responses for large datasets
- **Frontend**: Lazy loading and component optimization
- **AI**: Efficient embedding storage and retrieval

## 🔒 Security

- CORS configuration for cross-origin requests
- Input validation and sanitization
- SQL injection prevention with Django ORM
- XSS protection with React

## 📝 License

This project is created for educational purposes as part of a technical assignment.

## 🤝 Contributing

1. Fork the repository
2. Create feature branch
3. Commit changes
4. Push to branch
5. Create Pull Request

## 📞 Support

For questions or issues:
- Create GitHub issue
- Check documentation
- Review API endpoints

---

**Built with ❤️ using Django REST Framework, React, and modern AI technologies**