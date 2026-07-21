import React, { useState } from 'react';
import { useAuth } from '../store/AuthContext';

export default function Login() {
  const { login, loading, setScreen } = useAuth();
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    try {
      await login(email, password);
    } catch (err) {
      setError(err.response?.data?.detail || 'Invalid email or password');
    }
  };

  return (
    <div className="auth-wrapper">
      <div className="auth-card animate-fade">
        <div style={{ textAlign: 'center', marginBottom: '30px' }}>
          <span style={{ fontSize: '48px' }}>🌾</span>
          <h2 style={{ fontSize: '24px', fontWeight: '800', color: 'var(--dark)', marginTop: '10px' }}>
            ORGANIC SURPLUS
          </h2>
          <p style={{ color: 'var(--gray)', fontSize: '13px', marginTop: '4px' }}>
            Multi-Channel Coordination & CV Gated Direct Trade
          </p>
        </div>

        {error && (
          <div style={{ 
            backgroundColor: 'var(--danger-light)', 
            color: 'var(--danger)', 
            padding: '12px', 
            borderRadius: 'var(--radius-sm)', 
            fontSize: '13px', 
            marginBottom: '20px', 
            fontWeight: '600',
            border: '1px solid rgba(239, 68, 68, 0.2)'
          }}>
            ⚠️ {error}
          </div>
        )}

        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label className="form-label">Email Address</label>
            <input
              type="email"
              className="form-control"
              placeholder="e.g. farmer@gmail.com"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              required
            />
          </div>

          <div className="form-group" style={{ marginBottom: '30px' }}>
            <label className="form-label">Password</label>
            <input
              type="password"
              className="form-control"
              placeholder="••••••••"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              required
            />
          </div>

          <button 
            type="submit" 
            className="btn btn-primary" 
            style={{ width: '100%', padding: '14px', borderRadius: 'var(--radius-md)' }}
            disabled={loading}
          >
            {loading ? 'Authenticating...' : 'LOG IN TO PLATFORM'}
          </button>
        </form>

        <div style={{ textAlign: 'center', marginTop: '24px' }}>
          <p style={{ color: 'var(--gray)', fontSize: '14px' }}>
            Don't have an account?{' '}
            <a 
              href="#" 
              onClick={(e) => { e.preventDefault(); setScreen('register'); }}
              style={{ color: 'var(--primary)', fontWeight: '600', textDecoration: 'none' }}
            >
              Sign Up
            </a>
          </p>
        </div>
      </div>
    </div>
  );
}
