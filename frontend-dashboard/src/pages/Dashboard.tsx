import React, { useEffect, useState } from 'react';
import LogViewer from '../components/LogViewer';
import { fetchLogs } from '../services/api';
import { LogEntry } from '../types';

const Dashboard: React.FC = () => {
    const [logs, setLogs] = useState<LogEntry[]>([]);
    const [loading, setLoading] = useState<boolean>(true);
    const [error, setError] = useState<string | null>(null);

    useEffect(() => {
        const loadLogs = async () => {
            try {
                const logData = await fetchLogs();
                setLogs(logData);
            } catch (err) {
                setError('Failed to load logs');
            } finally {
                setLoading(false);
            }
        };

        loadLogs();
    }, []);

    if (loading) {
        return <div>Loading...</div>;
    }

    if (error) {
        return <div>{error}</div>;
    }

    return (
        <div>
            <h1>Dashboard</h1>
            <LogViewer logs={logs} />
        </div>
    );
};

export default Dashboard;