/**
 * API Client for VeritasLens Backend
 */

// Backend API URL - will be localhost for development
const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

/**
 * Analyze an image for AI manipulation
 * @param {File} file - Image file to analyze
 * @returns {Promise<Object>} Analysis results
 */
export async function analyzeImage(file) {
    try {
        const formData = new FormData();
        formData.append('file', file);

        const response = await fetch(`${API_URL}/analyze/image`, {
            method: 'POST',
            body: formData,
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Analysis failed');
        }

        return await response.json();
    } catch (error) {
        console.error('API Error:', error);
        throw error;
    }
}

/**
 * Analyze a video for deepfake manipulation
 * @param {File} file - Video file to analyze
 * @returns {Promise<Object>} Analysis results
 */
export async function analyzeVideo(file) {
    try {
        const formData = new FormData();
        formData.append('file', file);

        const response = await fetch(`${API_URL}/analyze/video`, {
            method: 'POST',
            body: formData,
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Analysis failed');
        }

        return await response.json();
    } catch (error) {
        console.error('API Error:', error);
        throw error;
    }
}

/**
 * Check if backend API is available
 * @returns {Promise<boolean>}
 */
export async function checkBackendHealth() {
    try {
        const response = await fetch(`${API_URL}/`);
        const data = await response.json();
        return data.status === 'online';
    } catch (error) {
        console.error('Backend health check failed:', error);
        return false;
    }
}
