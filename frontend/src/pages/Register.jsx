import React, { useState } from 'react';
import { useAuth } from '../store/AuthContext';

export default function Register() {
  const { register, verifyOtp, loading, setScreen } = useAuth();
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [name, setName] = useState('');
  const [phone, setPhone] = useState('');
  const [role, setRole] = useState('farmer'); // default
  
  // Registration state
  const [step, setStep] = useState(1); // 1 = Registration, 2 = OTP verification
  const [userId, setUserId] = useState(null);
  const [otp, setOtp] = useState('');
  const [error, setError] = useState('');
  const [infoMsg, setInfoMsg] = useState('');

  const handleRegisterSubmit = async (e) => {
    e.preventDefault();
    setError('');
    try {
      const data = await register(email, password, role, name, phone);
      setUserId(data.id);
      setInfoMsg(data.message || 'OTP code is sent!');
      setStep(2); // Proceed to OTP
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to register account');
    }
  };

  const handleOtpSubmit = async (e) => {
    e.preventDefault();
    setError('');
    try {
      await verifyOtp(userId, otp);
      alert('Verification successful! You can now log in.');
      setScreen('login');
    } catch (err) {
      setError(err.response?.data?.detail || 'Invalid verification OTP code');
    }
  };

  return (
    <div className="auth-wrapper">
      <div className="auth-card animate-fade">
        <div style={{ textAlign: 'center', marginBottom: '24px' }}>
          <span style={{ fontSize: '40px' }}>🌱</span>
          <h2 style={{ fontSize: '22px', fontWeight: '800', color: 'var(--dark)' }}>
            {step === 1 ? 'CREATE ACCOUNT' : 'VERIFY IDENTITY'}
          </h2>
          <p style={{ color: 'var(--gray)', fontSize: '13px' }}>
            {step === 1 ? 'Join the multi-channel organic network' : 'Enter the default security OTP code'}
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
            fontWeight: '600'
          }}>
            ⚠️ {error}
          </div>
        )}

        {infoMsg && step === 2 && (
          <div style={{ 
            backgroundColor: 'var(--primary-light)', 
            color: 'var(--secondary)', 
            padding: '12px', 
            borderRadius: 'var(--radius-sm)', 
            fontSize: '13px', 
            marginBottom: '20px', 
            fontWeight: '600',
            border: '1px solid rgba(16, 185, 129, 0.2)'
          }}>
            💡 {infoMsg}
          </div>
        )}

        {step === 1 ? (
          <form onSubmit={handleRegisterSubmit}>
            <div className="form-group">
              <label className="form-label">Full Name</label>
              <input
                type="text"
                className="form-control"
                placeholder="e.g. John Farmer"
                value={name}
                onChange={(e) => setName(e.target.value)}
                required
              />
            </div>

            <div className="form-group">
              <label className="form-label">Email Address</label>
              <input
                type="email"
                className="form-control"
                placeholder="e.g. user@gmail.com"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                required
              />
            </div>

            <div className="form-group">
              <label className="form-label">Phone Number</label>
              <input
                type="text"
                className="form-control"
                placeholder="e.g. +353891234567"
                value={phone}
                onChange={(e) => setPhone(e.target.value)}
              />
            </div>

            <div className="form-group">
              <label className="form-label">System Role</label>
              <select
                className="form-control"
                value={role}
                onChange={(e) => setRole(e.target.value)}
              >
                <option value="farmer">Organic Farmer 🚜</option>
                <option value="retailer">Shop/Retailer 🛒</option>
                <option value="restaurant">Restaurant Chef 🍳</option>
                <option value="institution">School / Hospital 🏢</option>
                <option value="consumer">Direct Consumer 🏡</option>
                <option value="transport">Logistics Driver 🚚</option>
              </select>
            </div>

            <div className="form-group" style={{ marginBottom: '24px' }}>
              <label className="form-label">Password</label>
              <input
                type="password"
                className="form-control"
                placeholder="Minimum 6 characters"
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
              {loading ? 'Creating...' : 'REGISTER ACCOUNT'}
            </button>
          </form>
        ) : (
          <form onSubmit={handleOtpSubmit}>
            <div className="form-group" style={{ marginBottom: '24px' }}>
              <label className="form-label">Verification OTP Code</label>
              <input
                type="text"
                className="form-control"
                placeholder="e.g. 123456"
                value={otp}
                onChange={(e) => setOtp(e.target.value)}
                required
                style={{ textAlign: 'center', fontSize: '24px', letterSpacing: '8px', fontWeight: '700' }}
              />
            </div>

            <button 
              type="submit" 
              className="btn btn-primary" 
              style={{ width: '100%', padding: '14px', borderRadius: 'var(--radius-md)' }}
              disabled={loading}
            >
              {loading ? 'Verifying...' : 'VERIFY AND REGISTER'}
            </button>
          </form>
        )}

        <div style={{ textAlign: 'center', marginTop: '24px' }}>
          <p style={{ color: 'var(--gray)', fontSize: '14px' }}>
            Already have an account?{' '}
            <a 
              href="#" 
              onClick={(e) => { e.preventDefault(); setScreen('login'); }}
              style={{ color: 'var(--primary)', fontWeight: '600', textDecoration: 'none' }}
            >
              Log In
            </a>
          </p>
        </div>
      </div>
    </div>
  );
}
