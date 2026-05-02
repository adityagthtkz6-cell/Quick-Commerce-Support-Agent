import { useState, useRef, useEffect } from 'react'
import {
  Send, Zap, ShoppingCart, Package, RotateCcw, Tag,
  User, MessageCircle, ChevronDown, Loader2, X, Info,
  PhoneCall, Clock, CheckCircle2, AlertCircle
} from 'lucide-react'
import { clsx } from 'clsx'

const QUICK_REPLIES = [
  { label: 'Track my order', text: 'Track my order ORD-1002', icon: Package },
  { label: 'Cancel an order', text: 'I want to cancel order ORD-1004', icon: X },
  { label: 'Refund status', text: 'What is the refund status for order ORD-1003?', icon: RotateCcw },
  { label: 'Check promo code', text: 'Is promo code SAVE20 valid for a ₹250 order?', icon: Tag },
  { label: 'My account info', text: 'Show my account details for USR-001', icon: User },
  { label: 'Product availability', text: 'Is Amul Milk 1L available?', icon: ShoppingCart },
]

const SAMPLE_ORDERS = [
  { id: 'ORD-1001', status: 'delivered', color: 'green' },
  { id: 'ORD-1002', status: 'out for delivery', color: 'orange' },
  { id: 'ORD-1003', status: 'cancelled', color: 'red' },
  { id: 'ORD-1004', status: 'processing', color: 'blue' },
]

function StatusBadge({ status, color }) {
  const colors = {
    green: 'bg-green-100 text-green-700',
    orange: 'bg-orange-100 text-orange-700',
    red: 'bg-red-100 text-red-700',
    blue: 'bg-blue-100 text-blue-700',
  }
  return (
    <span className={clsx('text-xs px-2 py-0.5 rounded-full font-medium', colors[color])}>
      {status}
    </span>
  )
}

function TypingIndicator() {
  return (
    <div className="flex items-end gap-2 mb-4">
      <div className="w-8 h-8 rounded-full bg-gradient-to-br from-orange-400 to-orange-600 flex items-center justify-center text-white text-xs font-bold flex-shrink-0">
        Z
      </div>
      <div className="bg-white border border-gray-100 rounded-2xl rounded-bl-none px-4 py-3 shadow-sm">
        <div className="flex gap-1 items-center h-5">
          <div className="w-2 h-2 bg-orange-400 rounded-full animate-bounce" style={{ animationDelay: '0ms' }} />
          <div className="w-2 h-2 bg-orange-400 rounded-full animate-bounce" style={{ animationDelay: '150ms' }} />
          <div className="w-2 h-2 bg-orange-400 rounded-full animate-bounce" style={{ animationDelay: '300ms' }} />
        </div>
      </div>
    </div>
  )
}

