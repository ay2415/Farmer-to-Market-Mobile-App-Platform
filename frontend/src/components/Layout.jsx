import React from 'react';
import { useAuth } from '../store/AuthContext';

export default function Layout({ children }) {
  const { user, logout, screen, setScreen, isOffline } = useAuth();

  if (!user) return <>{children}</>;

  const getRoleBadgeColor = () => {
    switch (user.role) {
      case 'farmer': return 'badge-success';
      case 'admin': return 'badge-danger';
      case 'transport': return 'badge-warning';
      default: return 'badge-info';
    }
  };

  return (
    <div className="app-container">
      {/* Sidebar Nav */}
      <aside className="sidebar">
        <div style={{ display: 'flex', alignItems: 'center', gap: '10px', marginBottom: '40px' }}>
          <span style={{ fontSize: '32px' }}>🌾</span>
          <div>
            <h1 style={{ fontSize: '16px', fontWeight: '800', letterSpacing: '0.5px' }}>ORGANIC CORE</h1>
            <span className={`badge ${getRoleBadgeColor()}`} style={{ fontSize: '9px', padding: '2px 6px', marginTop: '2px' }}>
              {user.role.toUpperCase()}
            </span>
          </div>
        </div>

        <nav style={{ display: 'flex', flex2: 1, flexDirection: 'column', gap: '8px' }}>
          {user.role !== 'admin' && (
            <button 
              className={`btn ${screen === 'dashboard' ? 'btn-primary' : 'btn-secondary'}`}
              onClick={() => setScreen('dashboard')}
              style={{ justifyContent: 'flex-start', width: '100%', border: 'none', background: screen === 'dashboard' ? 'var(--primary)' : 'transparent', color: screen === 'dashboard' ? 'var(--white)' : 'rgba(255,255,255,0.7)' }}
            >
              📊 Dashboard
            </button>
          )}

          {user.role === 'admin' && (
            <button 
              className={`btn ${screen === 'admin' ? 'btn-primary' : 'btn-secondary'}`}
              onClick={() => setScreen('admin')}
              style={{ justifyContent: 'flex-start', width: '100%', border: 'none', background: screen === 'admin' ? 'var(--primary)' : 'transparent', color: screen === 'admin' ? 'var(--white)' : 'rgba(255,255,255,0.7)' }}
            >
              ⚙️ Admin Panel
            </button>
          )}

          {user.role !== 'transport' && (
            <button 
              className={`btn ${screen === 'browse' ? 'btn-primary' : 'btn-secondary'}`}
              onClick={() => setScreen('browse')}
              style={{ justifyContent: 'flex-start', width: '100%', border: 'none', background: screen === 'browse' ? 'var(--primary)' : 'transparent', color: screen === 'browse' ? 'var(--white)' : 'rgba(255,255,255,0.7)' }}
            >
              🔎 Search Listings
            </button>
          )}

          <button 
            className={`btn ${screen === 'messages' ? 'btn-primary' : 'btn-secondary'}`}
            onClick={() => setScreen('messages')}
            style={{ justifyContent: 'flex-start', width: '100%', border: 'none', background: screen === 'messages' ? 'var(--primary)' : 'transparent', color: screen === 'messages' ? 'var(--white)' : 'rgba(255,255,255,0.7)' }}
          >
            💬 Chat Messages
          </button>
        </nav>

        <div style={{ marginTop: 'auto', paddingTop: '20px', borderTop: '1px solid rgba(255,255,255,0.1)' }}>
          <div style={{ marginBottom: '16px', fontSize: '13px' }}>
            <p style={{ fontWeight: '600', color: 'var(--white)', overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}>{user.name}</p>
            <p style={{ color: 'rgba(255,255,255,0.5)', fontSize: '11px' }}>{user.email}</p>
          </div>
          
          {isOffline && (
            <div style={{ 
              backgroundColor: 'rgba(245, 158, 11, 0.15)', 
              color: 'var(--accent)', 
              fontSize: '11px', 
              padding: '6px 10px', 
              borderRadius: 'var(--radius-sm)', 
              marginBottom: '12px',
              fontWeight: '600',
              textAlign: 'center',
              border: '1px solid rgba(245, 158, 11, 0.3)'
            }}>
              🔌 Offline Prototype Mode
            </div>
          )}

          <button 
            className="btn btn-secondary" 
            onClick={logout}
            style={{ width: '100%', justifyContent: 'center', backgroundColor: 'rgba(255,255,255,0.05)', color: 'var(--white)', border: 'none' }}
          >
            🚪 Log Out
          </button>
        </div>
      </aside>

      {/* Main Workspace */}
      <main className="main-content">
        {children}
      </main>
    </div>
  );
}
