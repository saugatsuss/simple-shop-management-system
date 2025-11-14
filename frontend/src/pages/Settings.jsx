import React, { useState } from 'react'
import { useAuth } from '../contexts/AuthContext'
import { useNavigate } from 'react-router-dom'

export function Settings() {
  const { user, logout } = useAuth()
  const navigate = useNavigate()
  const [loading, setLoading] = useState(false)

  const handleLogout = async () => {
    setLoading(true)
    await logout()
    navigate('/login')
  }

  return (
    <div className="settings-page">
      <div className="settings-container">
        <h1>Settings</h1>

        <div className="settings-section">
          <h2>User Information</h2>
          <div className="setting-item">
            <label>Username</label>
            <p>{user?.username}</p>
          </div>
          <div className="setting-item">
            <label>Email</label>
            <p>{user?.email}</p>
          </div>
          <div className="setting-item">
            <label>Role</label>
            <p style={{ textTransform: 'capitalize' }}>{user?.role}</p>
          </div>
        </div>

        <div className="settings-section">
          <h2>Account</h2>
          <button
            onClick={handleLogout}
            disabled={loading}
            className="btn-danger"
          >
            {loading ? 'Logging out...' : 'Logout'}
          </button>
        </div>

        <div className="settings-section">
          <h2>API Information</h2>
          <div className="api-info">
            <p>API Base URL: <code>{import.meta.env.VITE_API_URL || 'http://localhost:8000'}</code></p>
            <p>Version: 1.0.0</p>
          </div>
        </div>
      </div>
    </div>
  )
}
