import React from 'react';
import { BookOpen, HelpCircle, Calendar, Sparkles, Compass } from 'lucide-react';
import './Navbar.css';

export default function Navbar({ activeTab, setActiveTab, apiStatus }) {
  return (
    <header className="navbar-header">
      <div className="container navbar-container">
        {/* Brand Logo */}
        <button
          className="navbar-brand"
          onClick={() => setActiveTab('study')}
          type="button"
          aria-label="StudyPilot home"
        >
          <span className="logo-icon-wrap">
            <Compass className="logo-icon" />
          </span>
          <span className="logo-text-wrap">
            <span className="logo-title">Study<span className="logo-highlight">Pilot</span></span>
          </span>
        </button>

        {/* Center Nav Links */}
        <nav className="navbar-nav" aria-label="Main navigation">
          <button
            className={`nav-btn ${activeTab === 'study' ? 'active' : ''}`}
            onClick={() => setActiveTab('study')}
            type="button"
            aria-current={activeTab === 'study' ? 'page' : undefined}
          >
            <BookOpen size={17} />
            <span>Study</span>
          </button>

          <button
            className={`nav-btn ${activeTab === 'quiz' ? 'active' : ''}`}
            onClick={() => setActiveTab('quiz')}
            type="button"
            aria-current={activeTab === 'quiz' ? 'page' : undefined}
          >
            <HelpCircle size={17} />
            <span>Quiz</span>
          </button>

          <button
            className={`nav-btn ${activeTab === 'revision' ? 'active' : ''}`}
            onClick={() => setActiveTab('revision')}
            type="button"
            aria-current={activeTab === 'revision' ? 'page' : undefined}
          >
            <Calendar size={17} />
            <span>Revision</span>
          </button>
        </nav>

        {/* Right Side Status Pill */}
        <div className="navbar-right">
          <div className="companion-badge">
            <Sparkles size={14} className="sparkle-icon" />
            <span className="companion-text">AI Study Companion</span>
            <span
              className={`status-dot ${apiStatus?.status === 'online' ? 'online' : 'offline'}`}
              title={apiStatus?.mode || 'Checking backend connection...'}
            ></span>
          </div>
        </div>
      </div>
    </header>
  );
}
