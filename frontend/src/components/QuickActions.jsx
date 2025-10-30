import './QuickActions.css'

function QuickActions({ onAction, disabled }) {
  const actions = [
    { label: '💼 Track job applications', value: 'Track my job applications' },
    { label: '📞 Find interviews', value: 'Show my interview emails' },
    { label: '📊 Summarize my day', value: 'Summarize my day' },
    { label: '📅 Today\'s events', value: 'Show my calendar for today' },
  ]

  return (
    <div className="quick-actions">
      {actions.map((action, index) => (
        <button
          key={index}
          className="quick-action-button"
          onClick={() => onAction(action.value)}
          disabled={disabled}
        >
          {action.label}
        </button>
      ))}
    </div>
  )
}

export default QuickActions

