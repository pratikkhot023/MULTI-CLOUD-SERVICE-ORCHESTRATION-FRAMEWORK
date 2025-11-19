import axios from 'axios';

const api = axios.create({
  baseURL: '/api',
  timeout: 5000
});

export const deployService = (payload) => api.post('/deploy', payload);
export const scaleService = (payload) => api.post('/scale', payload);
export const deleteService = (payload) => api.post('/delete', payload);
export const fetchStatus = () => api.get('/status');
export const fetchMetrics = () => api.get('/metrics');
export const applyPolicy = (payload) => api.post('/policy', payload);

export default api;
