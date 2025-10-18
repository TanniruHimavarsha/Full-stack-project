import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import api from '../services/api'

export default function Upload() {
  const [files, setFiles] = useState([])
  const [message, setMessage] = useState('')
  const navigate = useNavigate()

  const submit = async (e) => {
    e.preventDefault()
    const token = localStorage.getItem('token')
    if (!token) return navigate('/login')
    const form = new FormData()
    for (const f of files) form.append('files', f)
    try {
      const { data } = await api.post('/upload', form)
      setMessage(`Uploaded ${data.file_ids.length} file(s)`) 
    } catch (e) {
      setMessage('Upload failed')
    }
  }

  return (
    <div>
      <h2>Upload</h2>
      <form onSubmit={submit}>
        <input type="file" multiple onChange={(e)=>setFiles([...e.target.files])} />
        <button type="submit">Upload</button>
      </form>
      {message && <p>{message}</p>}
    </div>
  )
}

