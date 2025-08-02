import axios from 'axios';

// The base URL for your Django backend.
// This assumes your React app is running on localhost:3000 and Django on localhost:8000.
const API_URL = 'http://localhost:8000/api/v1';

/**
 * Sends a request to the backend to generate a new course.
 * @param {string} topic The topic for the course.
 * @returns {Promise<object>} The generated course data.
 */
export const generateCourse = async (topic) => {
  try {
    const response = await axios.post(`${API_URL}/courses/generate/`, { topic });
    return response.data;
  } catch (error) {
    console.error("Error generating course:", error.response ? error.response.data : error.message);
    throw error;
  }
};
