import React, { useState } from 'react';

const API_URL = import.meta.env.PROD ? "" : "http://localhost:8000";

const PromiseDisplay = () => {
    const [promise, setPromise] = useState(null);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);

    const fetchPromise = async () => {
        setLoading(true);
        setError(null);
        try {
            const response = await fetch(`${API_URL}/promise/random`);
            if (!response.ok) {
                if (response.status === 404) {
                    throw new Error("No promises found. Please upload some promises!");
                }
                throw new Error("Failed to fetch promise");
            }
            const data = await response.json();
            setPromise(data);
        } catch (err) {
            setError(err.message);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="promise-container">
            {!promise && !loading && !error && (
                <p style={{ color: '#7f8c8d', marginBottom: '1rem' }}>
                    Click below to receive a word for today.
                </p>
            )}

            {loading && <p>Loading...</p>}
            {error && <p className="error">{error}</p>}

            {!loading && !error && promise && (
                <div key={promise.id} className="promise-content">
                    <div className="promise-text">"{promise.text}"</div>
                    <div className="citation">- {promise.citation}</div>
                </div>
            )}

            <button onClick={fetchPromise} disabled={loading}>
                Receive Promise
            </button>
        </div>
    );
};

export default PromiseDisplay;
