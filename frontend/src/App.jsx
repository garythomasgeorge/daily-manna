import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import PromiseDisplay from './components/PromiseDisplay';
import AdminLogin from './components/AdminLogin';

function App() {
  return (
    <Router>
      <div className="app-content">
        <h1>
          <Link to="/">Gloria New Year Promises: 2026</Link>
        </h1>

        <Routes>
          <Route path="/" element={<PromiseDisplay />} />
          <Route path="/admin" element={<AdminLogin />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;
