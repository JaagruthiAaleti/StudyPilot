import React, { useState, useEffect } from 'react';
import { Sparkles, Brain, BookOpen, Layers } from 'lucide-react';
import './LoadingState.css';

const LOADING_STEPS = [
  'Analyzing topic and difficulty level...',
  'Structuring clear concept overview...',
  'Creating real-world memory analogies...',
  'Formulating practice questions...',
  'Finalizing study guide workspace...',
];

export default function LoadingState({ topic }) {
  const [stepIdx, setStepIdx] = useState(0);

  useEffect(() => {
    const timer = setInterval(() => {
      setStepIdx((prev) => (prev + 1) % LOADING_STEPS.length);
    }, 1200);
    return () => clearInterval(timer);
  }, []);

  return (
    <div className="loading-container container animate-fade-in">
      <div className="glass-card loading-card">
        <div className="pulse-orb-wrap">
          <div className="pulse-orb">
            <Brain size={36} className="orb-icon" />
          </div>
        </div>

        <h2 className="loading-title">
          Generating Study Material for <span className="gradient-text">"{topic}"</span>
        </h2>

        <div className="loading-step-box">
          <Sparkles size={16} className="sparkle-anim" />
          <span className="step-text">{LOADING_STEPS[stepIdx]}</span>
        </div>

        <div className="loading-progress-bar">
          <div className="loading-progress-shimmer"></div>
        </div>
      </div>
    </div>
  );
}
