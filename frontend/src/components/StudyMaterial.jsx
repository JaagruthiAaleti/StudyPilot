import React, { useState } from 'react';
import {
  ArrowLeft,
  BookOpen,
  Sparkles,
  Lightbulb,
  AlertTriangle,
  Brain,
  CheckCircle2,
  HelpCircle,
  Eye,
  EyeOff,
  Calendar,
  Zap,
} from 'lucide-react';
import './StudyMaterial.css';

export default function StudyMaterial({ data, onBack, onStartQuiz, onGeneratePlan }) {
  // State for toggling individual practice question answers
  const [openAnswers, setOpenAnswers] = useState({});

  if (!data) return null;

  const toggleAnswer = (idx) => {
    setOpenAnswers((prev) => ({
      ...prev,
      [idx]: !prev[idx],
    }));
  };

  return (
    <div className="workspace-container animate-fade-in">
      {/* Top Workspace Header */}
      <div className="workspace-top-bar">
        <button className="btn btn-ghost back-btn" onClick={onBack} type="button">
          <ArrowLeft size={18} />
          <span>Back to Dashboard</span>
        </button>

        <div className="workspace-header-actions">
          <button
            className="btn btn-secondary action-pill"
            onClick={() => onStartQuiz(data.topic)}
            type="button"
          >
            <HelpCircle size={16} />
            <span>Take Quiz</span>
          </button>

          <button
            className="btn btn-secondary action-pill"
            onClick={() => onGeneratePlan(data.topic)}
            type="button"
          >
            <Calendar size={16} />
            <span>Revision Plan</span>
          </button>
        </div>
      </div>

      {/* Main Topic Header Header */}
      <div className="topic-header-card glass-card">
        <div className="topic-title-row">
          <div>
            <h1 className="topic-main-title">{data.topic}</h1>
            <div className="topic-metadata-pills">
              <span className="pill-badge badge-purple">
                {data.difficulty || 'Intermediate'}
              </span>
              <span className="pill-badge badge-indigo">
                {data.mode || 'Learn'} Mode
              </span>
            </div>
          </div>
          <div className="workspace-badge">
            <Zap size={16} className="zap-icon" />
            <span>Interactive Workspace</span>
          </div>
        </div>
      </div>

      {/* Content Grid / Sections */}
      <div className="sections-grid">
        {/* SECTION 1: Concept Overview */}
        <section className="section-card glass-card">
          <div className="section-header">
            <div className="icon-wrapper purple">
              <BookOpen size={20} />
            </div>
            <h2>Concept Overview</h2>
          </div>
          <p className="overview-text">{data.overview}</p>
        </section>

        {/* SECTION 2: Key Concepts */}
        <section className="section-card glass-card">
          <div className="section-header">
            <div className="icon-wrapper indigo">
              <Sparkles size={20} />
            </div>
            <h2>Key Concepts</h2>
          </div>
          <div className="key-concepts-grid">
            {data.keyConcepts?.map((item, idx) => (
              <div key={idx} className="concept-tile">
                <h3 className="concept-tile-title">{item.title}</h3>
                <p className="concept-tile-desc">{item.description}</p>
              </div>
            ))}
          </div>
        </section>

        {/* SECTION 3: Real-World Example */}
        {data.realWorldExample && (
          <section className="section-card glass-card analogy-card">
            <div className="section-header">
              <div className="icon-wrapper yellow">
                <Lightbulb size={20} />
              </div>
              <h2>Real-World Example</h2>
            </div>
            <div className="analogy-box">
              <p>{data.realWorldExample}</p>
            </div>
          </section>
        )}

        {/* SECTION 4: Common Mistakes */}
        {data.commonMistakes && data.commonMistakes.length > 0 && (
          <section className="section-card glass-card">
            <div className="section-header">
              <div className="icon-wrapper red">
                <AlertTriangle size={20} />
              </div>
              <h2>Common Mistakes</h2>
            </div>
            <ul className="mistakes-list">
              {data.commonMistakes.map((mistake, idx) => (
                <li key={idx} className="mistake-item">
                  <span className="bullet-cross">✕</span>
                  <span>{mistake}</span>
                </li>
              ))}
            </ul>
          </section>
        )}

        {/* SECTION 5: Remember This */}
        {data.rememberThis && (
          <section className="section-card glass-card remember-card">
            <div className="section-header">
              <div className="icon-wrapper brain">
                <Brain size={20} />
              </div>
              <h2>Remember This</h2>
            </div>
            <div className="memory-banner">
              <p>{data.rememberThis}</p>
            </div>
          </section>
        )}

        {/* SECTION 6: Quick Revision */}
        {data.quickRevision && data.quickRevision.length > 0 && (
          <section className="section-card glass-card">
            <div className="section-header">
              <div className="icon-wrapper green">
                <CheckCircle2 size={20} />
              </div>
              <h2>Quick Revision</h2>
            </div>
            <ol className="revision-list">
              {data.quickRevision.map((point, idx) => (
                <li key={idx} className="revision-item">
                  <span className="point-number">{idx + 1}</span>
                  <span>{point}</span>
                </li>
              ))}
            </ol>
          </section>
        )}

        {/* SECTION 7: Practice Questions */}
        {data.practiceQuestions && data.practiceQuestions.length > 0 && (
          <section className="section-card glass-card">
            <div className="section-header">
              <div className="icon-wrapper purple">
                <HelpCircle size={20} />
              </div>
              <h2>Practice Questions</h2>
            </div>
            <div className="questions-list">
              {data.practiceQuestions.map((q, idx) => {
                const isOpen = !!openAnswers[idx];
                return (
                  <div key={idx} className="question-card">
                    <div className="question-header">
                      <span className="q-tag">Q{idx + 1}</span>
                      <p className="q-text">{q.question}</p>
                    </div>

                    <button
                      className="btn btn-secondary btn-toggle-answer"
                      onClick={() => toggleAnswer(idx)}
                      type="button"
                    >
                      {isOpen ? <EyeOff size={15} /> : <Eye size={15} />}
                      <span>{isOpen ? 'Hide Answer' : 'Show Answer'}</span>
                    </button>

                    {isOpen && (
                      <div className="answer-box animate-fade-in">
                        <span className="answer-label">Answer & Explanation:</span>
                        <p>{q.answer}</p>
                      </div>
                    )}
                  </div>
                );
              })}
            </div>
          </section>
        )}
      </div>
    </div>
  );
}
