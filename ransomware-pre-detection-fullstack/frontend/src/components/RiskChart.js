import React, { useEffect, useState } from 'react';
import { Line } from 'react-chartjs-2';
import { fetchRiskData } from '../api/backend';

const RiskChart = () => {
    const [riskData, setRiskData] = useState([]);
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

    const chartData = {
        labels: riskData.map((_, index) => index + 1),
        datasets: [
            {
                label: 'Risk Score',
                data: riskData,
                borderColor: 'rgba(75, 192, 192, 1)',
                backgroundColor: 'rgba(75, 192, 192, 0.2)',
                fill: true,
            },
        ],
    };

    return (
        <div>
            <h2>Risk Over Time</h2>
            {loading ? (
                <p>Loading...</p>
            ) : (
                <Line data={chartData} />
            )}
        </div>
    );
};

export default RiskChart;