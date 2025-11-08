import React, { useState, useEffect } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { conversationAPI } from '../api/api';

const Dashboard = () => {
  const [conversations, setConversations] = useState([]);
  const [loading, setLoading] = useState(true);
  const [searchTerm, setSearchTerm] = useState('');
  const navigate = useNavigate();

  useEffect(() => {
    loadConversations();
  }, []);

  const loadConversations = async () => {
    try {
      const response = await conversationAPI.getAll();
      setConversations(response.data.results || response.data);
    } catch (error) {
      console.error('Error loading conversations:', error);
    } finally {
      setLoading(false);
    }
  };

  const createNewConversation = async () => {
    try {
      const response = await conversationAPI.create({
        title: `New Conversation ${new Date().toLocaleString()}`
      });
      navigate(`/conversation/${response.data.id}`);
    } catch (error) {
      console.error('Error creating conversation:', error);
    }
  };

  const filteredConversations = conversations.filter(conv =>
    conv.title.toLowerCase().includes(searchTerm.toLowerCase()) ||
    (conv.summary && conv.summary.toLowerCase().includes(searchTerm.toLowerCase()))
  );

  if (loading) {
    return (
      <div className="flex justify-center items-center h-screen">
        <div className="animate-spin rounded-full h-32 w-32 border-b-2 border-blue-500"></div>
      </div>
    );
  }

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="flex justify-between items-center mb-8">
        <h1 className="text-3xl font-bold text-gray-800">AI Chat Portal</h1>
        <div className="flex space-x-4">
          <Link
            to="/intelligence"
            className="px-4 py-2 bg-green-500 text-white rounded-lg hover:bg-green-600"
          >
            Query Intelligence
          </Link>
          <button
            onClick={createNewConversation}
            className="px-4 py-2 bg-blue-500 text-white rounded-lg hover:bg-blue-600"
          >
            New Conversation
          </button>
        </div>
      </div>

      <div className="mb-6">
        <input
          type="text"
          placeholder="Search conversations..."
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
          className="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
        />
      </div>

      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
        {filteredConversations.map((conversation) => (
          <Link
            key={conversation.id}
            to={`/conversation/${conversation.id}`}
            className="block p-6 bg-white rounded-lg shadow hover:shadow-md transition-shadow"
          >
            <div className="flex justify-between items-start mb-2">
              <h3 className="text-lg font-semibold text-gray-800 truncate">
                {conversation.title}
              </h3>
              <span
                className={`px-2 py-1 text-xs rounded-full ${
                  conversation.status === 'active'
                    ? 'bg-green-100 text-green-800'
                    : 'bg-gray-100 text-gray-800'
                }`}
              >
                {conversation.status}
              </span>
            </div>
            
            <p className="text-sm text-gray-600 mb-3 line-clamp-2">
              {conversation.last_message || 'No messages yet'}
            </p>
            
            <div className="flex justify-between items-center text-xs text-gray-500">
              <span>{new Date(conversation.start_time).toLocaleDateString()}</span>
              <span>{conversation.message_count || 0} messages</span>
            </div>
            
            {conversation.summary && (
              <p className="text-xs text-blue-600 mt-2 line-clamp-1">
                Summary: {conversation.summary}
              </p>
            )}
          </Link>
        ))}
      </div>

      {filteredConversations.length === 0 && (
        <div className="text-center py-12">
          <p className="text-gray-500 text-lg">
            {searchTerm ? 'No conversations found matching your search.' : 'No conversations yet. Start your first chat!'}
          </p>
        </div>
      )}
    </div>
  );
};

export default Dashboard;