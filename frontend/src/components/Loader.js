import React from 'react';

const Loader = () => {
  return (
    <div className="flex flex-col items-center justify-center text-center p-8">
      <div className="w-16 h-16 border-4 border-brand-primary border-t-transparent rounded-full animate-spin"></div>
      <p className="mt-4 text-lg font-semibold text-gray-700">
        Generating your course...
      </p>
      <p className="text-gray-500">This may take a minute. Please wait.</p>
    </div>
  );
};

export default Loader;
