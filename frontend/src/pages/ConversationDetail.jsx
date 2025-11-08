import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { conversationAPI } from '../api/api';
import ChatWindow from '../components/ChatWindow';

const ConversationDetail = () => {
  const { id } = useParams();
  const navigate = useNavigate();
  const [conversation, setConversation] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadConversation();
  }, [id]);

  const loadConversation = async () => {
    try {
      const response = await conversationAPI.getById(id);
      setConversation(response.data);
    } catch (error) {
      console.error('Error loading conversation:', error);
      navigate('/');
    } finally {
      setLoading(false);
    }
  };

  const handleEndConversation = async () => {
    try {
      await conversationAPI.endConversation(id);
      setConversation(prev => ({ ...prev, status: 'ended' }));
      alert('Conversation ended and summary generated!');
    } catch (error) {
      console.error('Error ending conversation:', error);
    }
  };

  if (loading) {
    return (
      <div className="flex justify-center items-center h-screen">
        <div className="animate-spin rounded-full h-32 w-32 border-b-2 border-blue-500"></div>
      </div>
    );
  }

  if (!conversation) {
    return (
      <div className="flex justify-center items-center h-screen">
        <p className="text-gray-500">Conversation not found</p>
      </div>
    );
  }

  return (
    <div className="h-screen flex flex-col">
      <header className="bg-white shadow-sm border-b px-6 py-4">
        <div className="flex justify-between items-center">
          <div>
            <button
              onClick={() => navigate('/')}
              className="text-blue-500 hover:text-blue-600 mb-2"
            >
              ← Back to Dashboard
            </button>
            <h1 className="text-2xl font-bold text-gray-800">
              {conversation.title}
            </h1>
            <p className="text-sm text-gray-500">
              Started: {new Date(conversation.start_time).toLocaleString()}
              {conversation.end_time && (
                <span> • Ended: {new Date(conversation.end_time).toLocaleString()}</span>
              )}
            </p>
          </div>
          <div className="flex items-center space-x-4">
            <span
              className={`px-3 py-1 text-sm rounded-full ${
                conversation.status === 'active'
                  ? 'bg-green-100 text-green-800'
                  : 'bg-gray-100 text-gray-800'
              }`}
            >
              {conversation.status}
            </span>
          </div>
        </div>
        
        {conversation.summary && (
          <div className="mt-4 p-3 bg-blue-50 rounded-lg">
            <h3 className="text-sm font-semibold text-blue-800 mb-1">Summary:</h3>
            <p className="text-sm text-blue-700">{conversation.summary}</p>
          </div>
        )}
      </header>

      <main className="flex-1 p-6">
        <ChatWindow
          conversationId={id}
          onEnd={handleEndConversation}
        />
      </main>
    </div>
  );
};

export default ConversationDetail;