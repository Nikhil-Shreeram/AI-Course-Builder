import React, { useState } from 'react';
import { Book, Film, CheckCircle, XCircle } from 'lucide-react';
import ReactMarkdown from 'react-markdown';

const CourseDisplay = ({ course }) => {
  // State to keep track of which lesson is currently being viewed, using 'order' as the ID
  const [activeLessonOrder, setActiveLessonOrder] = useState(course.lessons[0]?.order !== undefined ? course.lessons[0].order : 0);

  // Handle cases where the AI might not return any lessons
  if (!course || !course.lessons || course.lessons.length === 0) {
    return (
      <div className="text-center p-8 bg-white rounded-lg shadow-md">
        <h2 className="text-2xl font-bold text-gray-800">No course content available.</h2>
        <p className="text-gray-600 mt-2">The AI could not generate a course for this topic. Please try another one.</p>
      </div>
    );
  }

  // Find the full lesson object based on the active lesson's order
  const currentLesson = course.lessons.find(lesson => lesson.order === activeLessonOrder);

  return (
    <div className="bg-white rounded-2xl shadow-lg overflow-hidden">
      <div className="p-6 sm:p-8">
        <h2 className="text-3xl font-bold text-brand-dark tracking-tight">Your Course: {course.topic}</h2>
      </div>
      <div className="flex flex-col md:flex-row border-t border-gray-200">
        {/* Sidebar with the list of lessons */}
        <aside className="w-full md:w-1/3 lg:w-1/4 border-r border-gray-200 bg-gray-50">
          <nav className="p-4">
            <h3 className="px-3 text-xs font-semibold uppercase text-gray-500 tracking-wider">Lessons</h3>
            <ul className="mt-2 space-y-1">
              {course.lessons.map((lesson) => (
                <li key={lesson.order}>
                  <button
                    onClick={() => setActiveLessonOrder(lesson.order)}
                    className={`w-full text-left flex items-center gap-3 px-3 py-2 rounded-md text-sm font-medium transition ${
                      activeLessonOrder === lesson.order
                        ? 'bg-brand-primary text-white'
                        : 'text-gray-700 hover:bg-gray-200'
                    }`}
                  >
                    <Book className="w-5 h-5" />
                    <span>{lesson.title}</span>
                  </button>
                </li>
              ))}
            </ul>
          </nav>
        </aside>

        {/* Main content area to display the selected lesson */}
        <main className="w-full md:w-2/3 lg:w-3/4 p-6 sm:p-8">
          {currentLesson ? (
            // Use the lesson's order as the key to force re-renders
            <LessonContent key={currentLesson.order} lesson={currentLesson} />
          ) : (
            <p>Select a lesson to begin.</p>
          )}
        </main>
      </div>
    </div>
  );
};

// Component to render the content of a single lesson
const LessonContent = ({ lesson }) => {
  // Safely parse the video URL to prevent errors
  let videoId = null;
  if (lesson.video_url) {
    try {
      const url = new URL(lesson.video_url);
      videoId = url.searchParams.get('v');
    } catch (error) {
      console.error("Invalid video URL provided:", lesson.video_url);
    }
  }

  return (
    <article className="prose lg:prose-lg max-w-none">
      <h1 className="text-4xl font-bold text-brand-dark">{lesson.title}</h1>
      
      {/* Video player for the lesson, if a valid URL is provided */}
      {videoId && (
        <div className="my-8">
          <h2 className="flex items-center gap-2 text-2xl font-semibold mb-4">
            <Film className="w-6 h-6 text-brand-secondary" />
            <span>Video Lesson</span>
          </h2>
          <div className="aspect-w-16 aspect-h-9 rounded-lg overflow-hidden shadow-md">
            <iframe 
              src={`https://www.youtube.com/embed/${videoId}`}
              title={lesson.title} 
              frameBorder="0" 
              allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" 
              allowFullScreen
              className="w-full h-full"
            ></iframe>
          </div>
        </div>
      )}

      {/* --- FIX: Added a top margin class (mt-6) to create space --- */}
      <ReactMarkdown className="mt-6 text-gray-700">
        {lesson.content}
      </ReactMarkdown>

      {/* Section for practice exercises */}
      {lesson.exercises && lesson.exercises.length > 0 && (
        <div className="mt-12 border-t pt-8">
          <h2 className="text-2xl font-semibold mb-6">Practice Exercises</h2>
          <div className="space-y-8">
            {/* Using a more stable key for the exercises */}
            {lesson.exercises.map((ex, index) => <Exercise key={`${lesson.order}-${index}`} exercise={ex} />)}
          </div>
        </div>
      )}
    </article>
  );
};

