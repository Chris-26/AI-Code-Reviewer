import { useState } from "react";

function App() {
    const [code, setCode] = useState("");
    const [review, setReview] = useState("");
    const [isLoading, setIsLoading] = useState(false)
    console.log(isLoading)
    async function handleReview() {
      setIsLoading(true)
      const requestOptions = {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ code })
      };
      fetch('http://127.0.0.1:8000/review', requestOptions)
          .then(response => response.json())
          .then(data => setReview(data))
          .then(() => setIsLoading(false));
    }
  
  return (
    <>
    <div className='flex min-h-screen flex-col items-center justify-center text-center p-6 bg-gray-50'>
      <h1 className='text-3xl font-bold mb-4'>AI Code Reviewer</h1>

      <div className='flex flex-col items-center w-full max-w-4xl gap-4'>
        <div className='w-full text-left'>
          <label className='block font-semibold mb-2 text-gray-700'>Paste your code below:</label>
          <textarea 
            className='w-full h-64 p-4 border-2 border-black rounded-md font-mono text-sm resize-y focus:outline-none focus:ring-2 focus:ring-blue-500' 
            placeholder="Paste your code here..."
            onChange={(e) => setCode(e.target.value)} 
            value={code} 
          />
        </div>

        <button 
          className={`px-6 py-2 bg-black text-white rounded-md font-medium hover:bg-gray-800 transition-colors my-2 ${isLoading ? 'opacity-50 cursor-not-allowed' : ''}`}
          onClick={handleReview}
          disabled={isLoading}
        >
          {!isLoading ? 'Review Code' : 'Reviewing...'}
        </button>
        
        <div className='w-full text-left'>
          <label className='block font-semibold mb-2 text-gray-700'>Review Output:</label>
          <textarea 
            className='w-full h-64 p-4 border-2 border-black rounded-md font-mono text-sm bg-gray-100 resize-y focus:outline-none' 
            placeholder="AI feedback will appear here..."
            value={typeof review === "object" ? JSON.stringify(review, null, 2) : review} 
            readOnly
          />
        </div>
      </div>
    </div>
    </>
  )
}

export default App;