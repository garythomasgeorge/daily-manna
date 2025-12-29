import React, { useState } from 'react';
import UploadForm from './UploadForm';

const AdminLogin = () => {
    const [username, setUsername] = useState("");
    const [password, setPassword] = useState("");
    const [isAuthenticated, setIsAuthenticated] = useState(false);
    const [error, setError] = useState("");

    const handleLogin = (e) => {
        e.preventDefault();
        // Hardcoded simple credentials as requested
        if (username === "admin" && password === "manna2025") {
            setIsAuthenticated(true);
            setError("");
        } else {
            setError("Invalid credentials");
        }
    };

    if (isAuthenticated) {
        return (
            <div className="admin-container">
                <h2>Admin Dashboard</h2>
                <UploadForm />
                <button
                    onClick={() => setIsAuthenticated(false)}
                    style={{ marginTop: '2rem', backgroundColor: '#7f8c8d' }}
                >
                    Logout
                </button>
            </div>
        );
    }

    return (
        <div className="login-container">
            <h2>Admin Login</h2>
            <form onSubmit={handleLogin} className="login-form">
                <div className="form-group">
                    <label>Username</label>
                    <input
                        type="text"
                        value={username}
                        onChange={(e) => setUsername(e.target.value)}
                    />
                </div>
                <div className="form-group">
                    <label>Password</label>
                    <input
                        type="password"
                        value={password}
                        onChange={(e) => setPassword(e.target.value)}
                    />
                </div>
                {error && <p className="error">{error}</p>}
                <button type="submit">Login</button>
            </form>
        </div>
    );
};

export default AdminLogin;
