import React, { useState, useEffect } from 'react';
import { useAuth } from '../store/AuthContext';
import apiClient from '../api/client';

export default function OrderDetail() {
  const { isOffline, activeOrderId, user, setScreen } = useAuth();
  
  const [order, setOrder] = useState(null);
  const [loading, setLoading] = useState(false);
  const [farmInsp, setFarmInsp] = useState(null);
  const [delivInsp, setDelivInsp] = useState(null);
  
  // Negotiation Counter States
  const [counterPrice, setCounterPrice] = useState(0.00);
  const [counterQty, setCounterQty] = useState(0);
  const [showCounterForm, setShowCounterForm] = useState(false);
  
  // Image Upload state
  const [farmImage, setFarmImage] = useState(null);
  const [deliveryImage, setDeliveryImage] = useState(null);
  
  // Camera States
  const [showCamera, setShowCamera] = useState(false);
  const [cameraStream, setCameraStream] = useState(null);
  const [onPhotoCapturedCallback, setOnPhotoCapturedCallback] = useState(null);
  
  // Payment simulated state
  const [refNumber, setRefNumber] = useState('');
  const [payMethod, setPayMethod] = useState('bank_transfer');
  const [showPayForm, setShowPayForm] = useState(false);

  useEffect(() => {
    loadOrderDetails();
  }, [activeOrderId, isOffline]);

  const loadOrderDetails = async () => {
    setLoading(true);
    if (!isOffline && activeOrderId) {
      try {
        const response = await apiClient.get(`/orders/${activeOrderId}`);
        setOrder(response.data);
        setCounterPrice(response.data.price_per_unit);
        setCounterQty(response.data.ordered_volume);
        
        if (response.data.farm_inspection_id) {
          const fRes = await apiClient.get(`/quality/${response.data.farm_inspection_id}`);
          setFarmInsp(fRes.data);
        }
        if (response.data.delivery_inspection_id) {
          const dRes = await apiClient.get(`/quality/${response.data.delivery_inspection_id}`);
          setDelivInsp(dRes.data);
        }
      } catch (err) {
        console.warn("Failed fetching order details, fallback to mock details");
        loadMockDetails();
      } finally {
        setLoading(false);
      }
    } else {
      loadMockDetails();
      setLoading(false);
    }
  };

  const loadMockDetails = () => {
    setOrder({
      id: 'mock-order-id-501',
      product_id: 'mock-p-1',
      farmer_id: 'mock-farmer-uuid',
      buyer_id: 'mock-buyer-uuid',
      ordered_volume: 50.0,
      volume_unit: 'kg',
      price_per_unit: 1.20,
      total_price: 60.00,
      delivery_date: '2026-07-22',
      delivery_location_address: 'Dublin City Central Depot',
      status: 'confirmed',
      negotiation_history: [],
      farm_inspection_id: null,
      delivery_inspection_id: null,
      quality_variance_percent: null,
      variance_acceptable: null,
      dispute_flag: false
    });
  };

  const handleAccept = async () => {
    setLoading(true);
    if (!isOffline) {
      try {
        await apiClient.put(`/orders/${order.id}/accept`);
        loadOrderDetails();
      } catch (e) {
        alert("Failed to accept order");
      }
    } else {
      setOrder({ ...order, status: 'accepted' });
    }
    setLoading(false);
  };

  const handleCounterProposal = async (e) => {
    e.preventDefault();
    setLoading(true);
    const payload = {
      counter_volume: Number(counterQty),
      counter_price: Number(counterPrice)
    };

    if (!isOffline) {
      try {
        await apiClient.put(`/orders/${order.id}/negotiate`, payload);
        loadOrderDetails();
        setShowCounterForm(false);
      } catch (e) {
        alert("Failed to submit counter offer");
      }
    } else {
      setOrder({
        ...order,
        status: 'negotiating',
        ordered_volume: Number(counterQty),
        price_per_unit: Number(counterPrice),
        total_price: Number(counterQty) * Number(counterPrice),
        negotiation_history: [...order.negotiation_history, {
          volume: counterQty,
          price: counterPrice,
          proposed_by: user.role
        }]
      });
      setShowCounterForm(false);
    }
    setLoading(false);
  };

  const handleConfirmProposed = async () => {
    setLoading(true);
    if (!isOffline) {
      try {
        await apiClient.put(`/orders/${order.id}/confirm`);
        loadOrderDetails();
      } catch (e) {
        alert("Failed to confirm negotiation proposal");
      }
    } else {
      setOrder({ ...order, status: 'confirmed' });
    }
    setLoading(false);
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

  const handleUploadFarmPhoto = async (e) => {
    e.preventDefault();
    if (!farmImage) return;
    setLoading(true);

    if (!isOffline) {
      try {
        const formData = new FormData();
        formData.append('file', farmImage);
        await apiClient.post(`/orders/${order.id}/farm-photo`, formData, {
          headers: { 'Content-Type': 'multipart/form-data' }
        });
        loadOrderDetails();
      } catch (err) {
        alert("Error executing farm quality check");
      }
    } else {
      // Simulate farm verification
      const seed = farmImage ? (farmImage.size % 17) : 5;
      const score = Math.round((82.0 + seed * 0.9) * 10) / 10;
      const grade = score >= 85 ? 'A' : (score >= 70 ? 'B' : 'C');
      setFarmInsp({
        id: 'mock-farm-insp-id',
        quality_score: score,
        quality_grade: grade,
        cv_results: { 
          freshness: Math.round(85 + (seed % 13)), 
          color: Math.round(80 + (seed % 17)), 
          size: Math.round(83 + (seed % 11)), 
          ripeness: Math.round(82 + (seed % 15)), 
          contamination: Math.round(88 + (seed % 9)) 
        }
      });
      setOrder({ ...order, status: 'quality_verified', farm_inspection_id: 'mock-farm-insp-id' });
    }
    setLoading(false);
  };

  const handleUploadDeliveryPhoto = async (e) => {
    e.preventDefault();
    if (!deliveryImage) return;
    setLoading(true);

    if (!isOffline) {
      try {
        const formData = new FormData();
        formData.append('file', deliveryImage);
        await apiClient.post(`/orders/${order.id}/delivery-photo`, formData, {
          headers: { 'Content-Type': 'multipart/form-data' }
        });
        loadOrderDetails();
      } catch (err) {
        alert("Error executing delivery check");
      }
    } else {
      // Simulate delivery inspection with variance
      const seed = deliveryImage ? (deliveryImage.size % 19) : 7;
      const farmScore = farmInsp ? farmInsp.quality_score : 92.0;
      
      // Dynamic variance selection: if size is divisible by 4, trigger compliance dispute (>15% drop)
      let mockScore;
      if (deliveryImage && (deliveryImage.size % 4 === 0)) {
        mockScore = Math.round((farmScore * 0.8) * 10) / 10; 
      } else {
        mockScore = Math.round((farmScore * (0.95 + (seed % 5) * 0.01)) * 10) / 10; 
      }
      
      const variance = Math.abs(mockScore - farmScore) / farmScore * 100;
      const grade = mockScore >= 85 ? 'A' : (mockScore >= 70 ? 'B' : 'C');
      
      setDelivInsp({
        id: 'mock-deliv-insp-id',
        quality_score: mockScore,
        quality_grade: grade,
        cv_results: { 
          freshness: Math.round(75 + (seed % 13)), 
          color: Math.round(78 + (seed % 17)), 
          size: Math.round(80 + (seed % 11)), 
          ripeness: Math.round(75 + (seed % 15)), 
          contamination: Math.round(84 + (seed % 9)) 
        }
      });
      
      if (variance > 15) {
        setOrder({
          ...order,
          status: 'disputed',
          delivery_inspection_id: 'mock-deliv-insp-id',
          dispute_flag: true,
          quality_variance_percent: variance,
          variance_acceptable: false,
          dispute_reason: `Transit decay alarm: quality degraded by ${variance.toFixed(1)}%`
        });
      } else {
        setOrder({
          ...order,
          status: 'delivered',
          delivery_inspection_id: 'mock-deliv-insp-id',
          quality_variance_percent: variance,
          variance_acceptable: true
        });
      }
    }
    setLoading(false);
  };

  const handleProcessSettlement = async (e) => {
    e.preventDefault();
    setLoading(true);
    
    if (!isOffline) {
      try {
        // Generate Invoice
        const invoiceRes = await apiClient.post(`/payments/orders/${order.id}/invoice`);
        const invUrl = invoiceRes.data.invoice_url;
        
        // Fetch payment row and settle
        const payLogs = await apiClient.get(`/users/${user.id}/payments`);
        const pendingPay = payLogs.data.find(p => p.order_id === order.id);
        
        if (pendingPay) {
          await apiClient.put(`/payments/payments/${pendingPay.id}/mark-paid`, {
            reference_number: refNumber,
            payment_method: payMethod
          });
        }
        loadOrderDetails();
        setShowPayForm(false);
      } catch (e) {
        alert("Settlement processing failed");
      }
    } else {
      setOrder({ ...order, status: 'completed' });
      setShowPayForm(false);
      alert("Offline Mode: Order settled successfully. Invoice archived.");
    }
    setLoading(false);
  };

  if (!order) return <div style={{ padding: '40px', textAlign: 'center' }}>Loading transaction audit trail...</div>;

  return (
    <div className="animate-fade">
      {/* Top Header */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '32px' }}>
        <div>
          <button className="btn btn-secondary" onClick={() => setScreen(user.role === 'admin' ? 'admin' : 'dashboard')} style={{ marginBottom: '12px' }}>
            ◀ Dashboard
          </button>
          <h2 style={{ fontSize: '24px', fontWeight: '800', color: 'var(--dark)' }}>
            Trade Agreement Detail #{order.id.toString().substring(0, 8)}
          </h2>
          <p style={{ color: 'var(--gray)', fontSize: '13px', marginTop: '2px' }}>
            Status: <span className="badge badge-warning" style={{ fontSize: '11px' }}>{order.status.toUpperCase()}</span>
          </p>
        </div>
      </div>

      {/* Main Grid */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(360px, 1fr))', gap: '30px' }}>
        
        {/* Left Side: Parameters, Actions, Timeline */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: '30px' }}>
          
          {/* parameters */}
          <div className="card">
            <h3 style={{ fontSize: '15px', fontWeight: '800', color: 'var(--dark-soft)', marginBottom: '16px', textTransform: 'uppercase', letterSpacing: '0.5px' }}>
              Contract Parameters
            </h3>
            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '16px', fontSize: '14px' }}>
              <div>
                <span style={{ color: 'var(--gray)' }}>Product Quantity:</span>
                <p style={{ fontWeight: '700', marginTop: '2px' }}>{order.ordered_volume} {order.volume_unit}</p>
              </div>
              <div>
                <span style={{ color: 'var(--gray)' }}>Agreed Pricing:</span>
                <p style={{ fontWeight: '700', marginTop: '2px' }}>€{order.price_per_unit}/kg</p>
              </div>
              <div>
                <span style={{ color: 'var(--gray)' }}>Destination Address:</span>
                <p style={{ fontWeight: '700', marginTop: '2px' }}>{order.delivery_location_address || 'Central Hub'}</p>
              </div>
              <div>
                <span style={{ color: 'var(--gray)' }}>Total Agreement Value:</span>
                <p style={{ fontWeight: '800', color: 'var(--primary-hover)', marginTop: '2px', fontSize: '18px' }}>
                  €{(order.ordered_volume * order.price_per_unit).toFixed(2)}
                </p>
              </div>
            </div>

            {/* Negotiation options */}
            {(order.status === 'pending' || order.status === 'negotiating') && (
              <div style={{ display: 'flex', gap: '12px', marginTop: '24px', borderTop: '1px solid var(--border)', paddingTop: '20px' }}>
                {user.role === 'farmer' && order.status === 'pending' && (
                  <button className="btn btn-primary" onClick={handleAccept} style={{ flex: 1 }}>
                    ACCEPT ORDER
                  </button>
                )}
                
                {/* Proposed counter confirm */}
                {((user.role === 'farmer' && order.negotiation_history.slice(-1)[0]?.proposed_by === 'retailer') || 
                  (user.role === 'retailer' && order.negotiation_history.slice(-1)[0]?.proposed_by === 'farmer')) && (
                  <button className="btn btn-primary" onClick={handleConfirmProposed} style={{ flex: 1 }}>
                    CONFIRM COUNTER OFFER
                  </button>
                )}

                <button className="btn btn-secondary" onClick={() => setShowCounterForm(true)} style={{ flex: 1 }}>
                  🔄 COUNTER PROPOSAL
                </button>
              </div>
            )}
          </div>

          {/* Verification Gates (Dispatch & Arrival photo updates) */}
          <div className="card">
            <h3 style={{ fontSize: '15px', fontWeight: '800', color: 'var(--dark-soft)', marginBottom: '16px', textTransform: 'uppercase', letterSpacing: '0.5px' }}>
              Quality Verification Gates
            </h3>

            {/* Stage 1: Farmer Farm Dispatch Gate */}
            {order.status === 'accepted' && user.role === 'farmer' && (
              <form onSubmit={handleUploadFarmPhoto} style={{ marginBottom: '24px' }}>
                <label className="form-label">Upload Farm Dispatch Photo (Gate 1)</label>
                <div style={{ display: 'flex', gap: '12px', marginBottom: '8px', flexWrap: 'wrap' }}>
                  <button type="button" className="btn btn-secondary" onClick={() => startCamera(file => setFarmImage(file))} style={{ flex: 1 }}>
                    📷 TAKE PHOTO
                  </button>
                  <div style={{ flex: 1, position: 'relative', minWidth: '120px' }}>
                    <input 
                      type="file" 
                      accept="image/*"
                      className="form-control" 
                      style={{ position: 'absolute', top: 0, left: 0, opacity: 0, width: '100%', height: '100%', cursor: 'pointer', zIndex: 2 }}
                      onChange={e => setFarmImage(e.target.files[0])} 
                    />
                    <button type="button" className="btn btn-secondary" style={{ width: '100%' }}>
                      📁 GALLERY
                    </button>
                  </div>
                </div>
                {farmImage && (
                  <p style={{ fontSize: '13px', color: 'var(--primary-hover)', fontWeight: '600', marginBottom: '8px' }}>
                    ✓ Selected: {farmImage.name || "Camera_Capture.jpg"}
                  </p>
                )}
                <button type="submit" className="btn btn-primary" style={{ width: '100%' }} disabled={loading || !farmImage}>
                  RUN CV GRADEPILOT
                </button>
              </form>
            )}

            {/* Stage 2: Buyer Store Arrival Gate */}
            {order.status === 'quality_verified' && user.role === 'retailer' && (
              <form onSubmit={handleUploadDeliveryPhoto}>
                <label className="form-label">Upload Store Delivery Photo (Gate 2)</label>
                <div style={{ display: 'flex', gap: '12px', marginBottom: '8px', flexWrap: 'wrap' }}>
                  <button type="button" className="btn btn-secondary" onClick={() => startCamera(file => setDeliveryImage(file))} style={{ flex: 1 }}>
                    📷 TAKE PHOTO
                  </button>
                  <div style={{ flex: 1, position: 'relative', minWidth: '120px' }}>
                    <input 
                      type="file" 
                      accept="image/*"
                      className="form-control" 
                      style={{ position: 'absolute', top: 0, left: 0, opacity: 0, width: '100%', height: '100%', cursor: 'pointer', zIndex: 2 }}
                      onChange={e => setDeliveryImage(e.target.files[0])} 
                    />
                    <button type="button" className="btn btn-secondary" style={{ width: '100%' }}>
                      📁 GALLERY
                    </button>
                  </div>
                </div>
                {deliveryImage && (
                  <p style={{ fontSize: '13px', color: 'var(--primary-hover)', fontWeight: '600', marginBottom: '8px' }}>
                    ✓ Selected: {deliveryImage.name || "Camera_Capture.jpg"}
                  </p>
                )}
                <button type="submit" className="btn btn-primary" style={{ width: '100%' }} disabled={loading || !deliveryImage}>
                  RUN ARRIVAL ANALYSIS
                </button>
              </form>
            )}

            {/* Settle invoice trigger */}
            {order.status === 'delivered' && user.role === 'retailer' && (
              <div style={{ borderTop: '1px solid var(--border)', paddingTop: '20px' }}>
                <p style={{ fontSize: '13px', color: 'var(--gray)', marginBottom: '16px' }}>
                  ✓ Delivery inspection completed successfully. Produce checks matched standards.
                </p>
                <button className="btn btn-primary" onClick={() => setShowPayForm(true)} style={{ width: '100%' }}>
                  💳 SETTLE PAYMENT INVOICE
                </button>
              </div>
            )}
          </div>
        </div>

        {/* Right Side: CV Scorecards & Variance Audit */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: '30px' }}>
          
          {/* Dispute Warning Box */}
          {order.dispute_flag && (
            <div style={{ 
              backgroundColor: 'var(--danger-light)', 
              border: '1.5px solid var(--danger)', 
              borderRadius: 'var(--radius-md)', 
              padding: '20px', 
              color: 'var(--dark)'
            }}>
              <h4 style={{ color: 'var(--danger)', fontWeight: '800', fontSize: '15px' }}>🚨 COMPLIANCE ALARM TRIGGERED</h4>
              <p style={{ fontSize: '13px', marginTop: '6px', lineHeight: 1.5 }}>
                {order.dispute_reason}. Farm Grade: <b>{farmInsp?.quality_grade}</b> ({farmInsp?.quality_score}/100) vs Delivery Grade: <b>{delivInsp?.quality_grade}</b> ({delivInsp?.quality_score}/100). 
                Variance: <b>{order.quality_variance_percent?.toFixed(1)}%</b>. 
                Escalated to admin for arbitration.
              </p>
            </div>
          )}

          {/* Dual Scorecard panel */}
          {(farmInsp || delivInsp) && (
            <div className="card">
              <h3 style={{ fontSize: '15px', fontWeight: '800', color: 'var(--dark-soft)', marginBottom: '20px', textTransform: 'uppercase', letterSpacing: '0.5px' }}>
                Inspection Scorecards
              </h3>
              <div style={{ display: 'flex', flexDirection: 'column', gap: '20px' }}>
                {farmInsp && (
                  <div style={{ padding: '16px', backgroundColor: 'var(--primary-light)', borderRadius: 'var(--radius-sm)', border: '1px solid rgba(16, 185, 129, 0.2)' }}>
                    <div style={{ display: 'flex', justifyContent: 'space-between', fontWeight: '700' }}>
                      <span>🌾 DISPATCH (FARM) INSPECTION</span>
                      <span style={{ color: 'var(--primary-hover)' }}>GRADE {farmInsp.quality_grade} ({farmInsp.quality_score}/100)</span>
                    </div>
                  </div>
                )}
                {delivInsp && (
                  <div style={{ padding: '16px', backgroundColor: 'var(--gray-light)', borderRadius: 'var(--radius-sm)', border: '1px solid var(--border)' }}>
                    <div style={{ display: 'flex', justifyContent: 'space-between', fontWeight: '700' }}>
                      <span>🏢 ARRIVAL (RETAIL) INSPECTION</span>
                      <span style={{ color: order.dispute_flag ? 'var(--danger)' : 'var(--secondary)' }}>
                        GRADE {delivInsp.quality_grade} ({delivInsp.quality_score}/100)
                      </span>
                    </div>
                  </div>
                )}
              </div>
            </div>
          )}
        </div>
      </div>

      {/* Counter Offer Modal */}
      {showCounterForm && (
        <div className="glass-dark" style={{ position: 'fixed', top: 0, left: 0, right: 0, bottom: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', zIndex: 100 }}>
          <div className="card animate-fade" style={{ width: '450px', backgroundColor: 'var(--white)', color: 'var(--dark)' }}>
            <h3 style={{ fontSize: '18px', fontWeight: '800', marginBottom: '20px' }}>PROPOSE COUNTER OPTION</h3>
            <form onSubmit={handleCounterProposal}>
              <div className="form-group">
                <label className="form-label">Counter Volume (kg)</label>
                <input type="number" className="form-control" value={counterQty} onChange={e => setCounterQty(e.target.value)} required />
              </div>
              <div className="form-group">
                <label className="form-label">Counter Price (€/kg)</label>
                <input type="number" step="0.01" className="form-control" value={counterPrice} onChange={e => setCounterPrice(e.target.value)} required />
              </div>
              <div style={{ display: 'flex', gap: '12px', marginTop: '24px' }}>
                <button type="button" className="btn btn-secondary" onClick={() => setShowCounterForm(false)} style={{ flex: 1 }}>CANCEL</button>
                <button type="submit" className="btn btn-primary" style={{ flex: 1 }}>PROPOSE COUNTER</button>
              </div>
            </form>
          </div>
        </div>
      )}

      {/* Settle Invoice Payment Modal */}
      {showPayForm && (
        <div className="glass-dark" style={{ position: 'fixed', top: 0, left: 0, right: 0, bottom: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', zIndex: 100 }}>
          <div className="card animate-fade" style={{ width: '450px', backgroundColor: 'var(--white)', color: 'var(--dark)' }}>
            <h3 style={{ fontSize: '18px', fontWeight: '800', marginBottom: '20px' }}>SETTLE DIRECT CONTRACT</h3>
            <form onSubmit={handleProcessSettlement}>
              <div className="form-group">
                <label className="form-label">Payment Method</label>
                <select className="form-control" value={payMethod} onChange={e => setPayMethod(e.target.value)}>
                  <option value="bank_transfer">Direct Bank Transfer</option>
                  <option value="platform_mock">Simulated Wallet Transfer</option>
                </select>
              </div>
              <div className="form-group">
                <label className="form-label">Payment Reference / Reference ID</label>
                <input type="text" className="form-control" placeholder="e.g. TXN-10029348821" value={refNumber} onChange={e => setRefNumber(e.target.value)} required />
              </div>
              <div style={{ display: 'flex', gap: '12px', marginTop: '24px' }}>
                <button type="button" className="btn btn-secondary" onClick={() => setShowPayForm(false)} style={{ flex: 1 }}>CANCEL</button>
                <button type="submit" className="btn btn-primary" style={{ flex: 1 }}>SETTLE PAYMENT</button>
              </div>
            </form>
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
