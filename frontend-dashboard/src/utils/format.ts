export const formatTimestamp = (timestamp: string): string => {
    const date = new Date(timestamp);
    return date.toLocaleString();
};

export const formatLogLevel = (level: string): string => {
    switch (level.toLowerCase()) {
        case 'error':
            return 'Error';
        case 'warn':
            return 'Warning';
        case 'info':
            return 'Information';
        case 'debug':
            return 'Debug';
        default:
            return 'Unknown';
    }
};