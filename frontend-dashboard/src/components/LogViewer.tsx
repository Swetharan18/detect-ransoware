import React from 'react';
import LogItem from './LogItem';
import { LogEntry } from '../types';

interface LogViewerProps {
  logs: LogEntry[];
}

const LogViewer: React.FC<LogViewerProps> = ({ logs }) => {
  return (
    <div>
      <h2>Log Viewer</h2>
      <ul>
        {logs.map((log, index) => (
          <LogItem key={index} log={log} />
        ))}
      </ul>
    </div>
  );
};

export default LogViewer;