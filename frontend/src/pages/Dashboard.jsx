import React, { useState, useEffect } from 'react'
import { useAuth } from '../contexts/AuthContext'
import apiClient from '../api/client'
import { SalesChart } from '../components/SalesChart'

export function Dashboard() {
  const { user } = useAuth()
  const [stats, setStats] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    loadStats()
  }, [])

  const loadStats = async () => {
    try {
      setLoading(true)
      const today = new Date()
      const dailyStats = await apiClient.getDailyStats(today.toISOString())
      const monthlyStats = await apiClient.getMonthlyStats(today.getFullYear(), today.getMonth() + 1)
      
      setStats({
        daily: dailyStats,
        monthly: monthlyStats
      })
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="dashboard-page">
      <div className="dashboard-header">
        <h1>Dashboard</h1>
        <p>Welcome back, {user?.username || 'User'}!</p>
      </div>

      <div className="stats-grid">
        <div className="stat-card">
          <h3>Today's Revenue</h3>
          <p className="stat-value">
            ${stats?.daily?.final_revenue?.toFixed(2) || '0.00'}
          </p>
          <p className="stat-label">{stats?.daily?.transaction_count || 0} transactions</p>
        </div>

        <div className="stat-card">
          <h3>Monthly Revenue</h3>
          <p className="stat-value">
            ${stats?.monthly?.final_revenue?.toFixed(2) || '0.00'}
          </p>
          <p className="stat-label">{stats?.monthly?.transaction_count || 0} transactions</p>
        </div>

        <div className="stat-card">
          <h3>Your Role</h3>
          <p className="stat-value" style={{ textTransform: 'capitalize' }}>
            {user?.role || 'N/A'}
          </p>
          <p className="stat-label">Access Level</p>
        </div>

        <div className="stat-card">
          <h3>Quick Actions</h3>
          <div className="quick-actions">
            <a href="/sales" className="quick-link">New Sale</a>
            <a href="/inventory" className="quick-link">View Inventory</a>
          </div>
        </div>
      </div>

      {error && <div className="error-message">{error}</div>}

      <SalesChart 
        data={[
          { date: 'Today', revenue: stats?.daily?.final_revenue || 0, discount: stats?.daily?.total_discount || 0 }
        ]}
        title="Today's Performance"
      />
    </div>
  )
}
