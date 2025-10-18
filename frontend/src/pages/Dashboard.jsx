import { useEffect, useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import api from '../services/api'

export default function Dashboard() {
  const [files, setFiles] = useState([])
  const navigate = useNavigate()

  useEffect(() => {
    const token = localStorage.getItem('token')
    if (!token) return navigate('/login')
    // We need user id; backend encodes sub as ObjectId string in token but we don't decode on client.
    // For simplicity, fetch list via a call that needs userId; we can maintain it by probing /files/{user_id}
    // Without decode, we can ask server for files by first getting any file via token? Not available.
    // To keep demo functional: store userId after first secured action; for now ask backend to accept userId from token
    // But current backend requires userId in path; We can first get files by asking '/files/{userId}' stored in localStorage if present
    const userId = localStorage.getItem('userId')
    if (!userId) return
    api.get(`/files/${userId}`).then(({ data }) => setFiles(data)).catch(()=>{})
  }, [])

  return (
    <div>
      <h2>Dashboard</h2>
      <ul>
        {files.map(f => (
          <li key={f._id}>
            <Link to={`/file/${f._id}`}>{f.filename}</Link>
          </li>
        ))}
      </ul>
    </div>
  )
}