// Component to render a single interactive exercise
const Exercise = ({ exercise }) => {
  const [selected, setSelected] = useState(null);
  const [userAnswer, setUserAnswer] = useState('');
  const [isSubmitted, setIsSubmitted] = useState(false);

  // Check correctness for both multiple choice and text input
  const isCorrect = exercise.choices
    ? selected === exercise.answer
    : userAnswer.trim().toLowerCase() === exercise.answer.trim().toLowerCase();

  return (
    <div className="p-6 bg-brand-light rounded-xl border border-gray-200">
      <p className="font-semibold text-lg">{exercise.question}</p>
      
      {/* Renders multiple-choice options if they exist */}
      {exercise.choices ? (
        <div className="mt-4 space-y-3">
          {Object.entries(exercise.choices).map(([key, value]) => (
            <button
              key={key}
              onClick={() => !isSubmitted && setSelected(key)}
              className={`w-full text-left p-3 rounded-lg border-2 transition ${
                isSubmitted
                  ? key === exercise.answer ? 'bg-green-100 border-green-400' : (key === selected ? 'bg-red-100 border-red-400' : 'border-gray-300')
                  : selected === key ? 'border-brand-primary bg-indigo-50' : 'border-gray-300 hover:bg-gray-100'
              }`}
            >
              <span className="font-bold mr-2">{key}.</span> {value}
            </button>
          ))}
          <button 
            onClick={() => setIsSubmitted(true)}
            disabled={!selected || isSubmitted}
            className="mt-4 px-4 py-2 bg-brand-primary text-white rounded-md disabled:bg-gray-300"
          >
            Check Answer
          </button>
          {isSubmitted && (
            <div className={`mt-4 flex items-center gap-2 font-semibold ${isCorrect ? 'text-green-600' : 'text-red-600'}`}>
              {isCorrect ? <CheckCircle className="w-5 h-5" /> : <XCircle className="w-5 h-5" />}
              <span>{isCorrect ? 'Correct!' : `Not quite. The correct answer is ${exercise.answer}.`}</span>
            </div>
          )}
        </div>
      ) : (
        // Renders a text area for open-ended questions
        <div className="mt-4">
          <textarea
            value={userAnswer}
            onChange={(e) => setUserAnswer(e.target.value)}
            disabled={isSubmitted}
            className="w-full p-3 mt-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-brand-primary transition"
            placeholder="Type your answer here..."
            rows="3"
          />
          <button 
            onClick={() => setIsSubmitted(true)}
            disabled={!userAnswer || isSubmitted}
            className="mt-4 px-4 py-2 bg-brand-primary text-white rounded-md disabled:bg-gray-300"
          >
            Check Answer
          </button>
          {isSubmitted && (
            <div className={`mt-4 flex items-center gap-2 font-semibold ${isCorrect ? 'text-green-600' : 'text-red-600'}`}>
              {isCorrect ? <CheckCircle className="w-5 h-5" /> : <XCircle className="w-5 h-5" />}
              <span>{isCorrect ? 'Correct!' : `The expected answer is: ${exercise.answer}`}</span>
            </div>
          )}
        </div>
      )}
    </div>
  );
};

export default CourseDisplay;
