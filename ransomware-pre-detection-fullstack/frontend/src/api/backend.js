import axios from 'axios';

const API_BASE_URL = 'http://localhost:5000'; // Adjust the base URL as needed

export const fetchRiskData = async () => {
    try {
        const response = await axios.get(`${API_BASE_URL}/api/risk`);
        return response.data;
    } catch (error) {
        console.error('Error fetching risk data:', error);
        throw error;
    }
};

export const fetchMonitoringStatus = async () => {
    try {
        const response = await axios.get(`${API_BASE_URL}/api/status`);
        return response.data;
    } catch (error) {
        console.error('Error fetching monitoring status:', error);
        throw error;
    }
};