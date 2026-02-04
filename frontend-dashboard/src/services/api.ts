import axios from 'axios';

const API_BASE_URL = 'http://your-backend-service-url/api';

export const fetchLogs = async () => {
    try {
        const response = await axios.get(`${API_BASE_URL}/logs`);
        return response.data;
    } catch (error) {
        console.error('Error fetching logs:', error);
        throw error;
    }
};