import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Dashboard from './pages/Dashboard';
import ConversationDetail from './pages/ConversationDetail';
import Intelligence from './pages/Intelligence';
import './index.css';

function App() {
  return (
    <Router>
      <div className="min-h-screen bg-gray-50">
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/conversation/:id" element={<ConversationDetail />} />
          <Route path="/intelligence" element={<Intelligence />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;