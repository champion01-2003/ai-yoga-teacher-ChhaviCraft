import { useState } from 'react'

function App() {
  return (
    <div style={{ backgroundColor: 'black', color: 'white', height: '100vh', padding: '50px' }}>
      <h1>TEST SUCCESSFUL</h1>
      <p>If you can see this, React is working.</p>
      <img src="http://localhost:5000/video_feed" alt="Video Feed" style={{ border: '2px solid red', width: '500px'}} />
    </div>
  )
}

export default App