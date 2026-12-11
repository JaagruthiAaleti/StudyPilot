import React, { useState, useEffect } from 'react';
import { Calendar, Clock, Sparkles, CheckSquare, Square, Layers, Search, BookOpen } from 'lucide-react';
import './RevisionPlanner.css';

export default function RevisionPlanner({ topic, planData, onFetchPlan, onStudyTopic, isLoading }) {
  const [inputTopic, setInputTopic] = useState(topic || 'Operating Systems');
  const [days, setDays] = useState(2);
  const [hoursPerDay, setHoursPerDay] = useState(3);
  
  // Local completion state for schedule session items
  const [completionMap, setCompletionMap] = useState({});

  // Sync inputTopic when parent topic changes
  useEffect(() => {
    if (topic) {
      setInputTopic(topic);
    }
  }, [topic]);

  useEffect(() => {
    // Reset completion status when new plan loads
    const initialMap = {};
    if (planData?.schedule) {
      planData.schedule.forEach((dayObj) => {
        dayObj.sessions?.forEach((s) => {
          initialMap[s.id] = s.completed || false;
        });
      });
    }
    setCompletionMap(initialMap);
  }, [planData]);

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!inputTopic.trim() || isLoading) return;
    onFetchPlan(inputTopic.trim(), days, hoursPerDay);
  };

  const toggleSessionComplete = (sessionId) => {
    setCompletionMap((prev) => ({
      ...prev,
      [sessionId]: !prev[sessionId],
    }));
  };

  // Calculate overall completion stats
  let totalSessions = 0;
  let completedSessions = 0;
  if (planData?.schedule) {
    planData.schedule.forEach((dayObj) => {
      dayObj.sessions?.forEach((s) => {
        totalSessions += 1;
        if (completionMap[s.id]) {
          completedSessions += 1;
        }
      });
    });
  }

  const completionPercentage = totalSessions ? Math.round((completedSessions / totalSessions) * 100) : 0;

  return (
    <div className="revision-container container animate-fade-in">
      {/* Hero / Generator Header */}
      <div className="revision-header-card glass-card">
        <div className="hero-badge">
          <Sparkles size={13} className="badge-sparkle" />
          <span>SMART TIME MANAGEMENT</span>
        </div>
        <h1 className="revision-main-heading">Structured Revision Planner</h1>
        <p className="revision-subtext">
          Generate an optimized timeline schedule tailored to your available study hours and exam date.
        </p>

        <form onSubmit={handleSubmit} className="planner-form">
          <div className="planner-form-grid">
            <div className="input-group full-width">
              <label className="input-label">Subject / Topic</label>
              <input
                type="text"
                className="input-text"
                value={inputTopic}
                onChange={(e) => setInputTopic(e.target.value)}
                placeholder="e.g. Operating Systems, Data Structures, DBMS..."
                required
              />
            </div>

            <div className="input-group">
              <label className="input-label">Days Remaining</label>
              <select
                className="input-text select-dropdown"
                value={days}
                onChange={(e) => setDays(Number(e.target.value))}
              >
                <option value={1}>1 Day (Express Revision)</option>
                <option value={2}>2 Days (Standard Prep)</option>
                <option value={3}>3 Days (Deep Review)</option>
                <option value={5}>5 Days (Comprehensive)</option>
                <option value={7}>7 Days (Mastery Plan)</option>
              </select>
            </div>

            <div className="input-group">
              <label className="input-label">Study Time / Day</label>
              <select
                className="input-text select-dropdown"
                value={hoursPerDay}
                onChange={(e) => setHoursPerDay(Number(e.target.value))}
              >
                <option value={2}>2 Hours / day</option>
                <option value={3}>3 Hours / day</option>
                <option value={4}>4 Hours / day</option>
                <option value={6}>6 Hours / day</option>
              </select>
            </div>
          </div>

          <button
            type="submit"
            className="btn btn-primary btn-generate-plan"
            disabled={isLoading || !inputTopic.trim()}
          >
            {isLoading ? (
              <>
                <div className="spinner"></div>
                <span>Structuring Schedule...</span>
              </>
            ) : (
              <>
                <Calendar size={18} />
                <span>Generate Revision Plan</span>
              </>
            )}
          </button>
        </form>
      </div>

      {/* Loading State */}
      {isLoading && (
        <div className="glass-card planner-loading-card">
          <div className="spinner large"></div>
          <p>Calculating optimal time slots and topic distribution for "{inputTopic}"...</p>
        </div>
      )}

      {!isLoading && !planData && (
        <div className="glass-card planner-empty-state">
          <div className="empty-state-icon">
            <Calendar size={22} />
          </div>
          <h2>A little structure goes a long way.</h2>
          <p>Set your time below to create a day-by-day revision plan you can track as you go.</p>
        </div>
      )}

      {/* Plan Timeline Display */}
      {!isLoading && planData && (
        <div className="plan-display-wrap animate-slide-up">
          {/* Timeline Summary Bar */}
          <div className="glass-card summary-bar">
            <div className="summary-info">
              <h2 className="plan-topic-title">{planData.topic} Plan</h2>
              <div className="plan-meta-stats">
                <span>
                  <Calendar size={14} /> {planData.daysCount || days} Days
                </span>
                <span>
                  <Clock size={14} /> {planData.hoursPerDay || hoursPerDay} Hours/Day
                </span>
                <span>
                  <Layers size={14} /> {totalSessions} Study Sessions
                </span>
              </div>
            </div>

            {/* Progress Radial / Bar */}
            <div className="overall-progress-wrap">
              <div className="progress-text-row">
                <span className="progress-label">Revision Progress</span>
                <span className="progress-val">{completedSessions} of {totalSessions} ({completionPercentage}%)</span>
              </div>
              <div className="progress-track">
                <div className="progress-fill" style={{ width: `${completionPercentage}%` }}></div>
              </div>
            </div>
          </div>

          {/* Timeline Cards Grid */}
          <div className="days-timeline-grid">
            {planData.schedule?.map((dayCard) => (
              <div key={dayCard.day} className="glass-card day-card">
                <div className="day-card-header">
                  <div className="day-pill">DAY {dayCard.day}</div>
                  <h3 className="day-title">{dayCard.title}</h3>
                </div>

                <div className="sessions-list">
                  {dayCard.sessions?.map((session) => {
                    const isDone = !!completionMap[session.id];
                    return (
                      <button
                        key={session.id}
                        className={`session-item ${isDone ? 'completed' : ''}`}
                        onClick={() => toggleSessionComplete(session.id)}
                        type="button"
                        aria-pressed={isDone}
                      >
                        <span className="checkbox-wrap">
                          {isDone ? (
                            <CheckSquare size={20} className="check-icon checked" />
                          ) : (
                            <Square size={20} className="check-icon unchecked" />
                          )}
                        </span>

                        <span className="session-content">
                          <span className="session-time-row">
                            <span className="session-time">{session.time}</span>
                            <span className={`priority-tag priority-${(session.priority || 'Medium').toLowerCase()}`}>
                              {session.priority || 'Medium'} Priority
                            </span>
                          </span>
                          <span className="session-title">{session.topic}</span>
                        </span>
                      </button>
                    );
                  })}
                </div>
              </div>
            ))}
          </div>

          {/* Footer Study Action */}
          <div className="plan-actions-wrap text-center">
            <button
              className="btn btn-secondary btn-study-link"
              onClick={() => onStudyTopic(planData.topic)}
              type="button"
            >
              <BookOpen size={16} />
              <span>Launch Study Guide for {planData.topic}</span>
            </button>
          </div>
        </div>
      )}
    </div>
  );
}
