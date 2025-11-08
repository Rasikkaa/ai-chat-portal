# AI Chat Portal - Demo Instructions

## Current Status
✅ **Backend**: Django REST API with SQLite database  
✅ **Frontend**: React app with Tailwind CSS  
✅ **Basic Chat**: Working conversation system  
⚠️ **AI Integration**: Demo responses (can be upgraded to real AI)  

## Quick Demo

### 1. Start the Application
```bash
# Option 1: Use the batch file (Windows)
start.bat

# Option 2: Manual start
# Terminal 1 - Backend
cd backend
python manage.py runserver

# Terminal 2 - Frontend  
cd frontend
npm start
```

### 2. Access the Application
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000/api/

### 3. Test the Features

#### Dashboard
- View all conversations
- Search conversations
- Create new conversation

#### Chat Interface
- Send messages to AI
- Receive demo responses
- End conversations to generate summaries

#### API Endpoints
- `GET /api/conversations/` - List conversations
- `POST /api/conversations/` - Create conversation
- `POST /api/conversations/{id}/messages/` - Send message
- `POST /api/conversations/{id}/end/` - End conversation

## Next Steps for Full Implementation

### 1. Add Real AI Integration
```bash
pip install openai sentence-transformers faiss-cpu
```

### 2. Enable Advanced Features
- Uncomment AI module imports in views.py
- Add OpenAI API key to settings
- Enable semantic search with FAISS

### 3. Add WebSocket Support
```bash
pip install channels channels-redis daphne
```

### 4. Production Database
- Switch from SQLite to PostgreSQL
- Update database settings

## File Structure
```
asgmnt3/
├── backend/           # Django REST API
├── frontend/          # React application  
├── sample_data/       # Test data
├── start.bat         # Quick start script
└── README.md         # Full documentation
```

## Demo Data
The system includes test conversations. Run `python test_api.py` to create sample data.

## Troubleshooting
- If Django fails: Check Python version (3.8+)
- If React fails: Check Node.js version (16+)
- If ports are busy: Change ports in settings