function MessageBubble({ message }) {
  const isUser = message.role === 'user'

  const formatContent = (text) => {
    const lines = text.split('\n')
    return lines.map((line, i) => {
      if (line.startsWith('- ') || line.startsWith('• ')) {
        return (
          <div key={i} className="flex gap-2 my-0.5">
            <span className="text-orange-500 flex-shrink-0">•</span>
            <span>{line.slice(2)}</span>
          </div>
        )
      }
      if (line.trim() === '') return <div key={i} className="h-2" />
      return <div key={i}>{line}</div>
    })
  }

  return (
    <div className={clsx('flex items-end gap-2 mb-4', isUser && 'flex-row-reverse')}>
      {!isUser && (
        <div className="w-8 h-8 rounded-full bg-gradient-to-br from-orange-400 to-orange-600 flex items-center justify-center text-white text-xs font-bold flex-shrink-0">
          Z
        </div>
      )}
      {isUser && (
        <div className="w-8 h-8 rounded-full bg-gray-200 flex items-center justify-center text-gray-600 text-xs font-bold flex-shrink-0">
          You
        </div>
      )}
      <div
        className={clsx(
          'max-w-[75%] px-4 py-3 rounded-2xl text-sm leading-relaxed shadow-sm',
          isUser
            ? 'bg-gradient-to-br from-orange-500 to-orange-600 text-white rounded-br-none'
            : 'bg-white border border-gray-100 text-gray-800 rounded-bl-none'
        )}
      >
        {formatContent(message.content)}
        <div className={clsx('text-xs mt-1.5', isUser ? 'text-orange-100' : 'text-gray-400')}>
          {new Date(message.timestamp).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
        </div>
      </div>
    </div>
  )
}

function Sidebar({ onQuickReply }) {
  return (
    <aside className="w-64 bg-white border-r border-gray-100 flex flex-col">
      <div className="p-4 border-b border-gray-100">
        <h2 className="text-xs font-semibold text-gray-500 uppercase tracking-wider mb-3">Quick Actions</h2>
        <div className="space-y-1.5">
          {QUICK_REPLIES.map((qr) => {
            const Icon = qr.icon
            return (
              <button
                key={qr.label}
                onClick={() => onQuickReply(qr.text)}
                className="w-full flex items-center gap-2.5 text-left px-3 py-2 rounded-lg text-sm text-gray-700 hover:bg-orange-50 hover:text-orange-700 transition-colors group"
              >
                <Icon className="w-4 h-4 text-gray-400 group-hover:text-orange-500 flex-shrink-0" />
                {qr.label}
              </button>
            )
          })}
        </div>
      </div>

      <div className="p-4 border-b border-gray-100">
        <h2 className="text-xs font-semibold text-gray-500 uppercase tracking-wider mb-3">Sample Orders</h2>
        <div className="space-y-2">
          {SAMPLE_ORDERS.map((o) => (
            <button
              key={o.id}
              onClick={() => onQuickReply(`Track my order ${o.id}`)}
              className="w-full flex items-center justify-between px-3 py-2 rounded-lg bg-gray-50 hover:bg-orange-50 transition-colors text-sm"
            >
              <span className="font-medium text-gray-700">{o.id}</span>
              <StatusBadge status={o.status} color={o.color} />
            </button>
          ))}
        </div>
      </div>

      <div className="p-4 mt-auto">
        <div className="bg-orange-50 rounded-xl p-3 border border-orange-100">
          <div className="flex items-center gap-2 mb-1.5">
            <Clock className="w-4 h-4 text-orange-500" />
            <span className="text-xs font-semibold text-orange-700">Support Hours</span>
          </div>
          <p className="text-xs text-orange-600">Mon–Sat: 9 AM – 9 PM IST</p>
          <div className="flex items-center gap-1.5 mt-2">
            <div className="w-2 h-2 bg-green-400 rounded-full" />
            <span className="text-xs text-gray-600">AI agent available 24/7</span>
          </div>
        </div>
      </div>
    </aside>
  )
}

const WELCOME_MESSAGE = {
  role: 'assistant',
  content: `Hi there! 👋 I'm Zara, your ZipCart support assistant.

I can help you with:
- 📦 Order tracking & delivery status
- ❌ Cancellations & refunds
- 🛒 Product availability & pricing
- 🏷️ Promo codes & discounts
- 👤 Account & loyalty points
- 🎫 Raising support tickets

How can I help you today? You can also use the quick actions on the left to get started!`,
  timestamp: new Date().toISOString(),
}

export default function App() {
  const [messages, setMessages] = useState([WELCOME_MESSAGE])
  const [input, setInput] = useState('')
  const [isLoading, setIsLoading] = useState(false)
  const [error, setError] = useState(null)
  const [showInfo, setShowInfo] = useState(false)
  const messagesEndRef = useRef(null)
  const inputRef = useRef(null)

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages, isLoading])

  const sendMessage = async (text) => {
    const content = text || input.trim()
    if (!content || isLoading) return

    setInput('')
    setError(null)

    const userMessage = { role: 'user', content, timestamp: new Date().toISOString() }
    const updatedMessages = [...messages, userMessage]
    setMessages(updatedMessages)
    setIsLoading(true)

    try {
      const apiMessages = updatedMessages
        .filter(m => m.role !== 'assistant' || m !== WELCOME_MESSAGE)
        .map(m => ({ role: m.role === 'assistant' ? 'assistant' : 'user', content: m.content }))

      const res = await fetch('/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ messages: apiMessages }),
      })

      if (!res.ok) {
        const err = await res.json()
        throw new Error(err.detail || 'Something went wrong')
      }

      const data = await res.json()
      setMessages(prev => [
        ...prev,
        { role: 'assistant', content: data.reply, timestamp: new Date().toISOString() },
      ])
    } catch (err) {
      setError(err.message)
    } finally {
      setIsLoading(false)
      setTimeout(() => inputRef.current?.focus(), 100)
    }
  }

  const handleKeyDown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      sendMessage()
    }
  }

  const clearChat = () => {
    setMessages([WELCOME_MESSAGE])
    setError(null)
  }

  return (
    <div className="h-screen flex flex-col bg-gray-50">
      <header className="bg-white border-b border-gray-100 shadow-sm z-10">
        <div className="flex items-center justify-between px-6 py-3">
          <div className="flex items-center gap-3">
            <div className="bg-gradient-to-br from-orange-400 to-orange-600 p-2 rounded-xl">
              <Zap className="w-5 h-5 text-white" />
            </div>
            <div>
              <h1 className="font-bold text-gray-900 text-lg leading-tight">ZipCart Support</h1>
              <div className="flex items-center gap-1.5">
                <div className="w-2 h-2 bg-green-400 rounded-full animate-pulse" />
                <span className="text-xs text-gray-500">Zara is online</span>
              </div>
            </div>
          </div>
          <div className="flex items-center gap-2">
            <button
              onClick={() => setShowInfo(!showInfo)}
              className="p-2 rounded-lg hover:bg-gray-100 text-gray-500 hover:text-gray-700 transition-colors"
              title="Info"
            >
              <Info className="w-5 h-5" />
            </button>
            <button
              onClick={clearChat}
              className="p-2 rounded-lg hover:bg-gray-100 text-gray-500 hover:text-gray-700 transition-colors"
              title="Clear chat"
            >
              <RotateCcw className="w-4 h-4" />
            </button>
          </div>
        </div>

        {showInfo && (
          <div className="border-t border-gray-100 bg-orange-50 px-6 py-3 text-sm text-gray-700">
            <p className="font-semibold text-orange-700 mb-1">Demo Data Available</p>
            <div className="grid grid-cols-2 gap-x-8 gap-y-0.5 text-xs text-gray-600">
              <span>Users: USR-001, USR-002, USR-003</span>
              <span>Promos: FIRST10, SAVE20, GOLD15</span>
              <span>Orders: ORD-1001 to ORD-1005</span>
              <span>Products: Amul Milk, Maggi, Lay's, etc.</span>
            </div>
          </div>
        )}
      </header>

      <div className="flex flex-1 overflow-hidden">
        <Sidebar onQuickReply={(text) => sendMessage(text)} />

        <main className="flex-1 flex flex-col overflow-hidden">
          <div className="flex-1 overflow-y-auto scrollbar-thin px-6 py-4">
            {messages.map((msg, i) => (
              <MessageBubble key={i} message={msg} />
            ))}
            {isLoading && <TypingIndicator />}
            {error && (
              <div className="flex items-center gap-2 bg-red-50 border border-red-200 text-red-700 rounded-xl px-4 py-3 text-sm mb-4">
                <AlertCircle className="w-4 h-4 flex-shrink-0" />
                <span>{error}</span>
                <button onClick={() => setError(null)} className="ml-auto">
                  <X className="w-4 h-4" />
                </button>
              </div>
            )}
            <div ref={messagesEndRef} />
          </div>

          <div className="border-t border-gray-100 bg-white px-4 py-3">
            <div className="flex items-end gap-3 bg-gray-50 rounded-2xl border border-gray-200 px-4 py-3 focus-within:border-orange-400 focus-within:ring-2 focus-within:ring-orange-100 transition-all">
              <textarea
                ref={inputRef}
                value={input}
                onChange={(e) => setInput(e.target.value)}
                onKeyDown={handleKeyDown}
                placeholder="Type your message... (Enter to send)"
                rows={1}
                className="flex-1 bg-transparent text-sm text-gray-800 placeholder-gray-400 resize-none outline-none max-h-32 scrollbar-thin"
                style={{ minHeight: '24px' }}
                disabled={isLoading}
              />
              <button
                onClick={() => sendMessage()}
                disabled={!input.trim() || isLoading}
                className={clsx(
                  'flex-shrink-0 p-2 rounded-xl transition-all',
                  input.trim() && !isLoading
                    ? 'bg-orange-500 hover:bg-orange-600 text-white shadow-sm'
                    : 'bg-gray-200 text-gray-400 cursor-not-allowed'
                )}
              >
                {isLoading ? (
                  <Loader2 className="w-4 h-4 animate-spin" />
                ) : (
                  <Send className="w-4 h-4" />
                )}
              </button>
            </div>
            <p className="text-center text-xs text-gray-400 mt-2">
              Powered by GPT-4o · ZipCart AI Support
            </p>
          </div>
        </main>
      </div>
    </div>
  )
}
