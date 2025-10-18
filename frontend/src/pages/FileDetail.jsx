import { useEffect, useState } from 'react'
import { useParams } from 'react-router-dom'
import api from '../services/api'

export default function FileDetail() {
  const { id } = useParams()
  const [file, setFile] = useState(null)
  const [status, setStatus] = useState('')

  const refresh = async () => {
    const { data } = await api.get(`/file/${id}`)
    setFile(data)
  }

  useEffect(() => { refresh() }, [id])

  const run = async (endpoint) => {
    setStatus('Working...')
    try {
      await api.post(`/${endpoint}/${id}`)
      await refresh()
      setStatus('Done')
    } catch {
      setStatus('Failed')
    }
  }

  const exportPdf = () => {
    window.open(`${import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'}/export/pdf/${id}`, '_blank')
  }

  if (!file) return <div>Loading...</div>

  return (
    <div>
      <h2>{file.filename}</h2>
      <button onClick={()=>run('process')}>Process</button>
      <button onClick={()=>run('summarize')}>Summarize</button>
      <button onClick={()=>run('keywords')}>Keywords</button>
      <button onClick={()=>run('analyze')}>Analyze Sentiment</button>
      <button onClick={exportPdf}>Export PDF</button>
      <p>{status}</p>
      <h3>Extracted</h3>
      <pre style={{ whiteSpace: 'pre-wrap' }}>{file.content_extracted}</pre>
      <h3>Summary</h3>
      <pre style={{ whiteSpace: 'pre-wrap' }}>{file.summary}</pre>
      <h3>Keywords</h3>
      <pre style={{ whiteSpace: 'pre-wrap' }}>{(file.keywords||[]).join(', ')}</pre>
      <h3>Sentiment</h3>
      <pre style={{ whiteSpace: 'pre-wrap' }}>{file.sentiment}</pre>
    </div>
  )
}

