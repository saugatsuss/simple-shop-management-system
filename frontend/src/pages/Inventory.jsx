import React, { useState, useEffect } from 'react'
import { useAuth } from '../contexts/AuthContext'
import apiClient from '../api/client'
import { InventoryTable } from '../components/InventoryTable'

export function Inventory() {
  const { user } = useAuth()
  const [products, setProducts] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    loadProducts()
  }, [])

  const loadProducts = async () => {
    try {
      setLoading(true)
      const data = await apiClient.getProducts()
      setProducts(data)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  const handleEdit = (product) => {
    alert(`Edit feature coming soon for: ${product.name}`)
  }

  const handleDelete = async (productId) => {
    if (!window.confirm('Are you sure you want to delete this product?')) return
    
    try {
      await apiClient.deleteProduct(productId)
      setProducts(products.filter(p => p.id !== productId))
    } catch (err) {
      setError(err.message)
    }
  }

  return (
    <div className="inventory-page">
      <div className="page-header">
        <h1>Inventory Management</h1>
        {user?.role !== 'cashier' && (
          <a href="/products/new" className="btn-primary">+ Add Product</a>
        )}
      </div>

      {error && <div className="error-message">{error}</div>}

      <InventoryTable
        products={products}
        onEdit={handleEdit}
        onDelete={handleDelete}
        onRefresh={loadProducts}
        isLoading={loading}
      />
    </div>
  )
}
