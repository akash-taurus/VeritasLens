import React, { useState, useCallback } from 'react';
import { analyzeImage, checkBackendHealth } from '../services/api';
import VerificationReport from '../components/VerificationReport';

export default function App() {
    const [file, setFile] = useState(null);
    const [preview, setPreview] = useState(null);
    const [loading, setLoading] = useState(false);
    const [result, setResult] = useState(null);
    const [error, setError] = useState(null);
    const [backendOnline, setBackendOnline] = useState(null);
    const [dragActive, setDragActive] = useState(false);

    // Check backend health on mount
    React.useEffect(() => {
        checkBackendHealth().then(setBackendOnline);
    }, []);

    const handleFileSelect = useCallback((selectedFile) => {
        if (!selectedFile) return;

        // Validate file type
        if (!selectedFile.type.startsWith('image/')) {
            setError('Please select an image file');
            return;
        }

        // Validate file size (10MB max)
        const maxSize = 10 * 1024 * 1024;
        if (selectedFile.size > maxSize) {
            setError('Image size must be less than 10MB');
            return;
        }

        setFile(selectedFile);
        setError(null);
        setResult(null);

        // Create preview
        const reader = new FileReader();
        reader.onloadend = () => {
            setPreview(reader.result);
        };
        reader.readAsDataURL(selectedFile);
    }, []);

    const handleDrag = useCallback((e) => {
        e.preventDefault();
        e.stopPropagation();
        if (e.type === 'dragenter' || e.type === 'dragover') {
            setDragActive(true);
        } else if (e.type === 'dragleave') {
            setDragActive(false);
        }
    }, []);

    const handleDrop = useCallback((e) => {
        e.preventDefault();
        e.stopPropagation();
        setDragActive(false);

        if (e.dataTransfer.files && e.dataTransfer.files[0]) {
            handleFileSelect(e.dataTransfer.files[0]);
        }
    }, [handleFileSelect]);

    const handleAnalyze = async () => {
        if (!file) return;

        setLoading(true);
        setError(null);

        try {
            const analysisResult = await analyzeImage(file);
            setResult(analysisResult);
        } catch (err) {
            setError(err.message || 'Analysis failed. Please try again.');
        } finally {
            setLoading(false);
        }
    };

    const handleReset = () => {
        setFile(null);
        setPreview(null);
        setResult(null);
        setError(null);
    };

    return (
        <div className="min-h-screen bg-gradient-to-br from-indigo-500 via-purple-500 to-pink-500 p-6">
            <div className="max-w-2xl mx-auto">
                {/* Header */}
                <div className="text-center mb-8">
                    <h1 className="text-4xl font-bold text-white mb-2 flex items-center justify-center gap-2">
                        <span>🔍</span>
                        VeritasLens
                    </h1>
                    <p className="text-white/80 text-sm">AI Content Verification Suite</p>

                    {/* Backend status indicator */}
                    <div className="mt-3 flex items-center justify-center gap-2 text-xs">
                        <div className={`w-2 h-2 rounded-full ${backendOnline ? 'bg-green-400 animate-pulse' : 'bg-red-400'}`}></div>
                        <span className="text-white/70">
                            {backendOnline === null ? 'Checking backend...' : backendOnline ? 'Backend Online' : 'Backend Offline'}
                        </span>
                    </div>
                </div>

                {/* Main Content */}
                <div className="bg-white rounded-2xl shadow-2xl p-6">
                    {!result ? (
                        <>
                            {/* Upload Area */}
                            <div
                                className={`border-3 border-dashed rounded-xl p-8 text-center transition-all ${dragActive
                                        ? 'border-primary-500 bg-primary-50'
                                        : preview
                                            ? 'border-gray-300 bg-gray-50'
                                            : 'border-gray-300 hover:border-primary-400'
                                    }`}
                                onDragEnter={handleDrag}
                                onDragLeave={handleDrag}
                                onDragOver={handleDrag}
                                onDrop={handleDrop}
                            >
                                {preview ? (
                                    <div className="space-y-4">
                                        <img
                                            src={preview}
                                            alt="Preview"
                                            className="max-w-full max-h-64 mx-auto rounded-lg shadow-md"
                                        />
                                        <div className="text-sm text-gray-600">
                                            <p className="font-medium">{file.name}</p>
                                            <p className="text-xs text-gray-400">
                                                {(file.size / 1024).toFixed(1)} KB
                                            </p>
                                        </div>
                                    </div>
                                ) : (
                                    <div className="space-y-4">
                                        <div className="text-6xl">📸</div>
                                        <div>
                                            <p className="text-lg font-medium text-gray-700 mb-1">
                                                Drop an image here or click to select
                                            </p>
                                            <p className="text-sm text-gray-500">
                                                Supports: JPG, PNG, WebP (Max 10MB)
                                            </p>
                                        </div>
                                        <input
                                            type="file"
                                            accept="image/*"
                                            onChange={(e) => handleFileSelect(e.target.files[0])}
                                            className="hidden"
                                            id="file-upload"
                                        />
                                        <label
                                            htmlFor="file-upload"
                                            className="inline-block px-6 py-3 bg-gradient-to-r from-primary-500 to-purple-500 text-white rounded-lg cursor-pointer hover:shadow-lg transition-all transform hover:scale-105"
                                        >
                                            Select Image
                                        </label>
                                    </div>
                                )}
                            </div>

                            {/* Error Display */}
                            {error && (
                                <div className="mt-4 p-4 bg-red-50 border border-red-200 rounded-lg">
                                    <p className="text-red-700 text-sm">⚠️ {error}</p>
                                </div>
                            )}

                            {/* Action Buttons */}
                            {preview && (
                                <div className="mt-6 flex gap-3">
                                    <button
                                        onClick={handleAnalyze}
                                        disabled={loading || !backendOnline}
                                        className="flex-1 py-3 px-6 bg-gradient-to-r from-indigo-500 to-purple-600 text-white rounded-lg font-medium hover:shadow-xl transition-all transform hover:scale-105 disabled:opacity-50 disabled:cursor-not-allowed disabled:transform-none"
                                    >
                                        {loading ? (
                                            <span className="flex items-center justify-center gap-2">
                                                <span className="animate-spin">⚙️</span>
                                                Analyzing...
                                            </span>
                                        ) : (
                                            '🔍 Analyze Image'
                                        )}
                                    </button>
                                    <button
                                        onClick={handleReset}
                                        disabled={loading}
                                        className="py-3 px-6 bg-gray-200 text-gray-700 rounded-lg font-medium hover:bg-gray-300 transition-all disabled:opacity-50"
                                    >
                                        Reset
                                    </button>
                                </div>
                            )}

                            {/* Info Cards */}
                            <div className="mt-8 grid grid-cols-3 gap-4 text-center">
                                <div className="p-3 bg-blue-50 rounded-lg">
                                    <p className="text-2xl mb-1">📋</p>
                                    <p className="text-xs font-medium text-blue-900">Metadata</p>
                                    <p className="text-xs text-blue-600">Level 1</p>
                                </div>
                                <div className="p-3 bg-purple-50 rounded-lg">
                                    <p className="text-2xl mb-1">📊</p>
                                    <p className="text-xs font-medium text-purple-900">Frequency</p>
                                    <p className="text-xs text-purple-600">Level 2</p>
                                </div>
                                <div className="p-3 bg-pink-50 rounded-lg">
                                    <p className="text-2xl mb-1">🤖</p>
                                    <p className="text-xs font-medium text-pink-900">AI Model</p>
                                    <p className="text-xs text-pink-600">Level 3</p>
                                </div>
                            </div>
                        </>
                    ) : (
                        <>
                            {/* Verification Report */}
                            <VerificationReport result={result} preview={preview} />

                            <button
                                onClick={handleReset}
                                className="mt-6 w-full py-3 px-6 bg-gradient-to-r from-indigo-500 to-purple-600 text-white rounded-lg font-medium hover:shadow-xl transition-all transform hover:scale-105"
                            >
                                Analyze Another Image
                            </button>
                        </>
                    )}
                </div>

                {/* Footer */}
                <div className="mt-6 text-center text-white/60 text-xs">
                    <p>VeritasLens v1.0 • Multi-Modal Forensic Analysis</p>
                </div>
            </div>
        </div>
    );
}
