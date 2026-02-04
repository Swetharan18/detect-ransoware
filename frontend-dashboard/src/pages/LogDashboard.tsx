import React, { useEffect, useState, useRef } from 'react';
import '../styles/LogDashboard.css';

interface LogEntry {
  timestamp: string;
  level: string;
  message: string;
  rawLine: string;
}

const LogDashboard: React.FC = () => {
  const [logs, setLogs] = useState<LogEntry[]>([]);
  const [isRunning, setIsRunning] = useState(true);
  const [filter, setFilter] = useState('');
  const [autoScroll, setAutoScroll] = useState(true);
  const logsEndRef = useRef<HTMLDivElement>(null);

  const scrollToBottom = () => {
    if (autoScroll) {
      logsEndRef.current?.scrollIntoView({ behavior: 'smooth' });
    }
  };

  useEffect(scrollToBottom, [logs, autoScroll]);

  useEffect(() => {
    if (!isRunning) return;

    const fetchLogs = async () => {
      try {
        const response = await fetch('http://localhost:5000/logs');
        const data = await response.json();
        
        const parsed = (data.lines || []).map((line: string) => {
          const match = line.match(/^(\d{4}-\d{2}-\d{2}\s\d{2}:\d{2}:\d{2}(?:[,.]\d+)?)\s+(\w+)\s+(.*)$/);
          if (match) {
            return {
              timestamp: match[1],
              level: match[2],
              message: match[3],
              rawLine: line,
            };
          }
          return {
            timestamp: '',
            level: 'INFO',
            message: line,
            rawLine: line,
          };
        });

        setLogs(parsed);
      } catch (error) {
        console.error('Failed to fetch logs:', error);
      }
    };

    fetchLogs();
    const interval = setInterval(fetchLogs, 500);
    return () => clearInterval(interval);
  }, [isRunning]);

  const filteredLogs = logs.filter(log => 
    filter === '' || 
    log.level === filter || 
    log.message.toLowerCase().includes(filter.toLowerCase())
  );

  const getLogColor = (level: string) => {
    const colors: Record<string, string> = {
      ERROR: '#ff4444',
      WARNING: '#ffaa00',
      INFO: '#4488ff',
      DEBUG: '#888888',
      CRITICAL: '#ff0000',
    };
    return colors[level] || '#ffffff';
  };

  const stats = {
    total: logs.length,
    errors: logs.filter(l => l.level === 'ERROR').length,
    warnings: logs.filter(l => l.level === 'WARNING').length,
    critical: logs.filter(l => l.level === 'CRITICAL').length,
  };

  return (
    <div className="log-dashboard">
      <header className="dashboard-header">
        <h1>🚨 Ransomware Detector - Live Logs</h1>
        <div className="stats-bar">
          <div className="stat">
            <span className="stat-label">Total Logs:</span>
            <span className="stat-value">{stats.total}</span>
          </div>
          <div className="stat critical">
            <span className="stat-label">Critical:</span>
            <span className="stat-value">{stats.critical}</span>
          </div>
          <div className="stat error">
            <span className="stat-label">Errors:</span>
            <span className="stat-value">{stats.errors}</span>
          </div>
          <div className="stat warning">
            <span className="stat-label">Warnings:</span>
            <span className="stat-value">{stats.warnings}</span>
          </div>
        </div>
      </header>

      <div className="controls">
        <div className="search-filter">
          <input
            type="text"
            placeholder="Filter logs by level or keyword..."
            value={filter}
            onChange={(e) => setFilter(e.target.value)}
            className="filter-input"
          />
        </div>
        <div className="button-group">
          <button
            className={`toggle-btn ${isRunning ? 'active' : ''}`}
            onClick={() => setIsRunning(!isRunning)}
          >
            {isRunning ? '⏸ Pause' : '▶ Resume'}
          </button>
          <button
            className={`toggle-btn ${autoScroll ? 'active' : ''}`}
            onClick={() => setAutoScroll(!autoScroll)}
          >
            {autoScroll ? '🔒 Auto-scroll ON' : '🔓 Auto-scroll OFF'}
          </button>
          <button
            className="clear-btn"
            onClick={() => setLogs([])}
          >
            🗑 Clear
          </button>
        </div>
      </div>

      <div className="logs-container">
        <div className="logs-list">
          {filteredLogs.length === 0 ? (
            <div className="empty-state">
              {logs.length === 0 ? '⏳ Waiting for logs...' : '🔍 No logs match your filter'}
            </div>
          ) : (
            filteredLogs.map((log, idx) => (
              <div key={idx} className={`log-entry level-${log.level.toLowerCase()}`}>
                <span className="log-timestamp">{log.timestamp}</span>
                <span
                  className="log-level"
                  style={{ backgroundColor: getLogColor(log.level) }}
                >
                  {log.level}
                </span>
                <span className="log-message">{log.message}</span>
              </div>
            ))
          )}
          <div ref={logsEndRef} />
        </div>
      </div>

      <footer className="dashboard-footer">
        <small>
          {isRunning ? '🟢 Live' : '🔴 Paused'} | 
          Showing {filteredLogs.length} of {logs.length} logs | 
          API: http://localhost:5000/logs
        </small>
      </footer>
    </div>
  );
};

export default LogDashboard;
