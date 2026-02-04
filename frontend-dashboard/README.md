# Frontend Dashboard

This project is a frontend dashboard that displays logs and connects to a backend service. It is built using React and TypeScript, and utilizes Vite as the build tool.

## Project Structure

```
frontend-dashboard
├── public
│   └── index.html          # Main HTML entry point
├── src
│   ├── main.tsx           # Entry point for the React application
│   ├── App.tsx            # Main App component with routing
│   ├── pages
│   │   └── Dashboard.tsx   # Dashboard component displaying logs
│   ├── components
│   │   ├── LogViewer.tsx   # Component for viewing logs
│   │   ├── LogItem.tsx     # Component for a single log entry
│   │   └── Header.tsx      # Header component with navigation
│   ├── services
│   │   └── api.ts          # API service for fetching logs
│   ├── hooks
│   │   └── useWebSocket.ts  # Custom hook for WebSocket connections
│   ├── utils
│   │   └── format.ts       # Utility functions for formatting logs
│   ├── types
│   │   └── index.ts        # TypeScript interfaces and types
│   └── styles
│       └── globals.css     # Global CSS styles
├── package.json            # npm configuration file
├── tsconfig.json           # TypeScript configuration file
├── vite.config.ts          # Vite configuration file
├── .gitignore              # Git ignore file
└── README.md               # Project documentation
```

## Getting Started

To get started with the project, follow these steps:

1. Clone the repository:
   ```
   git clone <repository-url>
   cd frontend-dashboard
   ```

2. Install the dependencies:
   ```
   npm install
   ```

3. Start the development server:
   ```
   npm run dev
   ```

4. Open your browser and navigate to `http://localhost:3000` to view the dashboard.

## Features

- Real-time log updates via WebSocket.
- Display of log entries with relevant metadata.
- Responsive design for various screen sizes.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.