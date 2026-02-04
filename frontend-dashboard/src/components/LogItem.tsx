import React from 'react';

interface LogItemProps {
    timestamp: string;
    level: string;
    message: string;
}

const LogItem: React.FC<LogItemProps> = ({ timestamp, level, message }) => {
    return (
        <div className="log-item">
            <span className="log-timestamp">{timestamp}</span>
            <span className={`log-level log-level-${level.toLowerCase()}`}>{level}</span>
            <span className="log-message">{message}</span>
        </div>
    );
};

export default LogItem;