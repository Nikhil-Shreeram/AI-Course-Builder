import React, { useState } from 'react';
import Header from './components/Header';
import CourseDisplay from './components/CourseDisplay';
import Loader from './components/Loader';
import { generateCourse } from './api';
import { BookOpen, Zap } from 'lucide-react';

function App() {
  const [topic, setTopic] = useState('');
  const [courseData, setCourseData] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleGenerateCourse = async () => {
    if (!topic) {
      setError('Please enter a topic to learn.');
      return;
    }
    setIsLoading(true);
    setError(null);
    setCourseData(null);

    try {
      const data = await generateCourse(topic);
      setCourseData(data);
    } catch (err) {
      setError('Failed to generate the course. Please try again.');
      console.error(err);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-brand-light text-brand-dark">
      <Header />
      <main className="container mx-auto px-4 py-8">
        <div className="max-w-3xl mx-auto text-center">
          <BookOpen className="mx-auto h-12 w-12 text-brand-primary" />
          <h1 className="mt-4 text-4xl font-bold tracking-tight sm:text-5xl">
            AI Course Builder
          </h1>
          <p className="mt-6 text-lg text-gray-600">
            Enter any topic you want to learn, and our AI will instantly create a personalized course for you.
          </p>
        </div>

        <div className="mt-12 max-w-xl mx-auto">
          <div className="flex flex-col sm:flex-row gap-4">
            <input
              type="text"
              value={topic}
              onChange={(e) => setTopic(e.target.value)}
              placeholder="e.g., 'Quantum Physics for Beginners'"
              className="flex-grow w-full px-4 py-3 text-lg border border-gray-300 rounded-lg focus:ring-2 focus:ring-brand-primary focus:border-brand-primary transition"
              disabled={isLoading}
            />
            <button
              onClick={handleGenerateCourse}
              disabled={isLoading}
              className="flex items-center justify-center px-6 py-3 text-lg font-semibold text-white bg-brand-primary rounded-lg shadow-md hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-brand-primary transition disabled:bg-indigo-300 disabled:cursor-not-allowed"
            >
              <Zap className="w-5 h-5 mr-2" />
              {isLoading ? 'Generating...' : 'Generate Course'}
            </button>
          </div>
          {error && <p className="mt-4 text-center text-red-600">{error}</p>}
        </div>

        <div className="mt-16">
          {isLoading && <Loader />}
          {courseData && <CourseDisplay course={courseData} />}
        </div>
      </main>
    </div>
  );
}

export default App;
