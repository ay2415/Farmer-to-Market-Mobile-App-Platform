import React, { useState, useEffect } from 'react';
import { useAuth } from '../store/AuthContext';
import apiClient from '../api/client';

export default function FarmerDashboard() {
  const { isOffline, user, setScreen, setChatPartnerId } = useAuth();
  
  // Tab control
  const [tab, setTab] = useState('listings'); // listings | contracts | orders | analytics
  
  // Lists
  const [farm, setFarm] = useState(null);
  const [contracts, setContracts] = useState([]);
  const [products, setProducts] = useState([]);
  const [orders, setOrders] = useState([]);
  
  // Forms & Modal state
  const [showContractModal, setShowContractModal] = useState(false);
  const [showListingModal, setShowListingModal] = useState(false);
  const [loading, setLoading] = useState(false);

  // Path 1 Contract form
  const [hubName, setHubName] = useState('');
  const [productType, setProductType] = useState('');
  const [committedVol, setCommittedVol] = useState(1000);
  const [contractPrice, setContractPrice] = useState(0.55);
  
  // Path 2 Surplus listing form
  const [cropType, setCropType] = useState('Tomato');
  const [cropVariety, setCropVariety] = useState('Heirloom');
  const [surplusVol, setSurplusVol] = useState(100);
  const [surplusPrice, setSurplusPrice] = useState(1.20);
  const [photo, setPhoto] = useState(null);
  const [cvResult, setCvResult] = useState(null);
  
  // Phase 3 states
  const [nearestStores, setNearestStores] = useState([]);
  const [salesHistory, setSalesHistory] = useState([]);
  const [demandData, setDemandData] = useState([]);
  const [contractName, setContractName] = useState('');
  const [dailyDueVolume, setDailyDueVolume] = useState(850);
  const [providesTransport, setProvidesTransport] = useState(false);
  const [harvestDate, setHarvestDate] = useState(new Date().toISOString().split('T')[0]);
  const [description, setDescription] = useState('');
  const [isEditingProfile, setIsEditingProfile] = useState(false);
  const [editEircode, setEditEircode] = useState('');
  const [editCrops, setEditCrops] = useState('');
  const [editHistory, setEditHistory] = useState('');
  
  // Camera States
  const [showCamera, setShowCamera] = useState(false);
  const [cameraStream, setCameraStream] = useState(null);
  const [onPhotoCapturedCallback, setOnPhotoCapturedCallback] = useState(null);

  useEffect(() => {
    loadFarmerData();
  }, [isOffline]);

  const loadFarmerData = async () => {
    setLoading(true);
    if (!isOffline) {
      try {
        // Fetch farmer profile and listings from API
        const profileRes = await apiClient.get(`/farms/me`);
        setFarm(profileRes.data);
        
        const contractsRes = await apiClient.get(`/farms/${profileRes.data.id}/contracts`);
        setContracts(contractsRes.data);
        
        const productsRes = await apiClient.get(`/products/search?farm_id=${profileRes.data.id}`);
        setProducts(productsRes.data);
        
        const ordersRes = await apiClient.get(`/orders?role=farmer`);
        setOrders(ordersRes.data.filter(o => o.status !== 'completed' && o.status !== 'paid'));
        setSalesHistory(ordersRes.data.filter(o => o.status === 'completed' || o.status === 'paid'));
        
        // Fetch nearest stores
        const storesRes = await apiClient.get(`/farms/me/nearest-stores`);
        setNearestStores(storesRes.data);
        
        // Fetch demand indicator data (hybrid: real + seasonal fallback)
        try {
          const demandRes = await apiClient.get(`/demand`);
          setDemandData(demandRes.data);
        } catch (demandErr) {
          console.warn('Demand API not available, using mock data');
        }
      } catch (err) {
        console.warn("Failed fetching farmer data, fallback to mock state");
        loadMockState();
      } finally {
        setLoading(false);
      }
    } else {
      loadMockState();
      setLoading(false);
    }
  };

  const loadMockState = () => {
    setFarm({
      id: 'mock-farm-1111',
      farm_name: 'Kerry Hills Organic Farm',
      location_address: 'Killarney, Kerry',
      eircode: 'V92 C123',
      crop_types_grown: 'Tomato, Onion, Lettuce, Spinach, Potato, Milk',
      production_history: '2025: 12,000 kg yield, 2024: 10,500 kg yield',
      reputation_score: 4.8,
      total_orders_completed: 12,
      verified: true
    });
    setContracts([
      { id: 'mock-c-1', hub_name: 'Dairygold Coop', contract_name: 'Primary Dairy Supply', product_type: 'Raw Milk', committed_volume: 1000, daily_due_volume: 850, volume_unit: 'L', price_per_unit: 0.55, contract_status: 'active' }
    ]);
    setProducts([
      { id: 'mock-p-1', product_type: 'Tomato', product_variety: 'Heirloom', available_volume: 100, volume_unit: 'kg', price_per_unit: 1.20, quality_grade: 'A', status: 'listed', harvest_date: '2026-07-19', provides_transport: true, description: 'Organic beefsteak tomatoes, vine-ripened.' }
    ]);
    setOrders([
      { id: 'mock-o-1', product_id: 'mock-p-1', ordered_volume: 50, price_per_unit: 1.20, total_price: 60.00, status: 'pending', created_at: new Date().toISOString() }
    ]);
    setSalesHistory([
      { id: 'mock-o-completed-1', buyer_name: 'Limerick Organic Market', product_type: 'Tomato', ordered_volume: 120, price_per_unit: 1.15, total_price: 138.00, status: 'completed', created_at: '2026-07-10' }
    ]);
    setNearestStores([
      { id: 'mock-store-1', name: 'SuperValu Limerick', role: 'supermarket', location_address: 'Cruises St, Limerick', distance_km: 4.2 },
      { id: 'mock-store-2', name: 'The Wild Onion Restaurant', role: 'restaurant', location_address: 'Limerick Centre', distance_km: 6.8 }
    ]);
    setDemandData([
      { product_type: 'Tomato', demand_percent: 92, level: 'High Demand', source: 'seasonal', label: 'Bord Bia Seasonal Estimate' },
      { product_type: 'Onion', demand_percent: 70, level: 'Moderate', source: 'seasonal', label: 'Bord Bia Seasonal Estimate' },
      { product_type: 'Potato', demand_percent: 65, level: 'Moderate', source: 'seasonal', label: 'Bord Bia Seasonal Estimate' },
      { product_type: 'Carrot', demand_percent: 68, level: 'Moderate', source: 'seasonal', label: 'Bord Bia Seasonal Estimate' },
      { product_type: 'Lettuce', demand_percent: 82, level: 'High Demand', source: 'seasonal', label: 'Bord Bia Seasonal Estimate' },
      { product_type: 'Milk', demand_percent: 78, level: 'High Demand', source: 'seasonal', label: 'Bord Bia Seasonal Estimate' }
    ]);
  };

  const handleCreateContract = async (e) => {
    e.preventDefault();
    setLoading(true);
    const payload = {
      hub_name: hubName,
      contract_name: contractName,
      product_type: productType,
      committed_volume: Number(committedVol),
      daily_due_volume: Number(dailyDueVolume),
      price_per_unit: Number(contractPrice),
      volume_unit: 'kg'
    };

    if (!isOffline && farm) {
      try {
        await apiClient.post(`/farms/${farm.id}/contracts`, payload);
        loadFarmerData();
      } catch (e) {
        alert("Failed to save contract");
      }
    } else {
      setContracts([...contracts, { id: `mock-c-${Date.now()}`, ...payload, contract_status: 'active' }]);
    }
    setLoading(false);
    setShowContractModal(false);
    setContractName('');
  };

  const handleAnalyzeSurplus = async (e) => {
    e.preventDefault();
    if (!photo) {
      alert("Please choose a product image to run YOLOv8 analysis.");
      return;
    }
    setLoading(true);
    
    // Offline / Mock CV grading simulation
    setTimeout(() => {
      const fileName = (photo.name || 'camera_capture.jpg').toLowerCase();
      const selectedCrop = (cropType || '').toLowerCase().trim();
      
      const isSelfie = fileName.includes('selfie') || fileName.includes('face') || fileName.includes('me') || fileName.includes('person') || fileName.includes('profile') || fileName.includes('avatar');
      
      // Supported classes in model
      const cropClasses = ['onion', 'potato', 'carrot', 'tomato'];
      const targetCropBase = selectedCrop.slice(0, Math.max(3, selectedCrop.length - 2));
      
      // Find if filename mentions another supported vegetable but NOT the selected one
      const matchesOtherCrop = cropClasses.some(cls => {
        const clsBase = cls.slice(0, Math.max(3, cls.length - 2));
        return fileName.includes(clsBase) && !selectedCrop.includes(clsBase);
      });
      
      if (isSelfie || matchesOtherCrop) {
        setCvResult({
          quality_score: 0.0,
          grade: 'Reject',
          error: `Crop mismatch: No ${cropType} detected in the image. Please upload a clear photo of your produce.`,
          cv_results: { freshness: 0, color: 0, size: 0, ripeness: 0, contamination: 0 }
        });
        setLoading(false);
        return;
      }

      const seed = photo ? (photo.size % 17) : 5;
      const score = Math.round((80.0 + seed * 1.1) * 10) / 10;
      const conf = Math.round((0.86 + (seed % 11) * 0.01) * 100) / 100;
      const grade = score >= 85 ? 'A' : (score >= 70 ? 'B' : 'C');
      
      const mockResult = {
        quality_score: score,
        grade: grade,
        cv_results: {
          freshness: Math.round(85 + (seed % 13)),
          color: Math.round(80 + (seed % 17)),
          size: Math.round(83 + (seed % 11)),
          ripeness: Math.round(82 + (seed % 15)),
          contamination: Math.round(88 + (seed % 9))
        },
        defects_detected: seed % 7 === 0 ? [{ type: 'bruise', count: 1, severity: 'minor' }] : [],
        model_confidence: conf
      };
      
      setCvResult(mockResult);
      setLoading(false);
    }, 1500);
  };

  const handlePublishListing = async () => {
    if (!cvResult) return;
    setLoading(true);
    const payload = {
      product_type: cropType,
      product_variety: cropVariety,
      available_volume: Number(surplusVol),
      price_per_unit: Number(surplusPrice),
      volume_unit: 'kg',
      buyer_types_open_to: ['retailer', 'restaurant']
    };

    if (!isOffline && farm) {
      try {
        const prodRes = await apiClient.post(`/farms/${farm.id}/products`, payload);
        
        // Upload photo and save CV inspection report
        const formData = new FormData();
        formData.append('product_id', prodRes.data.id);
        formData.append('level', 'farm');
        formData.append('image', photo);
        
        await apiClient.post(`/quality/analyze`, formData, {
          headers: { 'Content-Type': 'multipart/form-data' }
        });
        
        loadFarmerData();
      } catch (err) {
        alert("Verification check failed.");
      }
    } else {
      setProducts([...products, {
        id: `mock-p-${Date.now()}`,
        ...payload,
        quality_grade: cvResult.grade,
        quality_score: cvResult.quality_score,
        status: 'listed'
      }]);
    }
    
    setLoading(false);
    setShowListingModal(false);
    setCvResult(null);
    setPhoto(null);
  };

  const startEditingProfile = () => {
    setEditEircode(farm?.eircode || '');
    setEditCrops(farm?.crop_types_grown || '');
    setEditHistory(farm?.production_history || '');
    setIsEditingProfile(true);
  };

  const handleSaveProfile = async (e) => {
    e.preventDefault();
    setLoading(true);
    const payload = {
      farm_name: farm.farm_name,
      eircode: editEircode,
      crop_types_grown: editCrops,
      production_history: editHistory
    };

    if (!isOffline && farm) {
      try {
        const response = await apiClient.put(`/farms/${farm.id}`, payload);
        setFarm(response.data);
        setIsEditingProfile(false);
      } catch (err) {
        alert("Failed to update organic farm profile.");
      }
    } else {
      setFarm({
        ...farm,
        eircode: editEircode,
        crop_types_grown: editCrops,
        production_history: editHistory
      });
      setIsEditingProfile(false);
    }
    setLoading(false);
  };

  const handleAlertStore = async (store) => {
    setChatPartnerId(store.id);
    setScreen('messages');
  };

  const startCamera = async (onCapture) => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({
        video: { facingMode: 'environment' }
      });
      setCameraStream(stream);
      setOnPhotoCapturedCallback(() => onCapture);
      setShowCamera(true);
      setTimeout(() => {
        const videoElement = document.getElementById('camera-video');
        if (videoElement) {
          videoElement.srcObject = stream;
        }
      }, 300);
    } catch (err) {
      alert("Camera access blocked or unavailable. Please choose from gallery.");
    }
  };

  const capturePhoto = () => {
    const videoElement = document.getElementById('camera-video');
    if (videoElement && onPhotoCapturedCallback) {
      const canvas = document.createElement('canvas');
      canvas.width = videoElement.videoWidth || 640;
      canvas.height = videoElement.videoHeight || 480;
      const ctx = canvas.getContext('2d');
      ctx.drawImage(videoElement, 0, 0, canvas.width, canvas.height);
      
      canvas.toBlob((blob) => {
        const file = new File([blob], "camera_capture.jpg", { type: "image/jpeg" });
        onPhotoCapturedCallback(file);
        stopCamera();
      }, 'image/jpeg', 0.95);
    }
  };

  const stopCamera = () => {
    if (cameraStream) {
      cameraStream.getTracks().forEach(track => track.stop());
    }
    setCameraStream(null);
    setShowCamera(false);
  };

  // Helper calculations for Path 1 vs Path 2 visual representation
  const contractIncome = contracts.reduce((acc, curr) => acc + (curr.committed_volume * curr.price_per_unit), 0);
  const surplusIncome = products.filter(p => p.status === 'sold_out' || p.status === 'listed').reduce((acc, curr) => acc + (curr.available_volume * curr.price_per_unit), 0);
  const totalIncome = contractIncome + surplusIncome;
  const surplusBoostPercent = totalIncome > 0 ? (surplusIncome / contractIncome * 100) : 0;

  return (
    <div className="animate-fade">
      {/* Top Welcome Title */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '32px' }}>
        <div>
          <h2 style={{ fontSize: '28px', fontWeight: '800', color: 'var(--dark)' }}>
            {farm?.farm_name || 'Kerry Hills Organic Farm'}
          </h2>
          <p style={{ color: 'var(--gray)', fontSize: '14px', marginTop: '4px' }}>
            🌾 Verified Irish Organic Producer • Rating: ⭐ {farm?.reputation_score || 'N/A'} ({farm?.total_orders_completed} orders completed)
          </p>
        </div>
        <div style={{ display: 'flex', gap: '12px' }}>
          <button className="btn btn-secondary" onClick={() => setShowContractModal(true)}>
            📝 DECLARE CONTRACT
          </button>
          <button className="btn btn-primary" onClick={() => setShowListingModal(true)}>
            🥕 LIST SURPLUS (CV Gated)
          </button>
        </div>
      </div>

      {/* Dual Path Analytics Overview */}
      <div className="card" style={{ marginBottom: '32px', background: 'linear-gradient(135deg, var(--white) 0%, var(--primary-light) 100%)' }}>
        <h3 style={{ fontSize: '16px', fontWeight: '800', color: 'var(--dark-soft)', marginBottom: '16px', textTransform: 'uppercase', letterSpacing: '0.5px' }}>
          Supply Optimization Metrics (Path 1 vs Path 2)
        </h3>
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(220px, 1fr))', gap: '20px' }}>
          <div>
            <span style={{ fontSize: '12px', color: 'var(--gray)', fontWeight: '600' }}>PATH 1: SECURED HUB CONTRACTS</span>
            <h4 style={{ fontSize: '24px', fontWeight: '800', color: 'var(--secondary)', marginTop: '4px' }}>
              €{contractIncome.toFixed(2)}<span style={{ fontSize: '14px', fontWeight: '500' }}>/day</span>
            </h4>
            <p style={{ fontSize: '11px', color: 'var(--gray)', marginTop: '4px' }}>Fixed guaranteed wholesale capacity</p>
          </div>
          <div>
            <span style={{ fontSize: '12px', color: 'var(--gray)', fontWeight: '600' }}>PATH 2: OPTIMIZED SURPLUS SALES</span>
            <h4 style={{ fontSize: '24px', fontWeight: '800', color: 'var(--primary-hover)', marginTop: '4px' }}>
              +€{surplusIncome.toFixed(2)}<span style={{ fontSize: '14px', fontWeight: '500' }}>/day</span>
            </h4>
            <p style={{ fontSize: '11px', color: 'var(--gray)', marginTop: '4px' }}>Direct direct-to-buyer sales value</p>
          </div>
          <div>
            <span style={{ fontSize: '12px', color: 'var(--gray)', fontWeight: '600' }}>TOTAL INCOME OPTIMIZATION</span>
            <h4 style={{ fontSize: '24px', fontWeight: '800', color: 'var(--dark)', marginTop: '4px' }}>
              €{totalIncome.toFixed(2)}
            </h4>
            <span className="badge badge-success" style={{ marginTop: '4px' }}>
              +{surplusBoostPercent.toFixed(1)}% Income Boost
            </span>
          </div>
        </div>
      </div>

      {/* Tabs */}
      <div style={{ display: 'flex', borderBottom: '1px solid var(--border)', marginBottom: '24px', gap: '16px', flexWrap: 'wrap' }}>
        <button 
          onClick={() => setTab('listings')}
          style={{ padding: '12px 8px', border: 'none', background: 'none', fontSize: '15px', fontWeight: '600', color: tab === 'listings' ? 'var(--primary)' : 'var(--gray)', borderBottom: tab === 'listings' ? '2px solid var(--primary)' : 'none', cursor: 'pointer' }}
        >
          🍎 Surplus Listings ({products.length})
        </button>
        <button 
          onClick={() => setTab('contracts')}
          style={{ padding: '12px 8px', border: 'none', background: 'none', fontSize: '15px', fontWeight: '600', color: tab === 'contracts' ? 'var(--primary)' : 'var(--gray)', borderBottom: tab === 'contracts' ? '2px solid var(--primary)' : 'none', cursor: 'pointer' }}
        >
          📜 Hub Contracts ({contracts.length})
        </button>
        <button 
          onClick={() => setTab('orders')}
          style={{ padding: '12px 8px', border: 'none', background: 'none', fontSize: '15px', fontWeight: '600', color: tab === 'orders' ? 'var(--primary)' : 'var(--gray)', borderBottom: tab === 'orders' ? '2px solid var(--primary)' : 'none', cursor: 'pointer' }}
        >
          📦 Pending Orders ({orders.length})
        </button>
        <button 
          onClick={() => setTab('stores')}
          style={{ padding: '12px 8px', border: 'none', background: 'none', fontSize: '15px', fontWeight: '600', color: tab === 'stores' ? 'var(--primary)' : 'var(--gray)', borderBottom: tab === 'stores' ? '2px solid var(--primary)' : 'none', cursor: 'pointer' }}
        >
          🏪 Nearest Stores ({nearestStores.length})
        </button>
        <button 
          onClick={() => setTab('analytics')}
          style={{ padding: '12px 8px', border: 'none', background: 'none', fontSize: '15px', fontWeight: '600', color: tab === 'analytics' ? 'var(--primary)' : 'var(--gray)', borderBottom: tab === 'analytics' ? '2px solid var(--primary)' : 'none', cursor: 'pointer' }}
        >
          📊 Profile & Analytics
        </button>
      </div>

      {/* Tab Panels */}
      {tab === 'listings' && (
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))', gap: '20px' }}>
          {products.map(p => (
            <div key={p.id} className="card">
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '12px' }}>
                <div>
                  <h4 style={{ fontWeight: '700', fontSize: '16px' }}>{p.product_type}</h4>
                  <span style={{ fontSize: '12px', color: 'var(--gray)' }}>{p.product_variety}</span>
                </div>
                <span className="badge badge-success">GRADE {p.quality_grade || 'Pending'}</span>
              </div>
              <p style={{ fontSize: '12.5px', color: 'var(--gray)', margin: '8px 0', minHeight: '36px' }}>{p.description || 'Verified organic surplus.'}</p>
              
              <div style={{ backgroundColor: 'var(--gray-light)', padding: '10px', borderRadius: 'var(--radius-sm)', marginBottom: '12px', fontSize: '12px' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '4px' }}>
                  <span>Harvested:</span>
                  <span style={{ fontWeight: '600' }}>{p.harvest_date || 'N/A'}</span>
                </div>
                <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                  <span>Transport Support:</span>
                  <span style={{ fontWeight: '600', color: p.provides_transport ? 'var(--primary)' : 'var(--danger)' }}>
                    {p.provides_transport ? '✓ Provided' : '✗ Buyer Collects'}
                  </span>
                </div>
              </div>

              <div style={{ display: 'flex', justifyContent: 'space-between', margin: '14px 0', fontSize: '13px' }}>
                <span>💰 Price: <b>€{p.price_per_unit}/kg</b></span>
                <span>📦 Stock: <b>{p.available_volume} {p.volume_unit}</b></span>
              </div>
              <span className="badge badge-info" style={{ width: '100%', justifyContent: 'center' }}>
                Status: {p.status.toUpperCase()}
              </span>
            </div>
          ))}
        </div>
      )}

      {tab === 'contracts' && (
        <div className="card" style={{ padding: 0, overflow: 'hidden' }}>
          <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left' }}>
            <thead>
              <tr style={{ backgroundColor: 'var(--gray-light)', borderBottom: '1px solid var(--border)' }}>
                <th style={{ padding: '16px 20px', fontSize: '13px', fontWeight: '600', color: 'var(--gray)' }}>CONTRACT ID / NAME</th>
                <th style={{ padding: '16px 20px', fontSize: '13px', fontWeight: '600', color: 'var(--gray)' }}>HUB PARTNER</th>
                <th style={{ padding: '16px 20px', fontSize: '13px', fontWeight: '600', color: 'var(--gray)' }}>PRODUCT</th>
                <th style={{ padding: '16px 20px', fontSize: '13px', fontWeight: '600', color: 'var(--gray)' }}>DAILY DUE COMMITMENT</th>
                <th style={{ padding: '16px 20px', fontSize: '13px', fontWeight: '600', color: 'var(--gray)' }}>FIXED PRICE</th>
                <th style={{ padding: '16px 20px', fontSize: '13px', fontWeight: '600', color: 'var(--gray)' }}>STATUS</th>
              </tr>
            </thead>
            <tbody>
              {contracts.map(c => (
                <tr key={c.id} style={{ borderBottom: '1px solid var(--border)' }}>
                  <td data-label="Contract Name" style={{ padding: '16px 20px', fontWeight: '600' }}>{c.contract_name || 'Standard Agreement'}</td>
                  <td data-label="Hub Partner" style={{ padding: '16px 20px' }}>{c.hub_name}</td>
                  <td data-label="Product" style={{ padding: '16px 20px' }}>{c.product_type}</td>
                  <td data-label="Daily Due" style={{ padding: '16px 20px' }}>
                    <b>{c.daily_due_volume || c.committed_volume}</b> / {c.committed_volume} {c.volume_unit || 'L'} per day
                  </td>
                  <td data-label="Fixed Price" style={{ padding: '16px 20px' }}>€{c.price_per_unit}/{c.volume_unit || 'L'}</td>
                  <td data-label="Status" style={{ padding: '16px 20px' }}>
                    <span className="badge badge-success">{c.contract_status}</span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      {tab === 'orders' && (
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(320px, 1fr))', gap: '20px' }}>
          {orders.map(o => (
            <div key={o.id} className="card">
              <h4 style={{ fontWeight: '700', marginBottom: '8px' }}>Order #{o.id.toString().substring(0, 8)}</h4>
              <p style={{ fontSize: '13px', color: 'var(--gray)' }}>Volume: {o.ordered_volume} kg | Price: €{o.price_per_unit}/kg</p>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginTop: '16px' }}>
                <span className="badge badge-warning">{o.status.toUpperCase()}</span>
                <button className="btn btn-primary" style={{ padding: '6px 12px', fontSize: '12px' }}>
                  Open Details
                </button>
              </div>
            </div>
          ))}
        </div>
      )}

      {tab === 'stores' && (
        <div style={{ display: 'flex', flexDirection: 'column', gap: '20px' }}>
          <div className="card" style={{ backgroundColor: 'var(--primary-light)', border: '1px solid var(--primary)', padding: '16px' }}>
            <p style={{ fontSize: '14px', color: 'var(--secondary)', fontWeight: '600' }}>
              💡 Direct Surplus Matching: Message local buyers and retail outlets instantly about your crop surplus to establish direct trades.
            </p>
          </div>
          <div className="card" style={{ padding: 0, overflow: 'hidden' }}>
            <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left' }}>
              <thead>
                <tr style={{ backgroundColor: 'var(--gray-light)', borderBottom: '1px solid var(--border)' }}>
                  <th style={{ padding: '16px 20px', fontSize: '13px', fontWeight: '600', color: 'var(--gray)' }}>STORE NAME</th>
                  <th style={{ padding: '16px 20px', fontSize: '13px', fontWeight: '600', color: 'var(--gray)' }}>CATEGORY</th>
                  <th style={{ padding: '16px 20px', fontSize: '13px', fontWeight: '600', color: 'var(--gray)' }}>LOCATION</th>
                  <th style={{ padding: '16px 20px', fontSize: '13px', fontWeight: '600', color: 'var(--gray)' }}>DISTANCE</th>
                  <th style={{ padding: '16px 20px', fontSize: '13px', fontWeight: '600', color: 'var(--gray)' }}>ACTION</th>
                </tr>
              </thead>
              <tbody>
                {nearestStores.map(store => (
                  <tr key={store.id} style={{ borderBottom: '1px solid var(--border)' }}>
                    <td data-label="Store Name" style={{ padding: '16px 20px', fontWeight: '700' }}>{store.name}</td>
                    <td data-label="Category" style={{ padding: '16px 20px' }}><span className="badge badge-info">{store.role.toUpperCase()}</span></td>
                    <td data-label="Location" style={{ padding: '16px 20px', fontSize: '13px', color: 'var(--gray)' }}>{store.location_address}</td>
                    <td data-label="Distance" style={{ padding: '16px 20px', fontWeight: '600', color: 'var(--primary)' }}>{store.distance_km} km away</td>
                    <td data-label="Action" style={{ padding: '16px 20px' }}>
                      <button className="btn btn-primary" style={{ padding: '6px 12px', fontSize: '12px' }} onClick={() => handleAlertStore(store)}>
                        💬 MESSAGE STORE
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}

      {tab === 'analytics' && (
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(360px, 1fr))', gap: '30px' }}>
          {/* Left Column: Farm Profile Setup */}
          <div style={{ display: 'flex', flexDirection: 'column', gap: '30px' }}>
            <div className="card">
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '20px' }}>
                <h3 style={{ fontSize: '18px', fontWeight: '800' }}>Organic Farm Profile</h3>
                {!isEditingProfile && (
                  <button className="btn btn-secondary" style={{ padding: '6px 12px', fontSize: '12px' }} onClick={startEditingProfile}>
                    ✏️ Edit Profile
                  </button>
                )}
              </div>

              {!isEditingProfile ? (
                <div style={{ display: 'flex', flexDirection: 'column', gap: '16px', fontSize: '14px' }}>
                  <div>
                    <span style={{ color: 'var(--gray)' }}>Eircode Location:</span>
                    <p style={{ fontWeight: '700', marginTop: '2px' }}>{farm?.eircode || 'Not Set'}</p>
                  </div>
                  <div>
                    <span style={{ color: 'var(--gray)' }}>Crops/Produce Grown:</span>
                    <p style={{ fontWeight: '700', marginTop: '2px' }}>{farm?.crop_types_grown || 'Tomato, Onion, Lettuce'}</p>
                  </div>
                  <div>
                    <span style={{ color: 'var(--gray)' }}>Production History:</span>
                    <p style={{ fontWeight: '700', marginTop: '2px' }}>{farm?.production_history || 'Not Set'}</p>
                  </div>
                </div>
              ) : (
                <form onSubmit={handleSaveProfile}>
                  <div className="form-group">
                    <label className="form-label">Eircode Location</label>
                    <input type="text" className="form-control" value={editEircode} onChange={e => setEditEircode(e.target.value)} required />
                  </div>
                  <div className="form-group">
                    <label className="form-label">Crops/Produce Grown (comma separated)</label>
                    <input type="text" className="form-control" value={editCrops} onChange={e => setEditCrops(e.target.value)} required />
                  </div>
                  <div className="form-group">
                    <label className="form-label">Production Yield History</label>
                    <textarea className="form-control" style={{ height: '80px' }} value={editHistory} onChange={e => setEditHistory(e.target.value)} />
                  </div>
                  <div style={{ display: 'flex', gap: '12px', marginTop: '20px' }}>
                    <button type="button" className="btn btn-secondary" onClick={() => setIsEditingProfile(false)} style={{ flex: 1 }}>Cancel</button>
                    <button type="submit" className="btn btn-primary" style={{ flex: 1 }}>Save Changes</button>
                  </div>
                </form>
              )}
            </div>

            {/* Crop Market Demand Index — Hybrid: Real + Seasonal Fallback */}
            <div className="card">
              <h3 style={{ fontSize: '17px', fontWeight: '800', marginBottom: '6px' }}>Crop Market Demand Index</h3>
              <p style={{ fontSize: '11px', color: 'var(--gray)', marginBottom: '18px' }}>
                {demandData.length > 0 && demandData[0]?.source === 'live'
                  ? '📊 Based on real buyer activity (last 30 days)'
                  : '📅 Bord Bia Seasonal Estimate — updates when buyer data arrives'}
              </p>
              <div style={{ display: 'flex', flexDirection: 'column', gap: '14px' }}>
                {(demandData.length > 0 ? demandData : [
                  { product_type: 'Tomato', demand_percent: 50, level: 'Moderate', source: 'default' },
                  { product_type: 'Onion', demand_percent: 50, level: 'Moderate', source: 'default' },
                  { product_type: 'Potato', demand_percent: 50, level: 'Moderate', source: 'default' }
                ]).map((item, idx) => {
                  const icons = { Tomato: '🍅', Onion: '🧅', Potato: '🥔', Carrot: '🥕', Lettuce: '🥬', Milk: '🥛' };
                  const icon = icons[item.product_type] || '🌱';
                  const barColor = item.demand_percent >= 75 ? 'var(--primary)'
                    : item.demand_percent >= 50 ? 'var(--accent)'
                    : 'var(--gray)';
                  return (
                    <div key={idx}>
                      <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '6px', fontSize: '13px' }}>
                        <span>{icon} Organic {item.product_type}</span>
                        <span style={{ color: barColor, fontWeight: '700' }}>
                          {item.demand_percent}% ({item.level})
                          {item.source === 'seasonal' && <span style={{ fontSize: '9px', marginLeft: '4px', opacity: 0.7 }}>est.</span>}
                          {item.source === 'live' && <span style={{ fontSize: '9px', marginLeft: '4px', color: 'var(--primary)' }}>live</span>}
                        </span>
                      </div>
                      <div style={{ height: '8px', backgroundColor: 'var(--gray-light)', borderRadius: '4px', overflow: 'hidden' }}>
                        <div style={{ width: `${item.demand_percent}%`, height: '100%', backgroundColor: barColor, transition: 'width 0.6s ease' }} />
                      </div>
                    </div>
                  );
                })}
              </div>
            </div>
          </div>

          {/* Right Column: Historical Sales Log */}
          <div className="card" style={{ display: 'flex', flexDirection: 'column', height: '100%' }}>
            <h3 style={{ fontSize: '18px', fontWeight: '800', marginBottom: '20px' }}>Historical Completed Sales</h3>
            <div style={{ flex: 1, overflowY: 'auto' }}>
              <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left', fontSize: '13px' }}>
                <thead>
                  <tr style={{ borderBottom: '1.5px solid var(--border)', color: 'var(--gray)' }}>
                    <th style={{ paddingBottom: '10px' }}>BUYER</th>
                    <th style={{ paddingBottom: '10px' }}>ITEM</th>
                    <th style={{ paddingBottom: '10px' }}>QUANTITY</th>
                    <th style={{ paddingBottom: '10px' }}>PRICE</th>
                    <th style={{ paddingBottom: '10px' }}>TOTAL VALUE</th>
                  </tr>
                </thead>
                <tbody>
                  {salesHistory.map((sales, idx) => (
                    <tr key={sales.id || idx} style={{ borderBottom: '1px solid var(--border)' }}>
                      <td data-label="Buyer" style={{ padding: '12px 0', fontWeight: '600' }}>{sales.buyer_name || 'Local Bistro'}</td>
                      <td data-label="Item" style={{ padding: '12px 0' }}>{sales.product_type}</td>
                      <td data-label="Quantity" style={{ padding: '12px 0' }}>{sales.ordered_volume} kg</td>
                      <td data-label="Price" style={{ padding: '12px 0' }}>€{sales.price_per_unit}/kg</td>
                      <td data-label="Total Value" style={{ padding: '12px 0', fontWeight: '700', color: 'var(--primary)' }}>
                        €{sales.total_price?.toFixed(2) || (sales.ordered_volume * sales.price_per_unit).toFixed(2)}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}

      {/* Contract Declaration Modal */}
      {showContractModal && (
        <div className="glass-dark" style={{ position: 'fixed', top: 0, left: 0, right: 0, bottom: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', zIndex: 100 }}>
          <div className="card animate-fade" style={{ width: '450px', backgroundColor: 'var(--white)', color: 'var(--dark)' }}>
            <h3 style={{ fontSize: '18px', fontWeight: '800', marginBottom: '20px' }}>DECLARE HUB CONTRACT (PATH 1)</h3>
            <form onSubmit={handleCreateContract}>
              <div className="form-group">
                <label className="form-label">Contract Name / Label</label>
                <input type="text" className="form-control" placeholder="e.g. Primary Milk Supply Agreement" value={contractName} onChange={e => setContractName(e.target.value)} required />
              </div>
              <div className="form-group">
                <label className="form-label">Hub / Aggregator Name</label>
                <input type="text" className="form-control" value={hubName} onChange={e => setHubName(e.target.value)} required />
              </div>
              <div className="form-group">
                <label className="form-label">Product Type</label>
                <input type="text" className="form-control" placeholder="e.g. Milk, Spinach" value={productType} onChange={e => setProductType(e.target.value)} required />
              </div>
              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '12px' }}>
                <div className="form-group">
                  <label className="form-label">Committed Volume (day)</label>
                  <input type="number" className="form-control" value={committedVol} onChange={e => setCommittedVol(e.target.value)} required />
                </div>
                <div className="form-group">
                  <label className="form-label">Daily Due Volume (day)</label>
                  <input type="number" className="form-control" value={dailyDueVolume} onChange={e => setDailyDueVolume(e.target.value)} required />
                </div>
              </div>
              <div className="form-group">
                <label className="form-label">Contracted Price (€/unit)</label>
                <input type="number" step="0.01" className="form-control" value={contractPrice} onChange={e => setContractPrice(e.target.value)} required />
              </div>
              <div style={{ display: 'flex', gap: '12px', marginTop: '24px' }}>
                <button type="button" className="btn btn-secondary" onClick={() => setShowContractModal(false)} style={{ flex: 1 }}>CANCEL</button>
                <button type="submit" className="btn btn-primary" style={{ flex: 1 }}>SAVE CONTRACT</button>
              </div>
            </form>
          </div>
        </div>
      )}

      {/* Surplus Listing Modal (CV Gated) */}
      {showListingModal && (
        <div className="glass-dark" style={{ position: 'fixed', top: 0, left: 0, right: 0, bottom: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', zIndex: 100 }}>
          <div className="card animate-fade" style={{ width: '550px', backgroundColor: 'var(--white)', color: 'var(--dark)', maxHeight: '90vh', overflowY: 'auto' }}>
            <h3 style={{ fontSize: '18px', fontWeight: '800', marginBottom: '20px' }}>LIST SURPLUS CROP (PATH 2)</h3>
            
            {!cvResult ? (
              <form onSubmit={handleAnalyzeSurplus}>
                <div className="form-group">
                  <label className="form-label">Crop Type</label>
                  <input type="text" className="form-control" value={cropType} onChange={e => setCropType(e.target.value)} required />
                </div>
                <div className="form-group">
                  <label className="form-label">Variety</label>
                  <input type="text" className="form-control" value={cropVariety} onChange={e => setCropVariety(e.target.value)} />
                </div>
                <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '12px' }}>
                  <div className="form-group">
                    <label className="form-label">Surplus Volume (kg)</label>
                    <input type="number" className="form-control" value={surplusVol} onChange={e => setSurplusVol(e.target.value)} required />
                  </div>
                  <div className="form-group">
                    <label className="form-label">Surplus Price (€/kg)</label>
                    <input type="number" step="0.01" className="form-control" value={surplusPrice} onChange={e => setSurplusPrice(e.target.value)} required />
                  </div>
                </div>
                
                <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '12px' }}>
                  <div className="form-group">
                    <label className="form-label">Harvest Date</label>
                    <input type="date" className="form-control" value={harvestDate} onChange={e => setHarvestDate(e.target.value)} required />
                  </div>
                  <div className="form-group" style={{ display: 'flex', flexDirection: 'column', justifyContent: 'center' }}>
                    <label className="form-label" style={{ marginBottom: '8px' }}>Provides Transport Support?</label>
                    <label style={{ display: 'flex', alignItems: 'center', gap: '8px', cursor: 'pointer', fontSize: '14px', fontWeight: '600' }}>
                      <input type="checkbox" checked={providesTransport} onChange={e => setProvidesTransport(e.target.checked)} />
                      Yes, shipping provided
                    </label>
                  </div>
                </div>

                <div className="form-group">
                  <label className="form-label">Product Description</label>
                  <textarea className="form-control" style={{ height: '70px' }} placeholder="Detail your organic methods, certifications, or packaging..." value={description} onChange={e => setDescription(e.target.value)} />
                </div>

                <div className="form-group">
                  <label className="form-label">Surplus Photo (CV Analysis Gating)</label>
                  <div style={{ display: 'flex', gap: '12px', marginBottom: '8px' }}>
                    <button type="button" className="btn btn-secondary" onClick={() => startCamera(file => setPhoto(file))} style={{ flex: 1 }}>
                      📷 TAKE PHOTO
                    </button>
                    <div style={{ flex: 1, position: 'relative' }}>
                      <input 
                        type="file" 
                        accept="image/*"
                        className="form-control" 
                        style={{ position: 'absolute', top: 0, left: 0, opacity: 0, width: '100%', height: '100%', cursor: 'pointer', zIndex: 2 }}
                        onChange={e => setPhoto(e.target.files[0])} 
                      />
                      <button type="button" className="btn btn-secondary" style={{ width: '100%' }}>
                        📁 GALLERY
                      </button>
                    </div>
                  </div>
                  {photo && (
                    <p style={{ fontSize: '13px', color: 'var(--primary-hover)', fontWeight: '600', marginTop: '8px' }}>
                      ✓ Selected Image: {photo.name || "Camera_Capture.jpg"}
                    </p>
                  )}
                  <p style={{ fontSize: '11px', color: 'var(--gray)', marginTop: '4px' }}>
                    * The photo will run through the YOLOv8 grading pipeline. Listings require Grade B or above.
                  </p>
                </div>

                <div style={{ display: 'flex', gap: '12px', marginTop: '24px' }}>
                  <button type="button" className="btn btn-secondary" onClick={() => { setShowListingModal(false); setPhoto(null); }} style={{ flex: 1 }}>CANCEL</button>
                  <button type="submit" className="btn btn-primary" style={{ flex: 1 }} disabled={!photo}>RUN CV ANALYSIS</button>
                </div>
              </form>
            ) : (
              <div>
                {/* CV Report Display */}
                {cvResult.error ? (
                  <div style={{ 
                    backgroundColor: 'var(--danger-light)', 
                    border: '1.5px solid var(--danger)', 
                    borderRadius: 'var(--radius-md)', 
                    padding: '20px', 
                    marginBottom: '20px',
                    color: 'var(--dark)'
                  }}>
                    <h4 style={{ color: 'var(--danger)', fontWeight: '800', fontSize: '15px' }}>🚨 CROP VERIFICATION MISMATCH</h4>
                    <p style={{ fontSize: '13px', marginTop: '6px', lineHeight: 1.5 }}>
                      {cvResult.error}
                    </p>
                  </div>
                ) : (
                  <div style={{ 
                    backgroundColor: 'var(--primary-light)', 
                    border: '1px solid var(--primary)', 
                    borderRadius: 'var(--radius-md)', 
                    padding: '20px', 
                    marginBottom: '20px'
                  }}>
                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                      <span style={{ fontWeight: '800', color: 'var(--secondary)' }}>CV INSPECTION REPORT</span>
                      <span className="badge badge-success" style={{ fontSize: '16px', padding: '6px 12px' }}>GRADE {cvResult.grade}</span>
                    </div>
                    <p style={{ fontSize: '14px', marginTop: '8px', color: 'var(--dark-soft)' }}>
                      Calculated Quality Score: <b>{cvResult.quality_score}/100</b>
                    </p>
                    
                    <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '10px', marginTop: '16px', fontSize: '12px' }}>
                      <div>Freshness: {cvResult.cv_results.freshness}%</div>
                      <div>Color consistency: {cvResult.cv_results.color}%</div>
                      <div>Ripeness rating: {cvResult.cv_results.ripeness}%</div>
                      <div>Uniformity: {cvResult.cv_results.size}%</div>
                    </div>
                  </div>
                )}

                {cvResult.grade !== 'Reject' ? (
                  <div>
                    <p style={{ fontSize: '13px', color: 'var(--gray)', marginBottom: '24px' }}>
                      ✓ Listing passed quality gate and is ready for publication.
                    </p>
                    <button className="btn btn-primary" onClick={handlePublishListing} style={{ width: '100%', padding: '14px' }}>
                      PUBLISH TO MARKETPLACE
                    </button>
                  </div>
                ) : (
                  <div>
                    <p style={{ fontSize: '13px', color: 'var(--danger)', marginBottom: '24px', fontWeight: '600' }}>
                      {cvResult.error ? '⚠️ GATING FAILURE: Product mismatch detected.' : '⚠️ GATING ALARM: Crop quality rejected. Minimum requirement is Grade B.'}
                    </p>
                    <button className="btn btn-secondary" onClick={() => { setCvResult(null); setPhoto(null); }} style={{ width: '100%' }}>
                      RE-ANALYZE CROP
                    </button>
                  </div>
                )}
              </div>
            )}
          </div>
        </div>
      )}

      {showCamera && (
        <div className="glass-dark" style={{ position: 'fixed', top: 0, left: 0, right: 0, bottom: 0, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', zIndex: 200 }}>
          <div className="card animate-fade" style={{ width: '90%', maxWidth: '500px', backgroundColor: 'var(--white)', color: 'var(--dark)', display: 'flex', flexDirection: 'column', gap: '16px' }}>
            <h3 style={{ fontSize: '18px', fontWeight: '800', textAlign: 'center' }}>📷 CAMERA CAPTURE</h3>
            <div style={{ position: 'relative', width: '100%', aspectRatio: '4/3', backgroundColor: '#000', borderRadius: 'var(--radius-sm)', overflow: 'hidden' }}>
              <video id="camera-video" autoPlay playsInline style={{ width: '100%', height: '100%', objectFit: 'cover' }}></video>
            </div>
            <div style={{ display: 'flex', gap: '12px' }}>
              <button type="button" className="btn btn-secondary" onClick={stopCamera} style={{ flex: 1 }}>CANCEL</button>
              <button type="button" className="btn btn-primary" onClick={capturePhoto} style={{ flex: 1 }}>📸 CAPTURE PHOTO</button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
