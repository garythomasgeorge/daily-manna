import React, { useRef, useState } from 'react';

const API_URL = import.meta.env.PROD ? "" : "http://localhost:8000";

const UploadForm = ({ authToken, onUnauthorized }) => {
    const [file, setFile] = useState(null);
    const [message, setMessage] = useState("");
    const [uploading, setUploading] = useState(false);
    const fileInputRef = useRef(null);

    const handleFileChange = (e) => {
        setFile(e.target.files[0]);
    };

    const handleUpload = async (e) => {
        e.preventDefault();
        if (!file) return;

        setUploading(true);
        setMessage("");

        const formData = new FormData();
        formData.append("file", file);

        try {
            const response = await fetch(`${API_URL}/upload`, {
                method: "POST",
                headers: {
                    Authorization: `Bearer ${authToken}`,
                },
                body: formData,
            });

            if (response.status === 401) {
                setMessage("Error: Session expired. Please log in again.");
                onUnauthorized?.();
                return;
            }

            let data = {};
            try {
                data = await response.json();
            } catch {
                data = {};
            }

            if (!response.ok) {
                throw new Error(data.detail || "Upload failed");
            }

            setMessage(data.message);
            setFile(null);
            if (fileInputRef.current) {
                fileInputRef.current.value = "";
            }
        } catch (err) {
            setMessage(`Error: ${err.message}`);
        } finally {
            setUploading(false);
        }
    };

    return (
        <div className="upload-section">
            <h3>Upload New Promises</h3>
            <form className="upload-form" onSubmit={handleUpload}>
                <p>Upload a .txt, .pdf, or .docx file containing promises.</p>
                <p style={{ fontSize: '0.8rem', color: '#666', marginBottom: '10px' }}>
                    Format expectation: Text... [Book] [Chapter]:[Verse]
                </p>
                <input
                    id="file-input"
                    ref={fileInputRef}
                    type="file"
                    accept=".txt,.pdf,.docx"
                    onChange={handleFileChange}
                    disabled={uploading}
                />
                <button type="submit" disabled={!file || uploading} style={{ marginTop: '10px', fontSize: '0.9rem', padding: '8px 16px' }}>
                    {uploading ? "Uploading..." : "Upload"}
                </button>
                {message && <p className={message.startsWith("Error") ? "error" : "message"}>{message}</p>}
            </form>
        </div>
    );
};

export default UploadForm;

