// frontend/src/components/ErrorDisplay.tsx
import React from 'react';

interface ErrorDisplayProps {
  message: string;
  details?: string;
  onRetry?: () => void;
}

const ErrorDisplay: React.FC<ErrorDisplayProps> = ({ message, details, onRetry }) => {
  if (!message) return null;

  // Log details to console for debugging
  if (details) {
    console.error("Error details:", details);
  } else {
    console.error("Error:", message);
  }

  return (
    <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded relative" role="alert">
      <strong className="font-bold">Error: </strong>
      <span className="block sm:inline">{message}</span>
      {onRetry && (
        <button
          onClick={onRetry}
          className="ml-4 px-3 py-1 bg-red-600 text-white rounded-lg hover:bg-red-700 focus:outline-none focus:ring-2 focus:ring-red-500"
        >
          Retry
        </button>
      )}
      {details && (
        <p className="text-sm mt-2">Details: {details}</p>
      )}
    </div>
  );
};

export default ErrorDisplay;
