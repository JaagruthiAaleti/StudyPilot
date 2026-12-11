import React, { useState } from 'react';
import { Sparkles, ArrowRight, BookOpen, Layers, Target, Cpu, Database, Binary, Code } from 'lucide-react';
import './StudyInput.css';

const SUGGESTED_TOPICS = [
  { label: 'Operating Systems — Paging', tag: 'Operating Systems', icon: Cpu },
  { label: 'Data Structures — Arrays', tag: 'Data Structures', icon: Binary },
  { label: 'DBMS — Normalization', tag: 'DBMS', icon: Database },
  { label: 'Machine Learning — Linear Regression', tag: 'Machine Learning', icon: Layers },
  { label: 'Python — OOP', tag: 'Python', icon: Code },
];

export default function StudyInput({ onGenerate, isLoading }) {
  const [topic, setTopic] = useState('Operating Systems — Paging');
  const [difficulty, setDifficulty] = useState('Intermediate');
  const [mode, setMode] = useState('Learn');

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!topic.trim() || isLoading) return;
    onGenerate(topic.trim(), difficulty, mode);
  };

  const handleSelectSuggested = (selectedTopic) => {
    setTopic(selectedTopic);
  };

  return (
    <section className="hero-section animate-slide-up">
      {/* Small Label */}
      <div className="hero-badge">
        <Sparkles size={13} className="badge-sparkle" />
        <span>AI-POWERED LEARNING</span>
      </div>

      {/* Hero Heading */}
      <h1 className="hero-title">
        Study smarter.<br />
        <span className="gradient-text">Understand faster.</span>
      </h1>

      {/* Subheading */}
      <p className="hero-subheading">
        Turn any topic into clear explanations, key concepts, quizzes, and revision plans.
      </p>

      {/* Main Card */}
      <div className="glass-card study-card">
        <form onSubmit={handleSubmit}>
          <div className="card-header-wrap">
            <h2 className="card-heading">What are you studying today?</h2>
            <span className="mode-indicator">{mode} Mode</span>
          </div>

          <div className="input-field-wrap">
            <textarea
              className="input-textarea topic-input"
              value={topic}
              onChange={(e) => setTopic(e.target.value)}
              placeholder="e.g. Operating Systems — Paging, Data Structures, Linear Algebra..."
              rows={3}
              required
            />
          </div>

          {/* Controls Grid */}
          <div className="controls-grid">
            {/* Difficulty Control */}
            <div className="control-group">
              <label className="control-label">Difficulty Level</label>
              <div className="segmented-control">
                {['Beginner', 'Intermediate', 'Advanced'].map((level) => (
                  <button
                    key={level}
                    type="button"
                    className={`segment-btn ${difficulty === level ? 'active' : ''}`}
                    onClick={() => setDifficulty(level)}
                    aria-pressed={difficulty === level}
                  >
                    {level}
                  </button>
                ))}
              </div>
            </div>

            {/* Study Mode Control */}
            <div className="control-group">
              <label className="control-label">Study Goal</label>
              <div className="segmented-control">
                {[
                  { id: 'Learn', icon: BookOpen },
                  { id: 'Revise', icon: Layers },
                  { id: 'Practice', icon: Target },
                ].map(({ id, icon: Icon }) => (
                  <button
                    key={id}
                    type="button"
                    className={`segment-btn ${mode === id ? 'active' : ''}`}
                    onClick={() => setMode(id)}
                    aria-pressed={mode === id}
                  >
                    <Icon size={14} />
                    <span>{id}</span>
                  </button>
                ))}
              </div>
            </div>
          </div>

          {/* Primary Action Button */}
          <div className="button-wrap">
            <button
              type="submit"
              className="btn btn-primary btn-generate"
              disabled={isLoading || !topic.trim()}
            >
              {isLoading ? (
                <>
                  <div className="spinner"></div>
                  <span>Generating Study Material...</span>
                </>
              ) : (
                <>
                  <span>Generate Study Material</span>
                  <ArrowRight size={18} />
                </>
              )}
            </button>
          </div>
        </form>

        {/* Suggested Topic Tags */}
        <div className="suggestions-wrap">
          <span className="suggestions-label">Try popular topics:</span>
          <div className="tags-container">
            {SUGGESTED_TOPICS.map((item) => {
              const IconComponent = item.icon;
              return (
                <button
                  key={item.label}
                  type="button"
                  className={`tag-chip ${topic === item.label ? 'selected' : ''}`}
                  onClick={() => handleSelectSuggested(item.label)}
                >
                  <IconComponent size={13} className="chip-icon" />
                  <span>{item.label}</span>
                </button>
              );
            })}
          </div>
        </div>
      </div>
    </section>
  );
}
