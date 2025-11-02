import { useState } from 'react'
import ChatWidget from './components/ChatWidget'
import LandingPage from './components/LandingPage'

function App() {
  return (
    <div className="min-h-screen relative">
      {/* Video Background */}
      <div className="fixed inset-0 w-full h-full overflow-hidden -z-10">
        <video
          autoPlay
          loop
          muted
          playsInline
          className="absolute w-full h-full object-cover"
        >
          {/* Using Pexels free video - Ocean waves and port */}
          <source src="https://videos.pexels.com/video-files/3571264/3571264-uhd_2560_1440_30fps.mp4" type="video/mp4" />
        </video>
        {/* Dark overlay for better readability */}
        <div className="absolute inset-0 bg-black/50"></div>
      </div>

      {/* Content */}
      <div className="relative z-10">
        <LandingPage />
        <ChatWidget />
      </div>
    </div>
  )
}

export default App
