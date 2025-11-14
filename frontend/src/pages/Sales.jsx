import React, { useState, useEffect } from 'react'
import { useAuth } from '../contexts/AuthContext'
import apiClient from '../api/client'
import { PriceCalculator } from '../components/PriceCalculator'

export function Sales() {
  const { user } = useAuth()
  const [products, setProducts] = useState([])
  const [sales, setSales] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    loadData()
  }, [])

  const loadData = async () => {
    try {
      setLoading(true)
      const [productsData, salesData] = await Promise.all([
        apiClient.getProducts(),
        apiClient.getSales()
      ])
      setProducts(productsData)
      setSales(salesData)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="sales-page">
      <div className="page-header">
        <h1>Sales Management</h1>
      </div>

      {error && <div className="error-message">{error}</div>}

      <div className="sales-container">
        <div className="sales-calculator">
          <h2>New Sale</h2>
          <PriceCalculator products={products} />
        </div>

        <div className="sales-history">
          <h2>Recent Sales</h2>
          <div className="sales-list">
            {sales.length === 0 ? (
              <p style={{ color: '#999' }}>No sales yet</p>
            ) : (
              <table>
                <thead>
                  <tr>
                    <th>Date</th>
                    <th>Amount</th>
                    <th>Discount</th>
                    <th>Final</th>
                    <th>Items</th>
                  </tr>
                </thead>
                <tbody>
                  {sales.map(sale => (
                    <tr key={sale.id}>
                      <td>{new Date(sale.created_at).toLocaleDateString()}</td>
                      <td>${sale.total_amount.toFixed(2)}</td>
                      <td>${sale.discount.toFixed(2)}</td>
                      <td>${sale.final_amount.toFixed(2)}</td>
                      <td>{sale.items?.length || 0}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            )}
          </div>
        </div>
      </div>
    </div>
  )
}
