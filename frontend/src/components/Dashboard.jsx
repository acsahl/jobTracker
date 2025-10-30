import { useState, useEffect } from 'react'
import { sendTask } from '../services/api'
import JobDashboard from './JobDashboard'
import './Dashboard.css'

function Dashboard() {
    const [data, setData] = useState(null)
    const [loading, setLoading] = useState(true)
    const [error, setError] = useState(null)
    const [daysBack, setDaysBack] = useState(30)
    const [useLLM, setUseLLM] = useState(true)

    useEffect(() => {
        loadJobData()
    }, [])

    const loadJobData = async () => {
        setLoading(true)
        setError(null)
        try {
            const response = await sendTask('Track my job applications', {
                days_back: daysBack,
                use_llm: useLLM
            })

            if (response.error) {
                setError(response.error)
            } else {
                setData(response)
            }
        } catch (err) {
            setError(err.message || 'Failed to load job data')
        } finally {
            setLoading(false)
        }
    }

    const handleRefresh = () => {
        loadJobData()
    }

    const handleDaysChange = (days) => {
        setDaysBack(days)
        setTimeout(() => {
            loadJobData()
        }, 100)
    }

    if (loading) {
        return (
            <div className="dashboard-container">
                <div className="loading-screen">
                    <div className="loading-spinner-large"></div>
                    <p>Loading your job applications...</p>
                    <p className="loading-subtext">Scanning emails from the last {daysBack} days</p>
                </div>
            </div>
        )
    }

    if (error) {
        return (
            <div className="dashboard-container">
                <div className="error-screen">
                    <div className="error-icon">⚠️</div>
                    <h2>Failed to Load Data</h2>
                    <p>{error}</p>
                    <button onClick={handleRefresh} className="retry-button">
                        Try Again
                    </button>
                </div>
            </div>
        )
    }

    if (!data || !data.companies || data.companies.length === 0) {
        return (
            <div className="dashboard-container">
                <div className="dashboard-header-bar">
                    <h1>💼 Job Application Tracker</h1>
                    <div className="header-actions">
                        <select
                            value={daysBack}
                            onChange={(e) => handleDaysChange(parseInt(e.target.value))}
                            className="days-selector"
                        >
                            <option value={7}>Last 7 days</option>
                            <option value={14}>Last 2 weeks</option>
                            <option value={30}>Last 30 days</option>
                            <option value={60}>Last 60 days</option>
                            <option value={90}>Last 90 days</option>
                        </select>
                        <button onClick={handleRefresh} className="refresh-button">
                            🔄 Refresh
                        </button>
                    </div>
                </div>

                <div className="empty-state">
                    <div className="empty-icon">📭</div>
                    <h2>No Job Applications Found</h2>
                    <p>We couldn't find any job application emails in the last {daysBack} days.</p>
                    <div className="empty-tips">
                        <h3>Tips:</h3>
                        <ul>
                            <li>Try increasing the date range to 60 or 90 days</li>
                            <li>Make sure you're using the email account where you receive job notifications</li>
                            <li>Check that emails from LinkedIn, Indeed, or company recruiting systems are in your inbox</li>
                        </ul>
                    </div>
                </div>
            </div>
        )
    }

    return (
        <div className="dashboard-container">
            <div className="dashboard-header-bar">
                <h1>💼 Job Application Tracker</h1>
                <div className="header-actions">
                    <label className="llm-toggle">
                        <input
                            type="checkbox"
                            checked={useLLM}
                            onChange={(e) => setUseLLM(e.target.checked)}
                        />
                        <span>🤖 AI Enhanced</span>
                    </label>
                    <select
                        value={daysBack}
                        onChange={(e) => handleDaysChange(parseInt(e.target.value))}
                        className="days-selector"
                    >
                        <option value={7}>Last 7 days</option>
                        <option value={14}>Last 2 weeks</option>
                        <option value={30}>Last 30 days</option>
                        <option value={60}>Last 60 days</option>
                        <option value={90}>Last 90 days</option>
                    </select>
                    <button onClick={handleRefresh} className="refresh-button">
                        🔄 Refresh
                    </button>
                </div>
            </div>

            <div className="dashboard-content">
                <JobDashboard data={data} />
            </div>
        </div>
    )
}

export default Dashboard

