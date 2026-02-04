import React, { useEffect, useState } from 'react';
import Dashboard from './components/Dashboard';
import RiskChart from './components/RiskChart';
import { fetchRiskData } from './api/backend';

function App() {
    const [riskData, setRiskData] = useState(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const getRiskData = async () => {
            try {
                const data = await fetchRiskData();
                setRiskData(data);
            } catch (error) {
                console.error("Error fetching risk data:", error);
            } finally {
                setLoading(false);
            }
        };

        getRiskData();
    }, []);

    if (loading) {
        return <div>Loading...</div>;
    }

    return (
        <div>
            <h1>Ransomware Pre-Detection System</h1>
            <Dashboard riskData={riskData} />
            <RiskChart riskData={riskData} />
        </div>
    );
}

export default App;