import React, { useState, useEffect } from 'react';
import { useAuth } from '../store/AuthContext';
import apiClient from '../api/client';

export default function BrowseProducts() {
  const { isOffline, setScreen, setSelectedProductId, setActiveOrderId } = useAuth();
  
  // Search query parameters
  const [search, setSearch] = useState('');
  const [radius, setRadius] = useState(30);
  const [priceMax, setPriceMax] = useState('');
  const [loading, setLoading] = useState(false);
  const [products, setProducts] = useState([]);
  
  // Order Modal state
  const [selectedProduct, setSelectedProduct] = useState(null);
  const [orderQty, setOrderQty] = useState(10);
  const [deliveryDate, setDeliveryDate] = useState('');
  const [address, setAddress] = useState('Dublin City Central Depot');

  useEffect(() => {
    fetchProducts();
  }, [search, radius, priceMax, isOffline]);

  const fetchProducts = async () => {
    setLoading(true);
    if (!isOffline) {
      try {
        const queryParams = new URLSearchParams();
        if (search) queryParams.append('product_type', search);
        if (radius) queryParams.append('radius_km', radius);
        if (priceMax) queryParams.append('price_max', priceMax);
        
        // Mock current location for distance metrics (e.g. Dublin Centre coordinates)
        queryParams.append('lat', '53.3498');
        queryParams.append('lng', '-6.2603');
        
        const response = await apiClient.get(`/products/search?${queryParams.toString()}`);
        setProducts(response.data);
      } catch (err) {
        console.warn("Failed loading search products. Fallback to offline mock lists.");
        loadMockProducts();
      } finally {
        setLoading(false);
      }
    } else {
      loadMockProducts();
      setLoading(false);
    }
  };

  const loadMockProducts = () => {
    const mock = [
      { id: 'mock-p-1', farm_name: 'Kerry Hills Farm', farmer_rating: 4.8, product_type: 'Tomato', product_variety: 'Plum', available_volume: 100, volume_unit: 'kg', price_per_unit: 1.20, quality_grade: 'A', distance_km: 8.5, description: 'Organic farm fresh tomatoes' },
      { id: 'mock-p-2', farm_name: 'Wicklow Greens', farmer_rating: 4.5, product_type: 'Lettuce', product_variety: 'Cos', available_volume: 450, volume_unit: 'kg', price_per_unit: 1.75, quality_grade: 'B', distance_km: 12.1, description: 'Freshly harvested crunchy greens' }
    ];
    
    // Simple mock filter
    const filtered = mock.filter(p => {
      if (search && !p.product_type.toLowerCase().includes(search.toLowerCase())) return false;
      if (priceMax && p.price_per_unit > Number(priceMax)) return false;
      if (radius && p.distance_km > Number(radius)) return false;
      return true;
    });
    
    setProducts(filtered);
  };

  const handlePlaceOrder = async (e) => {
    e.preventDefault();
    if (!selectedProduct) return;
    setLoading(true);
    
    const payload = {
      product_id: selectedProduct.id,
      ordered_volume: Number(orderQty),
      price_per_unit: selectedProduct.price_per_unit,
      delivery_date: deliveryDate || new Date(Date.now() + 172800000).toISOString().split('T')[0],
      delivery_location_address: address
    };

    if (!isOffline) {
      try {
        const response = await apiClient.post('/orders', payload);
        setSelectedProductId(selectedProduct.id);
        setActiveOrderId(response.data.id);
        setScreen('order_detail');
      } catch (err) {
        alert("Failed to place direct trade order contract.");
      }
    } else {
      // Mock order completion and navigate
      setSelectedProductId(selectedProduct.id);
      setActiveOrderId('mock-o-active');
      setScreen('order_detail');
    }
    setLoading(false);
    setSelectedProduct(null);
  };

  return (
    <div className="animate-fade">
      {/* Top Search & Filter Bar */}
      <div style={{ display: 'flex', flexDirection: 'column', gap: '20px', marginBottom: '32px' }}>
        <div>
          <h2 style={{ fontSize: '28px', fontWeight: '800', color: 'var(--dark)' }}>Browse Fresh Organic Surplus</h2>
          <p style={{ color: 'var(--gray)', fontSize: '14px', marginTop: '4px' }}>
            Find direct surplus listings from nearby organic farms, authenticated with CV quality scores.
          </p>
        </div>

        <div className="card" style={{ display: 'flex', flexWrap: 'wrap', gap: '16px', alignItems: 'flex-end', padding: '20px' }}>
          <div style={{ flex: 2, minWidth: '220px' }}>
            <label className="form-label">Search Produce</label>
            <input 
              type="text" 
              className="form-control" 
              placeholder="e.g. Tomato, Spinach, Milk..." 
              value={search} 
              onChange={e => setSearch(e.target.value)} 
            />
          </div>
          <div style={{ flex: 1, minWidth: '130px' }}>
            <label className="form-label">Distance (Radius km)</label>
            <select className="form-control" value={radius} onChange={e => setRadius(e.target.value)}>
              <option value="10">Within 10 km</option>
              <option value="30">Within 30 km</option>
              <option value="50">Within 50 km</option>
              <option value="100">Within 100 km</option>
            </select>
          </div>
          <div style={{ flex: 1, minWidth: '130px' }}>
            <label className="form-label">Max Price (€/kg)</label>
            <input 
              type="number" 
              step="0.10"
              className="form-control" 
              placeholder="Any Price" 
              value={priceMax} 
              onChange={e => setPriceMax(e.target.value)} 
            />
          </div>
        </div>
      </div>

      {/* Grid List */}
      <h3 style={{ fontSize: '18px', fontWeight: '800', marginBottom: '20px', color: 'var(--dark-soft)' }}>
        Available Local Farm Listings
      </h3>
      
      {loading ? (
        <div style={{ textAlign: 'center', padding: '40px' }}>Loading available listings...</div>
      ) : products.length === 0 ? (
        <div className="card" style={{ textAlign: 'center', padding: '60px', color: 'var(--gray)' }}>
          🔍 No listed organic surplus found matching your criteria. Try expanding search radius.
        </div>
      ) : (
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(320px, 1fr))', gap: '24px' }}>
          {products.map(p => (
            <div key={p.id} className="card" style={{ display: 'flex', flexDirection: 'column', height: '100%' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '8px' }}>
                <div>
                  <h4 style={{ fontSize: '18px', fontWeight: '700', color: 'var(--dark)' }}>{p.product_type}</h4>
                  <span style={{ fontSize: '12px', color: 'var(--gray)', fontWeight: '500' }}>Variety: {p.product_variety || 'Standard'}</span>
                </div>
                <span className="badge badge-success" style={{ padding: '6px 12px' }}>GRADE {p.quality_grade}</span>
              </div>

              <p style={{ fontSize: '13px', color: 'var(--gray)', margin: '12px 0 16px 0', flex: 1 }}>
                {p.description || 'Verified organic farm surplus produce.'}
              </p>

              <div style={{ backgroundColor: 'var(--gray-light)', padding: '14px', borderRadius: 'var(--radius-sm)', marginBottom: '20px', fontSize: '13px' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '6px' }}>
                  <span>📍 Distance:</span>
                  <span style={{ fontWeight: '600' }}>{p.distance_km || '5.2'} km</span>
                </div>
                <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '6px' }}>
                  <span>🏡 Farm:</span>
                  <span style={{ fontWeight: '600' }}>{p.farm_name}</span>
                </div>
                <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '6px' }}>
                  <span>📅 Harvest Date:</span>
                  <span style={{ fontWeight: '600' }}>{p.harvest_date || 'N/A'}</span>
                </div>
                <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '6px' }}>
                  <span>🚚 Shipping Support:</span>
                  <span style={{ fontWeight: '600', color: p.provides_transport ? 'var(--primary)' : 'var(--danger)' }}>
                    {p.provides_transport ? '✓ Provided' : '✗ Collection Required'}
                  </span>
                </div>
                <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                  <span>💰 Direct Price:</span>
                  <span style={{ color: 'var(--primary-hover)', fontWeight: '700', fontSize: '15px' }}>€{p.price_per_unit}/kg</span>
                </div>
              </div>

              <button 
                className="btn btn-primary" 
                style={{ width: '100%', padding: '12px', borderRadius: 'var(--radius-sm)' }}
                onClick={() => setSelectedProduct(p)}
              >
                🤝 BUY SURPLUS DIRECTLY
              </button>
            </div>
          ))}
        </div>
      )}

      {/* Order Booking Modal */}
      {selectedProduct && (
        <div className="glass-dark" style={{ position: 'fixed', top: 0, left: 0, right: 0, bottom: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', zIndex: 100 }}>
          <div className="card animate-fade" style={{ width: '460px', backgroundColor: 'var(--white)', color: 'var(--dark)' }}>
            <h3 style={{ fontSize: '18px', fontWeight: '800', marginBottom: '8px' }}>
              BUY DIRECT CONTRACT
            </h3>
            <p style={{ color: 'var(--gray)', fontSize: '13px', marginBottom: '20px' }}>
              {selectedProduct.product_type} surplus from {selectedProduct.farm_name} (Grade: {selectedProduct.quality_grade})
            </p>

            <form onSubmit={handlePlaceOrder}>
              <div className="form-group">
                <label className="form-label">Agreed Volume (kg)</label>
                <input 
                  type="number" 
                  className="form-control" 
                  min="1" 
                  max={selectedProduct.available_volume} 
                  value={orderQty} 
                  onChange={e => setOrderQty(e.target.value)} 
                  required 
                />
              </div>

              <div className="form-group">
                <label className="form-label">Scheduled Delivery Date</label>
                <input 
                  type="date" 
                  className="form-control" 
                  value={deliveryDate} 
                  onChange={e => setDeliveryDate(e.target.value)} 
                />
              </div>

              <div className="form-group" style={{ marginBottom: '24px' }}>
                <label className="form-label">Delivery Address / Destination</label>
                <input 
                  type="text" 
                  className="form-control" 
                  value={address} 
                  onChange={e => setAddress(e.target.value)} 
                  required 
                />
              </div>

              <div style={{ display: 'flex', gap: '12px' }}>
                <button type="button" className="btn btn-secondary" onClick={() => setSelectedProduct(null)} style={{ flex: 1 }}>CANCEL</button>
                <button type="submit" className="btn btn-primary" style={{ flex: 1 }}>CONFIRM ORDER</button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}
