import { useState, useRef, useEffect } from 'react'
import { sendTask } from '../services/api'
import Message from './Message'
import QuickActions from './QuickActions'
import JobDashboard from './JobDashboard'
import './ChatInterface.css'

function ChatInterface() {
  const [messages, setMessages] = useState([
    {
      id: 1,
      type: 'assistant',
      content: 'Hello! I\'m your **Job Application Tracker**. I can help you:\n\n💼 **Track job applications** from your emails\n📞 **Find interview requests** and important updates\n✅ **Organize by company** with status tracking\n📊 **See your progress** (Applied → Interview → Offer)\n\nJust click "Track job applications" to get started!',
      timestamp: new Date()
    }
  ])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const messagesEndRef = useRef(null)

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }

  useEffect(() => {
    scrollToBottom()
  }, [messages])

  const handleSend = async (message = null) => {
    const taskMessage = message || input
    if (!taskMessage.trim() || loading) return

    // Add user message
    const userMessage = {
      id: Date.now(),
      type: 'user',
      content: taskMessage,
      timestamp: new Date()
    }
    setMessages(prev => [...prev, userMessage])
    setInput('')
    setLoading(true)

    try {
      // Send task to backend
      const response = await sendTask(taskMessage)

      // Create assistant response
      let assistantContent = ''

      console.log('Backend response:', response) // Debug log

      if (response.error) {
        assistantContent = `❌ Error: ${response.error}`
      } else if (response.companies !== undefined) {
        // Job tracking response
        assistantContent = formatJobTracking(response)
      } else if (response.summary) {
        // Daily summary response
        assistantContent = formatDailySummary(response)
      } else if (response.events !== undefined) {
        // Calendar response
        assistantContent = formatCalendarResponse(response)
      } else if (response.emails !== undefined) {
        // Email response
        assistantContent = formatEmailResponse(response)
      } else if (response.draft) {
        // Draft response
        assistantContent = `📝 Draft Reply:\n\n${response.draft}`
      } else {
        // Fallback: show raw data
        assistantContent = '```json\n' + JSON.stringify(response, null, 2) + '\n```'
      }

      const assistantMessage = {
        id: Date.now() + 1,
        type: 'assistant',
        content: assistantContent,
        data: response,
        timestamp: new Date()
      }

      setMessages(prev => [...prev, assistantMessage])
    } catch (error) {
      const errorMessage = {
        id: Date.now() + 1,
        type: 'assistant',
        content: `❌ Failed to process request: ${error.message}`,
        timestamp: new Date()
      }
      setMessages(prev => [...prev, errorMessage])
    } finally {
      setLoading(false)
    }
  }

  const formatDailySummary = (data) => {
    let content = '📊 **Daily Summary**\n\n'

    if (data.summary) {
      content += data.summary + '\n\n'
    }

    if (data.calendar?.events?.length > 0) {
      content += `📅 **${data.calendar.count} Calendar Events**\n`
    } else {
      content += '📅 No calendar events today\n'
    }

    if (data.emails?.emails?.length > 0) {
      content += `📧 **${data.emails.count} Unread Emails**\n`
    } else {
      content += '📧 No unread emails\n'
    }

    return content
  }

  const formatCalendarResponse = (data) => {
    if (!data.events || !Array.isArray(data.events) || data.events.length === 0) {
      return '📅 No events found for the specified period.'
    }

    const count = data.count || data.events.length
    let content = `📅 **Found ${count} event${count !== 1 ? 's' : ''}**\n\n`

    data.events.forEach((event, index) => {
      content += `${index + 1}. **${event.summary || 'No Title'}**\n`
      content += `   🕐 ${event.start || 'Time not set'}\n`
      if (event.location && event.location !== 'No location') {
        content += `   📍 ${event.location}\n`
      }
      content += '\n'
    })

    return content
  }

  const formatEmailResponse = (data) => {
    if (!data.emails || !Array.isArray(data.emails) || data.emails.length === 0) {
      return '📧 No emails found.'
    }

    const count = data.count || data.emails.length
    let content = `📧 **Found ${count} email${count !== 1 ? 's' : ''}**\n\n`

    data.emails.forEach((email, index) => {
      content += `${index + 1}. **${email.subject || 'No Subject'}**\n`
      content += `   From: ${email.from || 'Unknown'}\n`
      const snippet = email.snippet || email.body || ''
      content += `   ${snippet.substring(0, 100)}...\n\n`
    })

    return content
  }

  const formatJobTracking = (data) => {
    if (!data.companies || data.companies.length === 0) {
      return '💼 No job applications found in the last month.\n\nMake sure you\'re searching emails from job boards like LinkedIn, Indeed, or company recruiting systems.'
    }

    const { total_applications, companies, summary } = data

    let content = `💼 **Job Application Tracker**\n\n`
    content += `📊 **Summary**: Found ${total_applications} application${total_applications !== 1 ? 's' : ''} across ${companies.length} compan${companies.length !== 1 ? 'ies' : 'y'}\n\n`

    // Status breakdown
    if (summary) {
      content += `**Status Breakdown:**\n`
      if (summary.offer > 0) content += `   🎉 Offers: ${summary.offer}\n`
      if (summary.interview > 0) content += `   📞 Interviews: ${summary.interview}\n`
      if (summary.assessment > 0) content += `   📝 Assessments: ${summary.assessment}\n`
      if (summary.applied > 0) content += `   ✅ Applied: ${summary.applied}\n`
      if (summary.rejected > 0) content += `   ❌ Rejected: ${summary.rejected}\n`
      content += '\n'
    }

    content += `**Companies:**\n\n`

    companies.forEach((company, index) => {
      const statusEmoji = {
        'offer': '🎉',
        'interview': '📞',
        'assessment': '📝',
        'applied': '✅',
        'rejected': '❌'
      }

      content += `${index + 1}. **${company.name}**\n`
      content += `   Status: ${statusEmoji[company.status] || '📧'} ${company.status.toUpperCase()}\n`
      content += `   Emails: ${company.emails.length}\n`
      content += `   Last Update: ${company.last_update}\n`
      if (company.has_interview) {
        content += `   🔔 Interview scheduled!\n`
      }
      content += '\n'
    })

    return content
  }

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      handleSend()
    }
  }

  return (
    <div className="chat-interface">
      <div className="chat-container">
        <div className="messages-container">
          {messages.map((message) => (
            <div key={message.id}>
              {message.data?.companies ? (
                <div className="message assistant">
                  <div className="message-avatar">🤖</div>
                  <div className="message-content dashboard-message">
                    <JobDashboard data={message.data} />
                  </div>
                </div>
              ) : (
                <Message message={message} />
              )}
            </div>
          ))}
          {loading && (
            <div className="message assistant">
              <div className="message-content">
                <div className="typing-indicator">
                  <span></span>
                  <span></span>
                  <span></span>
                </div>
              </div>
            </div>
          )}
          <div ref={messagesEndRef} />
        </div>

        <QuickActions onAction={handleSend} disabled={loading} />

        <div className="input-container">
          <textarea
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyPress={handleKeyPress}
            placeholder="Track job applications, find interviews, or ask anything..."
            disabled={loading}
            rows="1"
          />
          <button
            onClick={() => handleSend()}
            disabled={!input.trim() || loading}
            className="send-button"
          >
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <line x1="22" y1="2" x2="11" y2="13"></line>
              <polygon points="22 2 15 22 11 13 2 9 22 2"></polygon>
            </svg>
          </button>
        </div>
      </div>
    </div>
  )
}

export default ChatInterface

