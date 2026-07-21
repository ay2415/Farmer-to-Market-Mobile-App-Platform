import React from 'react';
import { AuthProvider, useAuth } from './store/AuthContext';
import Layout from './components/Layout';

// Import Page Views
import Login from './pages/Login';
import Register from './pages/Register';
import FarmerDashboard from './pages/FarmerDashboard';
import BrowseProducts from './pages/BrowseProducts';
import OrderDetail from './pages/OrderDetail';
import AdminDashboard from './pages/AdminDashboard';
import MessageCenter from './pages/MessageCenter';

function MainRouter() {
  const { user, screen } = useAuth();

  if (!user) {
    if (screen === 'register') return <Register />;
    return <Login />;
  }

  const renderScreen = () => {
    switch (screen) {
      case 'dashboard':
        if (user.role === 'farmer') return <FarmerDashboard />;
        return <BrowseProducts />;
      case 'browse':
        return <BrowseProducts />;
      case 'order_detail':
        return <OrderDetail />;
      case 'admin':
        return <AdminDashboard />;
      case 'messages':
        return <MessageCenter />;
      default:
        return <BrowseProducts />;
    }
  };

  return <Layout>{renderScreen()}</Layout>;
}

export default function App() {
  return (
    <AuthProvider>
      <MainRouter />
    </AuthProvider>
  );
}
