import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api';
const WS_BASE_URL = 'ws://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const conversationAPI = {
  getAll: () => api.get('/conversations/'),
  getById: (id) => api.get(`/conversations/${id}/`),
  create: (data) => api.post('/conversations/', data),
  addMessage: (id, message) => api.post(`/conversations/${id}/messages/`, message),
  endConversation: (id) => api.post(`/conversations/${id}/end/`),
};

export const queryAPI = {
  search: (data) => api.post('/query/search/', data),
};

export const createWebSocket = (conversationId) => {
  return new WebSocket(`${WS_BASE_URL}/ws/conversations/${conversationId}/`);
};

export default api;