import { format } from 'date-fns'
import './Message.css'

function Message({ message }) {
  const formatContent = (content) => {
    // Simple markdown-like formatting
    return content.split('\n').map((line, index) => {
      // Bold text
      if (line.includes('**')) {
        const parts = line.split('**')
        return (
          <p key={index}>
            {parts.map((part, i) => 
              i % 2 === 1 ? <strong key={i}>{part}</strong> : part
            )}
          </p>
        )
      }
      
      // Bullet points
      if (line.trim().startsWith('•') || line.trim().startsWith('-')) {
        return <li key={index}>{line.substring(line.indexOf(' ') + 1)}</li>
      }
      
      // Regular line
      return line.trim() ? <p key={index}>{line}</p> : <br key={index} />
    })
  }

  return (
    <div className={`message ${message.type}`}>
      <div className="message-avatar">
        {message.type === 'user' ? '👤' : '🤖'}
      </div>
      <div className="message-content">
        <div className="message-text">
          {formatContent(message.content)}
        </div>
        <div className="message-timestamp">
          {format(new Date(message.timestamp), 'HH:mm')}
        </div>
      </div>
    </div>
  )
}

export default Message

