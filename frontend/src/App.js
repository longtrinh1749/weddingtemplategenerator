import React, { useEffect, useState } from 'react';
import './App.css';

function App() {
  const [apiStatus, setApiStatus] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Test API connection
    const apiUrl = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';
    
    fetch(apiUrl)
      .then(response => response.json())
      .then(data => {
        setApiStatus(data);
        setLoading(false);
      })
      .catch(error => {
        console.error('API connection error:', error);
        setApiStatus({ error: 'Unable to connect to backend API' });
        setLoading(false);
      });
  }, []);

  return (
    <div className="App">
      <header className="App-header">
        <h1>Wedding Templates</h1>
        <p>Responsive Web Application</p>
        
        {loading ? (
          <p>Connecting to backend...</p>
        ) : (
          <div className="api-status">
            {apiStatus?.message ? (
              <div className="status-success">
                <p>✅ Backend API: {apiStatus.message}</p>
                <p>Version: {apiStatus.version}</p>
                <p>Status: {apiStatus.status}</p>
              </div>
            ) : (
              <div className="status-error">
                <p>❌ {apiStatus?.error || 'API connection failed'}</p>
              </div>
            )}
          </div>
        )}
        
        <div className="info">
          <p>Frontend running on port 3000</p>
          <p>Backend API should be on port 5000</p>
        </div>
      </header>
    </div>
  );
}

export default App;

