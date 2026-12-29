import React, { useState } from 'react';
import UploadForm from './UploadForm';

const API_URL = import.meta.env.PROD ? "" : "http://localhost:8000";

const AdminLogin = () => {
    const [username, setUsername] = useState("");
    const [password, setPassword] = useState("");
    const [authToken, setAuthToken] = useState(null);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState("");

    const handleLogin = async (e) => {
        e.preventDefault();
        setLoading(true);
        setError("");

        try {
            const response = await fetch(`${API_URL}/auth/login`, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                },
                body: JSON.stringify({ username, password }),
            });

            let data = {};
            try {
                data = await response.json();
            } catch {
                data = {};
            }

            if (!response.ok || !data.token) {
                throw new Error(data.detail || "Invalid credentials");
            }

            setAuthToken(data.token);
            setPassword("");
            setError("");
        } catch (err) {
            setError(err.message || "Invalid credentials");
        } finally {
            setLoading(false);
        }
    };

    const handleUnauthorized = () => {
        setAuthToken(null);
        setError("Session expired. Please log in again.");
    };

    if (authToken) {
        return (
            <div className="admin-container">
                <h2>Admin Dashboard</h2>
                <UploadForm authToken={authToken} onUnauthorized={handleUnauthorized} />
                <button
                    onClick={() => setAuthToken(null)}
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
                        autoComplete="username"
                        disabled={loading}
                    />
                </div>
                <div className="form-group">
                    <label>Password</label>
                    <input
                        type="password"
                        value={password}
                        onChange={(e) => setPassword(e.target.value)}
                        autoComplete="current-password"
                        disabled={loading}
                    />
                </div>
                {error && <p className="error">{error}</p>}
                <button type="submit" disabled={loading}>
                    {loading ? "Logging in..." : "Login"}
                </button>
            </form>
        </div>
    );
};

export default AdminLogin;

