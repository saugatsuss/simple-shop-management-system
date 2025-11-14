import React, { useState, useEffect } from 'react'
import { Trash2, Edit2 } from 'lucide-react'

export function InventoryTable({ products, onEdit, onDelete, onRefresh, isLoading }) {
  const [searchTerm, setSearchTerm] = useState('')
  const [sortBy, setSortBy] = useState('name')

  const filtered = products.filter(p =>
    p.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
    p.sku.toLowerCase().includes(searchTerm.toLowerCase())
  )

  const sorted = [...filtered].sort((a, b) => {
    if (sortBy === 'name') return a.name.localeCompare(b.name)
    if (sortBy === 'price') return a.price - b.price
    if (sortBy === 'quantity') return a.quantity - b.quantity
    return 0
  })

  return (
    <div className="inventory-table-container">
      <div className="table-controls">
        <input
          type="text"
          placeholder="Search by name or SKU..."
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
          className="search-input"
        />
        <select
          value={sortBy}
          onChange={(e) => setSortBy(e.target.value)}
          className="sort-select"
        >
          <option value="name">Sort by Name</option>
          <option value="price">Sort by Price</option>
          <option value="quantity">Sort by Quantity</option>
        </select>
        <button onClick={onRefresh} disabled={isLoading} className="btn-primary">
          {isLoading ? 'Loading...' : 'Refresh'}
        </button>
      </div>

      <div className="table-wrapper">
        <table className="inventory-table">
          <thead>
            <tr>
              <th>SKU</th>
              <th>Product Name</th>
              <th>Category</th>
              <th>Price</th>
              <th>Quantity</th>
              <th>Stock Status</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            {sorted.map(product => (
              <tr key={product.id} className={product.quantity === 0 ? 'out-of-stock' : ''}>
                <td>{product.sku}</td>
                <td>{product.name}</td>
                <td>{product.category || '-'}</td>
                <td>${product.price.toFixed(2)}</td>
                <td>{product.quantity}</td>
                <td>
                  <span className={`badge ${product.quantity === 0 ? 'danger' : product.quantity < 10 ? 'warning' : 'success'}`}>
                    {product.quantity === 0 ? 'Out of Stock' : product.quantity < 10 ? 'Low Stock' : 'In Stock'}
                  </span>
                </td>
                <td>
                  <button onClick={() => onEdit(product)} className="btn-icon" title="Edit">
                    <Edit2 size={16} />
                  </button>
                  <button onClick={() => onDelete(product.id)} className="btn-icon danger" title="Delete">
                    <Trash2 size={16} />
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
        {sorted.length === 0 && (
          <p style={{ textAlign: 'center', padding: '20px', color: '#999' }}>No products found</p>
        )}
      </div>
    </div>
  )
}
