import { useEffect, useState } from 'react'
import api from '../services/api'

export default function Queries() {
  const [question, setQuestion] = useState('')
  const [history, setHistory] = useState([])

  const load = async () => {
    const userId = localStorage.getItem('userId')
    if (!userId) return
    const { data } = await api.get(`/queries/${userId}`)
    setHistory(data)
  }

  useEffect(() => { load() }, [])

  const ask = async () => {
    const { data } = await api.post('/query', null, { params: { question } })
    await load()
  }

  return (
    <div>
      <h2>Queries</h2>
      <div style={{ display: 'flex', gap: 8 }}>
        <input style={{ flex: 1 }} placeholder="Ask about your files..." value={question} onChange={(e)=>setQuestion(e.target.value)} />
        <button onClick={ask}>Ask</button>
      </div>
      <ul>
        {history.map(q => (
          <li key={q._id}>
            <strong>Q:</strong> {q.query_text}<br/>
            <strong>A:</strong> {q.response_text}
          </li>
        ))}
      </ul>
    </div>
  )
}

