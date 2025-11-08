import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import { queryAPI } from '../api/api';

const Intelligence = () => {
  const [query, setQuery] = useState('');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [filters, setFilters] = useState({
    date_from: '',
    date_to: '',
    topics: []
  });

  const handleSearch = async () => {
    if (!query.trim()) return;

    setLoading(true);
    try {
      const searchData = {
        query,
        filters
      };
      
      const response = await queryAPI.search(searchData);
      setResult(response.data);
    } catch (error) {
      console.error('Error searching conversations:', error);
      setResult({
        answer: 'Sorry, there was an error processing your query.',
        sources: []
      });
    } finally {
      setLoading(false);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSearch();
    }
  };

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="flex justify-between items-center mb-8">
        <h1 className="text-3xl font-bold text-gray-800">Conversation Intelligence</h1>
        <Link
          to="/"
          className="px-4 py-2 bg-blue-500 text-white rounded-lg hover:bg-blue-600"
        >
          Back to Dashboard
        </Link>
      </div>

      <div className="max-w-4xl mx-auto">
        <div className="bg-white rounded-lg shadow p-6 mb-6">
          <h2 className="text-xl font-semibold mb-4">Ask about your conversations</h2>
          
          <div className="space-y-4">
            <div>
              <textarea
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                onKeyPress={handleKeyPress}
                placeholder="What would you like to know about your past conversations? e.g., 'What did I discuss about travel last week?'"
                className="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                rows="3"
              />
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  From Date
                </label>
                <input
                  type="date"
                  value={filters.date_from}
                  onChange={(e) => setFilters(prev => ({ ...prev, date_from: e.target.value }))}
                  className="w-full p-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  To Date
                </label>
                <input
                  type="date"
                  value={filters.date_to}
                  onChange={(e) => setFilters(prev => ({ ...prev, date_to: e.target.value }))}
                  className="w-full p-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                />
              </div>
            </div>

            <button
              onClick={handleSearch}
              disabled={!query.trim() || loading}
              className="w-full py-3 bg-blue-500 text-white rounded-lg hover:bg-blue-600 disabled:opacity-50 disabled:cursor-not-allowed"
            >
              {loading ? 'Searching...' : 'Search Conversations'}
            </button>
          </div>
        </div>

        {result && (
          <div className="bg-white rounded-lg shadow p-6">
            <h3 className="text-lg font-semibold mb-4">AI Response</h3>
            
            <div className="prose max-w-none mb-6">
              <p className="text-gray-800 leading-relaxed">{result.answer}</p>
            </div>

            {result.sources && result.sources.length > 0 && (
              <div>
                <h4 className="text-md font-semibold mb-3">Relevant Conversation Excerpts</h4>
                <div className="space-y-3">
                  {result.sources.map((source, index) => (
                    <div key={index} className="border-l-4 border-blue-500 pl-4 py-2 bg-blue-50">
                      <div className="flex justify-between items-start mb-2">
                        <span className="text-sm font-medium text-blue-800">
                          Conversation {source.conversation_id}
                        </span>
                        <span className="text-xs text-gray-500">
                          {new Date(source.start_time).toLocaleDateString()}
                        </span>
                      </div>
                      <p className="text-sm text-gray-700">{source.text}</p>
                      {source.score && (
                        <span className="text-xs text-gray-500">
                          Relevance: {(source.score * 100).toFixed(1)}%
                        </span>
                      )}
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>
        )}

        <div className="mt-8 bg-gray-50 rounded-lg p-6">
          <h3 className="text-lg font-semibold mb-3">Example Queries</h3>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-2">
            {[
              "What topics did I discuss most frequently?",
              "Show me conversations about work projects",
              "What decisions did I make last week?",
              "Find discussions about travel plans",
              "What action items came up in recent chats?",
              "Show me conversations with positive sentiment"
            ].map((example, index) => (
              <button
                key={index}
                onClick={() => setQuery(example)}
                className="text-left p-2 text-sm text-blue-600 hover:bg-blue-100 rounded"
              >
                "{example}"
              </button>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};

export default Intelligence;