import React, { useState, useEffect } from 'react';
import { useAuth } from '../store/AuthContext';
import apiClient from '../api/client';

export default function MessageCenter() {
  const { isOffline, user } = useAuth();
  
  const [conversations, setConversations] = useState([]);
  const [activePartner, setActivePartner] = useState(null);
  const [messages, setMessages] = useState([]);
  const [inputMsg, setInputMsg] = useState('');
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    loadConversations();
  }, [isOffline]);

  const loadConversations = async () => {
    setLoading(true);
    if (!isOffline) {
      try {
        const response = await apiClient.get('/messages/conversations');
        setConversations(response.data);
        if (response.data.length > 0) {
          selectConversation(response.data[0]);
        }
      } catch (err) {
        console.warn("Failed loading conversations, loading mock threads");
        loadMockConversations();
      } finally {
        setLoading(false);
      }
    } else {
      loadMockConversations();
      setLoading(false);
    }
  };

  const loadMockConversations = () => {
    const mockConvs = [
      { partner_id: 'mock-p-11', partner_name: 'Dairygold Representative', partner_role: 'aggregator', last_message: 'Hi, we will collect the milk contract tomorrow at 8 AM.', timestamp: new Date().toISOString() },
      { partner_id: 'mock-p-22', partner_name: 'Chef Michel (Limerick Bistro)', partner_role: 'restaurant', last_message: 'Is the plum tomato surplus listing still Grade A?', timestamp: new Date().toISOString() }
    ];
    setConversations(mockConvs);
    if (mockConvs.length > 0) {
      selectConversation(mockConvs[0]);
    }
  };

  const selectConversation = async (conv) => {
    setActivePartner(conv);
    if (!isOffline) {
      try {
        const response = await apiClient.get(`/messages/thread/${conv.partner_id}`);
        setMessages(response.data);
      } catch (err) {
        loadMockMessages(conv.partner_id);
      }
    } else {
      loadMockMessages(conv.partner_id);
    }
  };

  const loadMockMessages = (partnerId) => {
    if (partnerId === 'mock-p-11') {
      setMessages([
        { id: 'm1', sender_id: 'mock-p-11', recipient_id: user.id, message_text: 'Hi, we will collect the milk contract tomorrow at 8 AM.', created_at: new Date().toISOString() }
      ]);
    } else {
      setMessages([
        { id: 'm2', sender_id: user.id, recipient_id: 'mock-p-22', message_text: 'Hi Michel, yes! The Plum Tomatoes passed Grade A CV inspection with score 88.5.', created_at: new Date().toISOString() },
        { id: 'm3', sender_id: 'mock-p-22', recipient_id: user.id, message_text: 'Is the plum tomato surplus listing still Grade A?', created_at: new Date().toISOString() }
      ]);
    }
  };

  const handleSendMessage = async (e) => {
    e.preventDefault();
    if (!inputMsg.trim() || !activePartner) return;

    const payload = {
      recipient_id: activePartner.partner_id,
      message_text: inputMsg
    };

    if (!isOffline) {
      try {
        const response = await apiClient.post('/messages', payload);
        setMessages([...messages, response.data]);
        setInputMsg('');
      } catch (e) {
        alert("Failed to send message");
      }
    } else {
      setMessages([...messages, {
        id: `m-new-${Date.now()}`,
        sender_id: user.id,
        recipient_id: activePartner.partner_id,
        message_text: inputMsg,
        created_at: new Date().toISOString()
      }]);
      setInputMsg('');
    }
  };

  return (
    <div className="animate-fade" style={{ height: 'calc(100vh - 120px)', display: 'flex', gap: '30px' }}>
      
      {/* Conversations Left Panel */}
      <div className="card" style={{ width: '320px', padding: '16px', display: 'flex', flexDirection: 'column', height: '100%' }}>
        <h3 style={{ fontSize: '16px', fontWeight: '800', marginBottom: '20px', color: 'var(--dark-soft)' }}>
          Active Chats
        </h3>
        
        <div style={{ display: 'flex', flexDirection: 'column', gap: '10px', overflowY: 'auto', flex: 1 }}>
          {conversations.map(conv => (
            <button
              key={conv.partner_id}
              onClick={() => selectConversation(conv)}
              style={{
                width: '100%',
                textAlign: 'left',
                border: 'none',
                background: activePartner?.partner_id === conv.partner_id ? 'var(--primary-light)' : 'transparent',
                borderRadius: 'var(--radius-sm)',
                padding: '12px',
                cursor: 'pointer',
                transition: 'var(--transition)',
                borderLeft: activePartner?.partner_id === conv.partner_id ? '4px solid var(--primary)' : 'none'
              }}
            >
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '4px' }}>
                <span style={{ fontWeight: '700', fontSize: '14px', color: 'var(--dark)' }}>{conv.partner_name}</span>
                <span className="badge badge-info" style={{ fontSize: '8px' }}>{conv.partner_role}</span>
              </div>
              <p style={{ 
                fontSize: '12px', 
                color: 'var(--gray)', 
                overflow: 'hidden', 
                textOverflow: 'ellipsis', 
                whiteSpace: 'nowrap' 
              }}>
                {conv.last_message}
              </p>
            </button>
          ))}
        </div>
      </div>

      {/* Messages Right Thread Panel */}
      <div className="card" style={{ flex: 1, padding: '24px', display: 'flex', flexDirection: 'column', height: '100%' }}>
        {activePartner ? (
          <>
            {/* Header */}
            <div style={{ borderBottom: '1px solid var(--border)', paddingBottom: '16px', marginBottom: '20px' }}>
              <h4 style={{ fontWeight: '800', fontSize: '18px' }}>{activePartner.partner_name}</h4>
              <span style={{ fontSize: '12px', color: 'var(--gray)' }}>Role: {activePartner.partner_role.toUpperCase()}</span>
            </div>

            {/* Chat Thread */}
            <div style={{ flex: 1, overflowY: 'auto', display: 'flex', flexDirection: 'column', gap: '16px', paddingRight: '10px', marginBottom: '20px' }}>
              {messages.map(m => {
                const isMe = m.sender_id === user.id;
                return (
                  <div 
                    key={m.id} 
                    style={{ 
                      alignSelf: isMe ? 'flex-end' : 'flex-start',
                      maxWidth: '70%',
                      backgroundColor: isMe ? 'var(--primary)' : 'var(--gray-light)',
                      color: isMe ? 'var(--white)' : 'var(--dark)',
                      padding: '12px 16px',
                      borderRadius: isMe ? '16px 16px 2px 16px' : '16px 16px 16px 2px',
                      boxShadow: 'var(--shadow-sm)',
                      position: 'relative'
                    }}
                  >
                    <p style={{ fontSize: '14px' }}>{m.message_text}</p>
                    <span style={{ 
                      display: 'block', 
                      fontSize: '9px', 
                      color: isMe ? 'rgba(255,255,255,0.7)' : 'var(--gray)', 
                      marginTop: '4px',
                      textAlign: 'right' 
                    }}>
                      {new Date(m.created_at).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                    </span>
                  </div>
                );
              })}
            </div>

            {/* Compose Input */}
            <form onSubmit={handleSendMessage} style={{ display: 'flex', gap: '12px', borderTop: '1px solid var(--border)', paddingTop: '20px' }}>
              <input
                type="text"
                className="form-control"
                placeholder="Type your message..."
                value={inputMsg}
                onChange={e => setInputMsg(e.target.value)}
                style={{ flex: 1 }}
                required
              />
              <button type="submit" className="btn btn-primary" style={{ padding: '0 24px' }}>
                SEND MESSAGE
              </button>
            </form>
          </>
        ) : (
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', height: '100%', color: 'var(--gray)' }}>
            Select an active chat conversation to view thread.
          </div>
        )}
      </div>
    </div>
  );
}
