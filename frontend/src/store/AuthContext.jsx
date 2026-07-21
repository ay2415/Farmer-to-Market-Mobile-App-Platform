import React, { createContext, useContext, useState, useEffect } from 'react';
import apiClient from '../api/client';

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null);
  const [token, setToken] = useState(null);
  const [screen, setScreen] = useState('login'); // login | register | dashboard | browse | order_detail | admin | messages
  const [isOffline, setIsOffline] = useState(false);
  const [loading, setLoading] = useState(false);
  
  // Active trade flow parameters
  const [selectedProductId, setSelectedProductId] = useState(null);
  const [activeOrderId, setActiveOrderId] = useState(null);
  const [chatPartnerId, setChatPartnerId] = useState(null);

  useEffect(() => {
    const savedToken = localStorage.getItem('token');
    const savedUser = localStorage.getItem('user');
    if (savedToken && savedUser) {
      setToken(savedToken);
      const parsedUser = JSON.parse(savedUser);
      setUser(parsedUser);
      setScreen(parsedUser.role === 'admin' ? 'admin' : 'dashboard');
    }
  }, []);

  const login = async (email, password) => {
    setLoading(true);
    try {
      const response = await apiClient.post('/auth/login', { email, password });
      const { access_token, user: userData } = response.data;
      
      localStorage.setItem('token', access_token);
      localStorage.setItem('user', JSON.stringify(userData));
      
      setToken(access_token);
      setUser(userData);
      setIsOffline(false);
      
      setScreen(userData.role === 'admin' ? 'admin' : 'dashboard');
    } catch (error) {
      console.warn("Backend auth failed. Launching Offline Prototype Mode.");
      
      // Offline fallback credentials mapping
      let role = 'farmer';
      let name = 'John Farmer';
      
      if (email.includes('buyer') || email.includes('retailer')) {
        role = 'retailer';
        name = 'Supermarket Dublin';
      } else if (email.includes('admin')) {
        role = 'admin';
        name = 'Admin Officer';
      } else if (email.includes('transport')) {
        role = 'transport';
        name = 'Delivery Driver';
      }
      
      const mockUser = { id: 'mock-uuid-1234', email, role, name, verified: true };
      setUser(mockUser);
      setToken('mock-jwt-token');
      setIsOffline(true);
      setScreen(role === 'admin' ? 'admin' : 'dashboard');
    } finally {
      setLoading(false);
    }
  };

  const register = async (email, password, role, name, phone) => {
    setLoading(true);
    try {
      const response = await apiClient.post('/auth/register', { email, password, role, name, phone });
      return response.data; // contains user_id and verification message
    } catch (error) {
      // Offline fallback
      return { id: 'mock-uuid-1234', message: 'Offline Mode: Registration logged successfully. Verify OTP to continue.' };
    } finally {
      setLoading(false);
    }
  };

  const verifyOtp = async (userId, otp) => {
    setLoading(true);
    try {
      const response = await apiClient.post('/auth/verify-otp', { user_id: userId, otp });
      return response.data;
    } catch (error) {
      return { message: 'Offline Verification Successful' };
    } finally {
      setLoading(false);
    }
  };

  const logout = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    setUser(null);
    setToken(null);
    setScreen('login');
    setIsOffline(false);
    setSelectedProductId(null);
    setActiveOrderId(null);
    setChatPartnerId(null);
  };

  return (
    <AuthContext.Provider value={{
      user,
      token,
      screen,
      setScreen,
      isOffline,
      loading,
      login,
      register,
      verifyOtp,
      logout,
      selectedProductId,
      setSelectedProductId,
      activeOrderId,
      setActiveOrderId,
      chatPartnerId,
      setChatPartnerId
    }}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  return useContext(AuthContext);
}
