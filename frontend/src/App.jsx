import { useState, useEffect } from 'react'
import Dashboard from './components/Dashboard'
import AuthButton from './components/AuthButton'
import Header from './components/Header'
import './App.css'
import { checkAuthStatus } from './services/api'

function App() {
  const [isAuthenticated, setIsAuthenticated] = useState(false)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    // Check authentication status on mount
    checkAuth()

    // Check for auth callback
    const params = new URLSearchParams(window.location.search)
    if (params.get('auth') === 'success') {
      setIsAuthenticated(true)
      // Clean URL
      window.history.replaceState({}, document.title, '/')
    } else if (params.get('auth') === 'error') {
      const message = params.get('message')
      alert(`Authentication failed: ${message}`)
      window.history.replaceState({}, document.title, '/')
    }
  }, [])

  const checkAuth = async () => {
    try {
      const status = await checkAuthStatus()
      setIsAuthenticated(status.authenticated)
    } catch (error) {
      console.error('Failed to check auth status:', error)
    } finally {
      setLoading(false)
    }
  }

  if (loading) {
    return (
      <div className="app">
        <div className="loading-container">
          <div className="loading-spinner"></div>
          <p>Loading...</p>
        </div>
      </div>
    )
  }

  return (
    <div className="app">
      <Header />
      <main className="main-content">
        {!isAuthenticated ? (
          <div className="auth-container">
            <div className="auth-card">
              <div className="auth-icon">
                <svg width="80" height="80" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                  <path d="M12 2L2 7l10 5 10-5-10-5z"></path>
                  <path d="M2 17l10 5 10-5M2 12l10 5 10-5"></path>
                </svg>
              </div>
              <h2>Welcome to WakeMeUp</h2>
              <p>AI-powered job application tracker. Never lose track of where you applied, who responded, and when your interviews are.</p>
              <AuthButton onAuthSuccess={() => setIsAuthenticated(true)} />
              <div className="features">
                <div className="feature">
                  <span className="feature-icon">💼</span>
                  <span>Track Applications</span>
                </div>
                <div className="feature">
                  <span className="feature-icon">📞</span>
                  <span>Find Interviews</span>
                </div>
                <div className="feature">
                  <span className="feature-icon">📊</span>
                  <span>Status Dashboard</span>
                </div>
              </div>
            </div>
          </div>
        ) : (
          <Dashboard />
        )}
      </main>
    </div>
  )
}

export default App

