import axios from 'axios';

const api = axios.create({
  baseURL: 'http://127.0.0.1:8000/api/',
  // timeout: 5000,
});

// base URL to build full media URLs served by Django
export const MEDIA_BASE = 'http://127.0.0.1:8000';

export default api;
