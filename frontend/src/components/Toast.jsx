import React, { useEffect } from 'react';
import { AlertCircle, CheckCircle2, X } from 'lucide-react';
import './Toast.css';

export default function Toast({ message, type = 'error', onClose }) {
  useEffect(() => {
    if (!message) return;
    const timer = setTimeout(() => {
      onClose();
    }, 4500);
    return () => clearTimeout(timer);
  }, [message, onClose]);

  if (!message) return null;

  return (
    <div className={`toast-notification toast-${type} animate-slide-up`}>
      <div className="toast-icon-wrap">
        {type === 'error' ? <AlertCircle size={18} /> : <CheckCircle2 size={18} />}
      </div>
      <span className="toast-message">{message}</span>
      <button className="toast-close-btn" onClick={onClose} type="button">
        <X size={16} />
      </button>
    </div>
  );
}
