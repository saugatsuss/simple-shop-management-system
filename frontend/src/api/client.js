const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

class ApiClient {
  async request(endpoint, options = {}) {
    const url = `${API_URL}${endpoint}`
    
    const response = await fetch(url, {
      ...options,
      credentials: 'include',
      headers: {
        'Content-Type': 'application/json',
        ...options.headers
      }
    })

    // Handle 401 - try to refresh token
    if (response.status === 401 && !endpoint.includes('/auth/')) {
      const refreshed = await this.refreshToken()
      if (refreshed) {
        // Retry the original request
        return this.request(endpoint, options)
      }
      // If refresh failed, redirect to login (handled by caller)
    }

    if (!response.ok) {
      const error = await response.json().catch(() => ({}))
      throw new Error(error.detail || `HTTP ${response.status}`)
    }

    return response.json().catch(() => ({}))
  }

  async refreshToken() {
    try {
      const response = await fetch(`${API_URL}/api/auth/refresh`, {
        method: 'POST',
        credentials: 'include'
      })
      return response.ok
    } catch (err) {
      console.error('Token refresh failed:', err)
      return false
    }
  }

  // Products
  getProducts(skip = 0, limit = 100, category = null) {
    const params = new URLSearchParams({ skip, limit })
    if (category) params.append('category', category)
    return this.request(`/api/products?${params}`)
  }

  getProduct(id) {
    return this.request(`/api/products/${id}`)
  }

  createProduct(data) {
    return this.request('/api/products', {
      method: 'POST',
      body: JSON.stringify(data)
    })
  }

  updateProduct(id, data) {
    return this.request(`/api/products/${id}`, {
      method: 'PUT',
      body: JSON.stringify(data)
    })
  }

  deleteProduct(id) {
    return this.request(`/api/products/${id}`, {
      method: 'DELETE'
    })
  }

  // Sales
  getSales(skip = 0, limit = 100, filters = {}) {
    const params = new URLSearchParams({ skip, limit, ...filters })
    return this.request(`/api/sales?${params}`)
  }

  getSale(id) {
    return this.request(`/api/sales/${id}`)
  }

  createSale(data) {
    return this.request('/api/sales', {
      method: 'POST',
      body: JSON.stringify(data)
    })
  }

  getDailyStats(date = null) {
    const params = new URLSearchParams()
    if (date) params.append('date', date)
    return this.request(`/api/sales/stats/daily?${params}`)
  }

  getMonthlyStats(year, month) {
    return this.request(`/api/sales/stats/monthly?year=${year}&month=${month}`)
  }

  // Auth
  getCurrentUser() {
    return this.request('/api/auth/me')
  }
}

export default new ApiClient()
