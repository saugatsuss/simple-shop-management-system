import React, { useState } from 'react'

export function PriceCalculator({ products }) {
  const [items, setItems] = useState([])
  const [discount, setDiscount] = useState(0)

  const addItem = (product) => {
    setItems([...items, { ...product, quantity: 1 }])
  }

  const removeItem = (index) => {
    setItems(items.filter((_, i) => i !== index))
  }

  const updateQuantity = (index, quantity) => {
    if (quantity > 0) {
      const newItems = [...items]
      newItems[index].quantity = quantity
      setItems(newItems)
    }
  }

  const calculateSubtotal = () => {
    return items.reduce((sum, item) => sum + (item.price * item.quantity), 0)
  }

  const subtotal = calculateSubtotal()
  const finalTotal = Math.max(0, subtotal - discount)

  return (
    <div className="calculator">
      <h3>Cart Calculator</h3>
      
      <div className="cart-items">
        {items.length === 0 ? (
          <p style={{ color: '#999' }}>No items added</p>
        ) : (
          <table>
            <thead>
              <tr>
                <th>Product</th>
                <th>Price</th>
                <th>Qty</th>
                <th>Subtotal</th>
                <th>Action</th>
              </tr>
            </thead>
            <tbody>
              {items.map((item, index) => (
                <tr key={index}>
                  <td>{item.name}</td>
                  <td>${item.price.toFixed(2)}</td>
                  <td>
                    <input
                      type="number"
                      min="1"
                      value={item.quantity}
                      onChange={(e) => updateQuantity(index, parseInt(e.target.value))}
                      style={{ width: '60px' }}
                    />
                  </td>
                  <td>${(item.price * item.quantity).toFixed(2)}</td>
                  <td>
                    <button onClick={() => removeItem(index)} className="btn-small">Remove</button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>

      <div className="calculator-summary">
        <div className="summary-row">
          <label>Subtotal:</label>
          <span>${subtotal.toFixed(2)}</span>
        </div>
        <div className="summary-row">
          <label>Discount:</label>
          <input
            type="number"
            min="0"
            value={discount}
            onChange={(e) => setDiscount(Math.max(0, parseFloat(e.target.value) || 0))}
            style={{ width: '100px' }}
          />
        </div>
        <div className="summary-row total">
          <label>Total:</label>
          <span>${finalTotal.toFixed(2)}</span>
        </div>
      </div>
    </div>
  )
}
