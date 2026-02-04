export interface LogEntry {
    id: string;
    timestamp: string;
    level: 'info' | 'warning' | 'error';
    message: string;
    metadata?: Record<string, any>;
}

export interface ApiResponse<T> {
    data: T;
    message: string;
    status: number;
}