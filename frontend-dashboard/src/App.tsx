import React, { Suspense } from 'react';

const LogDashboard = React.lazy(() => import('./pages/LogDashboard'));

const App: React.FC = () => {
  return (
    <Suspense fallback={<div style={{ padding: '20px', textAlign: 'center' }}>Loading dashboard...</div>}>
      <LogDashboard />
    </Suspense>
  );
};

export default App;