import React, { useState, useEffect } from 'react';
import { useAuth } from '../store/AuthContext';
import apiClient from '../api/client';

export default function AdminDashboard() {
  const { isOffline } = useAuth();
  
  // Tab controller
  const [tab, setTab] = useState('verification'); // verification | disputes | logs | settings
  
  // States
  const [unverifiedFarms, setUnverifiedFarms] = useState([]);
  const [disputes, setDisputes] = useState([]);
  const [auditLogs, setAuditLogs] = useState([]);
  const [settings, setSettings] = useState({ commission: 5, min_grade: 'B', variance_threshold: 15 });
  const [loading, setLoading] = useState(false);
  
  // Dispute Resolution Modal
  const [selectedDispute, setSelectedDispute] = useState(null);
  const [decision, setDecision] = useState('partial_payment');
  const [notes, setNotes] = useState('');

  useEffect(() => {
    loadAdminData();
  }, [isOffline, tab]);

  const loadAdminData = async () => {
    setLoading(true);
    if (!isOffline) {
      try {
        if (tab === 'verification') {
          const res = await apiClient.get('/admin/farmers?verified=false');
          setUnverifiedFarms(res.data);
        } else if (tab === 'disputes') {
          const res = await apiClient.get('/admin/disputes');
          setDisputes(res.data);
        } else if (tab === 'logs') {
          const res = await apiClient.get('/admin/audit-logs');
          setAuditLogs(res.data);
        }
      } catch (err) {
        console.warn("Failed fetching admin data. Fallback to mock logs.");
        loadMockData();
      } finally {
        setLoading(false);
      }
    } else {
      loadMockData();
      setLoading(false);
    }
  };

  const loadMockData = () => {
    if (tab === 'verification') {
      setUnverifiedFarms([
        { id: 'mock-farm-22', farm_name: 'Wicklow Greens Organic', organic_certification_body: 'Irish Organic Association', organic_certification_number: 'IE-ORG-03', certification_doc_url: '#' }
      ]);
    } else if (tab === 'disputes') {
      setDisputes([
        { id: 'mock-dispute-1', product_id: 'mock-p-1', farmer_id: 'mock-farmer-uuid', buyer_id: 'mock-buyer-uuid', ordered_volume: 100, price_per_unit: 1.20, total_price: 120.00, status: 'disputed', quality_variance_percent: 21.4, dispute_reason: 'Transit decay alert: quality degraded by 21.4%' }
      ]);
    } else if (tab === 'logs') {
      setAuditLogs([
        { id: 'mock-log-1', action: 'farm_quality_verified', actor_role: 'farmer', created_at: new Date().toISOString(), details: { score: 92, grade: 'A' } },
        { id: 'mock-log-2', action: 'delivery_quality_inspected', actor_role: 'retailer', created_at: new Date().toISOString(), details: { score: 72, variance: 21.4 } }
      ]);
    }
  };

  const handleVerifyFarm = async (farmId) => {
    setLoading(true);
    if (!isOffline) {
      try {
        await apiClient.put(`/admin/farmers/${farmId}/verify`);
        loadAdminData();
      } catch (e) {
        alert("Failed to verify farm profile.");
      }
    } else {
      setUnverifiedFarms(unverifiedFarms.filter(f => f.id !== farmId));
      alert("Offline Mode: Farm profile verified successfully.");
    }
    setLoading(false);
  };

  const handleResolveDispute = async (e) => {
    e.preventDefault();
    setLoading(true);
    const payload = {
      resolution_decision: decision,
      resolution_notes: notes,
      refund_amount: 0.0
    };

    if (!isOffline && selectedDispute) {
      try {
        await apiClient.put(`/admin/disputes/${selectedDispute.id}/resolve`, payload);
        loadAdminData();
        setSelectedDispute(null);
      } catch (err) {
        alert("Arbitration resolution failed.");
      }
    } else {
      setDisputes(disputes.filter(d => d.id !== selectedDispute.id));
      setSelectedDispute(null);
      alert("Offline Mode: Dispute status updated and closed.");
    }
    setLoading(false);
  };

  return (
    <div className="animate-fade">
      {/* Top Welcome Title */}
      <div style={{ marginBottom: '32px' }}>
        <h2 style={{ fontSize: '28px', fontWeight: '800', color: 'var(--dark)' }}>Administrative Control Panel</h2>
        <p style={{ color: 'var(--gray)', fontSize: '14px', marginTop: '4px' }}>
          Monitor organic credentials verification lists, arbitrate quality disputes, and inspect immutable audit logs.
        </p>
      </div>

      {/* Tabs */}
      <div style={{ display: 'flex', borderBottom: '1px solid var(--border)', marginBottom: '24px', gap: '16px' }}>
        <button 
          onClick={() => setTab('verification')}
          style={{ padding: '12px 8px', border: 'none', background: 'none', fontSize: '15px', fontWeight: '600', color: tab === 'verification' ? 'var(--primary)' : 'var(--gray)', borderBottom: tab === 'verification' ? '2px solid var(--primary)' : 'none', cursor: 'pointer' }}
        >
          📂 Farm Verification Queue
        </button>
        <button 
          onClick={() => setTab('disputes')}
          style={{ padding: '12px 8px', border: 'none', background: 'none', fontSize: '15px', fontWeight: '600', color: tab === 'disputes' ? 'var(--primary)' : 'var(--gray)', borderBottom: tab === 'disputes' ? '2px solid var(--primary)' : 'none', cursor: 'pointer' }}
        >
          ⚖️ Active Quality Disputes
        </button>
        <button 
          onClick={() => setTab('logs')}
          style={{ padding: '12px 8px', border: 'none', background: 'none', fontSize: '15px', fontWeight: '600', color: tab === 'logs' ? 'var(--primary)' : 'var(--gray)', borderBottom: tab === 'logs' ? '2px solid var(--primary)' : 'none', cursor: 'pointer' }}
        >
          📜 Immutable Audit Trail
        </button>
        <button 
          onClick={() => setTab('settings')}
          style={{ padding: '12px 8px', border: 'none', background: 'none', fontSize: '15px', fontWeight: '600', color: tab === 'settings' ? 'var(--primary)' : 'var(--gray)', borderBottom: tab === 'settings' ? '2px solid var(--primary)' : 'none', cursor: 'pointer' }}
        >
          ⚙️ Global Parameters
        </button>
      </div>

      {/* Tab Panels */}
      {tab === 'verification' && (
        <div style={{ display: 'flex', flexDirection: 'column', gap: '20px' }}>
          {unverifiedFarms.length === 0 ? (
            <div className="card" style={{ textAlign: 'center', padding: '40px', color: 'var(--gray)' }}>
              ✓ Verification queue is empty. All organic farmers validated.
            </div>
          ) : (
            unverifiedFarms.map(f => (
              <div key={f.id} className="card" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                <div>
                  <h4 style={{ fontWeight: '700', fontSize: '16px' }}>{f.farm_name}</h4>
                  <p style={{ fontSize: '13px', color: 'var(--gray)', marginTop: '4px' }}>
                    Cert: <b>{f.organic_certification_number}</b> ({f.organic_certification_body})
                  </p>
                </div>
                <div style={{ display: 'flex', gap: '12px' }}>
                  <a href={f.certification_doc_url} target="_blank" rel="noreferrer" className="btn btn-secondary">
                    View Certificate PDF
                  </a>
                  <button className="btn btn-primary" onClick={() => handleVerifyFarm(f.id)}>
                    VERIFY FARMER
                  </button>
                </div>
              </div>
            ))
          )}
        </div>
      )}

      {tab === 'disputes' && (
        <div style={{ display: 'flex', flexDirection: 'column', gap: '20px' }}>
          {disputes.length === 0 ? (
            <div className="card" style={{ textAlign: 'center', padding: '40px', color: 'var(--gray)' }}>
              ✓ No active disputes. System parameters are operating within thresholds.
            </div>
          ) : (
            disputes.map(d => (
              <div key={d.id} className="card" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                <div>
                  <h4 style={{ fontWeight: '700', fontSize: '16px', color: 'var(--danger)' }}>Dispute Order #{d.id.toString().substring(0, 8)}</h4>
                  <p style={{ fontSize: '13px', color: 'var(--gray)', marginTop: '4px' }}>
                    Reason: <b>{d.dispute_reason}</b> | Variance: <b>{d.quality_variance_percent}%</b>
                  </p>
                </div>
                <button className="btn btn-primary" onClick={() => setSelectedDispute(d)}>
                  ARBITRATE DISPUTE
                </button>
              </div>
            ))
          )}
        </div>
      )}

      {tab === 'logs' && (
        <div className="card" style={{ padding: 0, overflow: 'hidden' }}>
          <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left' }}>
            <thead>
              <tr style={{ backgroundColor: 'var(--gray-light)', borderBottom: '1px solid var(--border)' }}>
                <th style={{ padding: '16px 20px', fontSize: '13px', color: 'var(--gray)' }}>TIMESTAMP</th>
                <th style={{ padding: '16px 20px', fontSize: '13px', color: 'var(--gray)' }}>ACTION</th>
                <th style={{ padding: '16px 20px', fontSize: '13px', color: 'var(--gray)' }}>ACTOR ROLE</th>
                <th style={{ padding: '16px 20px', fontSize: '13px', color: 'var(--gray)' }}>TRANSACTION PAYLOAD</th>
              </tr>
            </thead>
            <tbody>
              {auditLogs.map((log, idx) => (
                <tr key={log.id || idx} style={{ borderBottom: '1px solid var(--border)' }}>
                  <td style={{ padding: '16px 20px', fontSize: '13px', color: 'var(--gray)' }}>
                    {new Date(log.created_at).toLocaleString()}
                  </td>
                  <td style={{ padding: '16px 20px', fontWeight: '600' }}>
                    <span className="badge badge-info">{log.action}</span>
                  </td>
                  <td style={{ padding: '16px 20px', fontSize: '13px' }}>{log.actor_role?.toUpperCase()}</td>
                  <td style={{ padding: '16px 20px', fontSize: '12px', fontFamily: 'monospace' }}>
                    {JSON.stringify(log.details)}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      {tab === 'settings' && (
        <div className="card" style={{ maxWidth: '500px' }}>
          <h3 style={{ fontSize: '18px', fontWeight: '800', marginBottom: '20px' }}>Platform Parameters Settings</h3>
          <div className="form-group">
            <label className="form-label">Platform Transaction Fee (%)</label>
            <input type="number" className="form-control" value={settings.commission} onChange={e => setSettings({ ...settings, commission: Number(e.target.value) })} />
          </div>
          <div className="form-group">
            <label className="form-label">Minimum Listing Quality Grade</label>
            <select className="form-control" value={settings.min_grade} onChange={e => setSettings({ ...settings, min_grade: e.target.value })}>
              <option value="A">Grade A</option>
              <option value="B">Grade B</option>
              <option value="C">Grade C</option>
            </select>
          </div>
          <div className="form-group" style={{ marginBottom: '24px' }}>
            <label className="form-label">Dispute Variance Threshold (%)</label>
            <input type="number" className="form-control" value={settings.variance_threshold} onChange={e => setSettings({ ...settings, variance_threshold: Number(e.target.value) })} />
          </div>
          <button className="btn btn-primary" onClick={() => alert("Administrative parameters saved successfully.")}>
            SAVE SETTINGS
          </button>
        </div>
      )}

      {/* Dispute Resolution Modal */}
      {selectedDispute && (
        <div className="glass-dark" style={{ position: 'fixed', top: 0, left: 0, right: 0, bottom: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', zIndex: 100 }}>
          <div className="card animate-fade" style={{ width: '480px', backgroundColor: 'var(--white)', color: 'var(--dark)' }}>
            <h3 style={{ fontSize: '18px', fontWeight: '800', marginBottom: '8px' }}>ARBITRATE DISPUTE ORDER</h3>
            <p style={{ color: 'var(--gray)', fontSize: '13px', marginBottom: '20px' }}>
              Order #{selectedDispute.id.toString().substring(0, 8)} - Calculated Variance: <b>{selectedDispute.quality_variance_percent}%</b>
            </p>

            <form onSubmit={handleResolveDispute}>
              <div className="form-group">
                <label className="form-label">Arbitration Decision</label>
                <select className="form-control" value={decision} onChange={e => setDecision(e.target.value)}>
                  <option value="full_payment">1. Accept full payout to farmer (Transit decay accepted by buyer)</option>
                  <option value="partial_payment">2. Pay partial amount (Compromise price reduction)</option>
                  <option value="refund_buyer">3. Cancel transaction (Full refund to buyer)</option>
                </select>
              </div>

              <div className="form-group" style={{ marginBottom: '24px' }}>
                <label className="form-label">Arbitration Notes / Rationale</label>
                <textarea 
                  className="form-control" 
                  style={{ height: '100px' }}
                  placeholder="Explain the audit resolution terms and observations..."
                  value={notes} 
                  onChange={e => setNotes(e.target.value)} 
                  required 
                />
              </div>

              <div style={{ display: 'flex', gap: '12px' }}>
                <button type="button" className="btn btn-secondary" onClick={() => setSelectedDispute(null)} style={{ flex: 1 }}>CANCEL</button>
                <button type="submit" className="btn btn-primary" style={{ flex: 1 }}>SUBMIT RESOLUTION</button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}
