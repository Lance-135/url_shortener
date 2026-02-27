
// export default App
import { useState } from 'react'
// import './index.css'
import Home from './pages/home'
import AnalyticsDashboard from './pages/dashboard';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import NavBar from './components/navbar'
import { Toaster } from 'react-hot-toast'

function App() {
  return (
		<>
      <Router>
      <div className="app-container">
        <NavBar />
        <main className="main-content">
          <Routes>
            <Route path="/" element={<Home/>} />
            <Route path="/dashboard" element={<AnalyticsDashboard/>} />
          </Routes>
        </main>
      </div>
      </Router>
      <Toaster position="bottom-right" reverseOrder={false} />
    </> 
  )
}

export default App