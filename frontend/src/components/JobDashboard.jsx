import { useState, useEffect } from 'react'
import axios from 'axios'
import './JobDashboard.css'

function JobDashboard({ data }) {
    const [feedbackSubmitted, setFeedbackSubmitted] = useState([])
    const [expandedCompany, setExpandedCompany] = useState(null)

    if (!data || !data.companies) {
        return null
    }

    const { total_applications, companies, summary, raw_emails } = data

    const toggleExpanded = (companyName) => {
        setExpandedCompany(expandedCompany === companyName ? null : companyName)
    }

    const getCompanyEmails = (companyName) => {
        return raw_emails?.filter(e => e.company === companyName) || []
    }

    const openInGmail = (emailId) => {
        window.open(`https://mail.google.com/mail/u/0/#all/${emailId}`, '_blank')
    }

    const submitFeedback = async (company, isCorrect) => {
        console.log('Submitting feedback for:', company.name, 'Correct:', isCorrect)

        try {
            // Find emails for this company
            const companyEmails = raw_emails?.filter(e => e.company === company.name) || []

            console.log('Found emails:', companyEmails.length)

            for (const email of companyEmails) {
                const response = await axios.post('http://localhost:8000/api/feedback', {
                    email_id: email.id,
                    company: company.name,
                    status: company.status,
                    is_correct: isCorrect
                })
                console.log('Feedback response:', response.data)
            }

            setFeedbackSubmitted([...feedbackSubmitted, company.name])
            console.log('Feedback submitted successfully')
        } catch (error) {
            console.error('Failed to submit feedback:', error)
            alert('Failed to submit feedback. Check console for details.')
        }
    }

    // Calculate flow
    const flow = {
        applied: summary?.applied || 0,
        assessment: summary?.assessment || 0,
        interview: summary?.interview || 0,
        offer: summary?.offer || 0,
        rejected: summary?.rejected || 0
    }

    // Calculate totals for flow
    const totalActive = flow.applied + flow.assessment + flow.interview
    const totalCompleted = flow.offer + flow.rejected

    return (
        <div className="job-dashboard">
            {/* Header Stats */}
            <div className="dashboard-header">
                <div className="stat-card total">
                    <div className="stat-number">{total_applications}</div>
                    <div className="stat-label">Total Applications</div>
                </div>
                <div className="stat-card companies">
                    <div className="stat-number">{companies.length}</div>
                    <div className="stat-label">Companies</div>
                </div>
                <div className="stat-card active">
                    <div className="stat-number">{totalActive}</div>
                    <div className="stat-label">In Progress</div>
                </div>
                <div className="stat-card completed">
                    <div className="stat-number">{totalCompleted}</div>
                    <div className="stat-label">Completed</div>
                </div>
            </div>

            {/* Sankey-style Flow Diagram */}
            <div className="flow-diagram">
                <h3>Application Pipeline</h3>
                <div className="flow-container">
                    {/* Stage 1: Applied */}
                    <div className="flow-stage">
                        <div className="stage-header">
                            <span className="stage-icon">📝</span>
                            <span className="stage-name">Applied</span>
                        </div>
                        <div className={`stage-bar applied ${flow.applied > 0 ? 'has-data' : ''}`}>
                            <span className="stage-count">{flow.applied}</span>
                        </div>
                    </div>

                    <div className="flow-arrow">→</div>

                    {/* Stage 2: Assessment */}
                    <div className="flow-stage">
                        <div className="stage-header">
                            <span className="stage-icon">📋</span>
                            <span className="stage-name">Assessment</span>
                        </div>
                        <div className={`stage-bar assessment ${flow.assessment > 0 ? 'has-data' : ''}`}>
                            <span className="stage-count">{flow.assessment}</span>
                        </div>
                    </div>

                    <div className="flow-arrow">→</div>

                    {/* Stage 3: Interview */}
                    <div className="flow-stage">
                        <div className="stage-header">
                            <span className="stage-icon">📞</span>
                            <span className="stage-name">Interview</span>
                        </div>
                        <div className={`stage-bar interview ${flow.interview > 0 ? 'has-data' : ''}`}>
                            <span className="stage-count">{flow.interview}</span>
                        </div>
                    </div>

                    <div className="flow-arrow">→</div>

                    {/* Stage 4: Outcomes */}
                    <div className="flow-outcomes">
                        <div className="flow-stage outcome">
                            <div className="stage-header">
                                <span className="stage-icon">🎉</span>
                                <span className="stage-name">Offer</span>
                            </div>
                            <div className={`stage-bar offer ${flow.offer > 0 ? 'has-data' : ''}`}>
                                <span className="stage-count">{flow.offer}</span>
                            </div>
                        </div>

                        <div className="flow-stage outcome">
                            <div className="stage-header">
                                <span className="stage-icon">❌</span>
                                <span className="stage-name">Rejected</span>
                            </div>
                            <div className={`stage-bar rejected ${flow.rejected > 0 ? 'has-data' : ''}`}>
                                <span className="stage-count">{flow.rejected}</span>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            {/* Company List */}
            <div className="company-list">
                <h3>Companies ({companies.length})</h3>
                <div className="company-grid">
                    {companies.map((company, index) => {
                        const statusConfig = {
                            'offer': { color: '#10b981', icon: '🎉', label: 'Offer' },
                            'interview': { color: '#3b82f6', icon: '📞', label: 'Interview' },
                            'assessment': { color: '#8b5cf6', icon: '📋', label: 'Assessment' },
                            'applied': { color: '#6b7280', icon: '📝', label: 'Applied' },
                            'rejected': { color: '#ef4444', icon: '❌', label: 'Rejected' }
                        }

                        const config = statusConfig[company.status] || statusConfig['applied']

                        return (
                            <div
                                key={index}
                                className="company-card"
                                style={{ borderLeftColor: config.color }}
                            >
                                <div className="company-header">
                                    <h4>{company.name}</h4>
                                    <span
                                        className="company-status"
                                        style={{ backgroundColor: config.color }}
                                    >
                                        {config.icon} {config.label}
                                    </span>
                                </div>
                                <div className="company-details">
                                    <span className="detail">
                                        📧 {company.emails.length} email{company.emails.length !== 1 ? 's' : ''}
                                    </span>
                                    <span className="detail">
                                        📅 {new Date(company.last_update).toLocaleDateString()}
                                    </span>
                                    <button
                                        className="view-emails-btn"
                                        onClick={() => toggleExpanded(company.name)}
                                    >
                                        {expandedCompany === company.name ? '▼ Hide' : '▶ View Emails'}
                                    </button>
                                </div>

                                {/* Email Details (Expandable) */}
                                {expandedCompany === company.name && (
                                    <div className="email-list">
                                        {getCompanyEmails(company.name).map((email, idx) => (
                                            <div key={idx} className="email-item">
                                                <div className="email-header">
                                                    <strong>{email.subject || 'No Subject'}</strong>
                                                    <button
                                                        className="gmail-link"
                                                        onClick={() => openInGmail(email.id)}
                                                        title="Open in Gmail"
                                                    >
                                                        📬 Open in Gmail
                                                    </button>
                                                </div>
                                                <div className="email-meta">
                                                    <span>From: {email.from}</span>
                                                    <span>Date: {email.date}</span>
                                                </div>
                                                <div className="email-snippet">
                                                    {email.snippet || email.body?.substring(0, 200) || 'No preview available'}
                                                </div>
                                                <div className="email-detection">
                                                    <span className="detected-label">Detected as:</span>
                                                    <span className="detected-company">{email.company}</span>
                                                    <span className="detected-status">({email.category})</span>
                                                </div>
                                            </div>
                                        ))}
                                    </div>
                                )}

                                {company.has_interview && (
                                    <div className="interview-badge">
                                        🔔 Interview Scheduled
                                    </div>
                                )}

                                {/* Feedback Buttons */}
                                {!feedbackSubmitted.includes(company.name) ? (
                                    <div className="feedback-buttons">
                                        <button
                                            onClick={() => submitFeedback(company, true)}
                                            className="feedback-btn correct"
                                            title="This is correct"
                                        >
                                            ✓ Correct
                                        </button>
                                        <button
                                            onClick={() => submitFeedback(company, false)}
                                            className="feedback-btn incorrect"
                                            title="This is incorrect"
                                        >
                                            ✗ Wrong
                                        </button>
                                    </div>
                                ) : (
                                    <div className="feedback-submitted">
                                        ✓ Feedback submitted
                                    </div>
                                )}
                            </div>
                        )
                    })}
                </div>
            </div>
        </div>
    )
}

export default JobDashboard

