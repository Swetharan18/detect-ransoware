import React, { useEffect, useState } from 'react';
import { fetchRiskData } from '../api/backend';

const Dashboard = () => {
    const [risk, setRisk] = useState(0);
    const [status, setStatus] = useState('Monitoring...');
    
    useEffect(() => {
        const interval = setInterval(() => {
            fetchRiskData()
                .then(data => {
                    setRisk(data.risk);
                    setStatus(data.status);
                })
                .catch(error => {
                    console.error('Error fetching risk data:', error);
                    setStatus('Error fetching data');
                });
        }, 5000); // Fetch risk data every 5 seconds

        return () => clearInterval(interval); // Cleanup on component unmount
    }, []);

    return (
        <div>
            <h1>Ransomware Detection Dashboard</h1>
            <h2>Current Risk Level: {risk}</h2>
            <p>Status: {status}</p>
        </div>
    );
};

export default Dashboard;