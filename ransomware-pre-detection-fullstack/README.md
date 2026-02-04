# Ransomware Pre-Detection Fullstack

This project is a fullstack application designed to detect potential ransomware attacks by monitoring file changes and calculating risk based on entropy analysis. It consists of a backend implemented in Python and a frontend built with React.

## Project Structure

```
ransomware-pre-detection-fullstack
├── backend
│   ├── main.py               # Entry point of the backend application
│   ├── api.py                # API endpoints for frontend interaction
│   ├── entropy.py            # Computes Shannon entropy of files
│   ├── monitor.py            # Monitors file changes
│   ├── intent_engine.py      # Calculates risk based on file changes
│   ├── responder.py          # Handles responses to detected risks
│   ├── requirements.txt      # Python dependencies for the backend
│   └── test_files
│       └── simulate_attack.py # Simulates a ransomware attack
├── frontend
│   ├── package.json          # Configuration for the frontend application
│   ├── public
│   │   └── index.html        # Main HTML file for the frontend
│   └── src
│       ├── index.js          # Entry point for the React application
│       ├── App.js            # Main App component
│       ├── components
│       │   ├── Dashboard.js   # Displays current risk status
│       │   └── RiskChart.js   # Visualizes risk data
│       └── api
│           └── backend.js     # Functions for API calls to the backend
├── .gitignore                # Files and directories to ignore in version control
└── README.md                 # Documentation for the project
```

## Getting Started

### Prerequisites

- Python 3.8 or higher
- Node.js and npm (for the frontend)

### Backend Setup

1. Navigate to the `backend` directory:
   ```
   cd backend
   ```

2. Install the required Python packages:
   ```
   pip install -r requirements.txt
   ```

3. Start the backend application:
   ```
   python main.py
   ```

### Frontend Setup

1. Navigate to the `frontend` directory:
   ```
   cd frontend
   ```

2. Install the required Node.js packages:
   ```
   npm install
   ```

3. Start the frontend application:
   ```
   npm start
   ```

### Usage

- The frontend application will connect to the backend API to fetch risk data and display it in real-time.
- The backend will monitor the specified directory for file changes and calculate risk based on the defined logic.

### Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements or bug fixes.

### License

This project is licensed under the MIT License. See the LICENSE file for details.