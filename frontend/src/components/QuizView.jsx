import React, { useState, useEffect } from 'react';
import confetti from 'canvas-confetti';
import {
  HelpCircle,
  CheckCircle2,
  XCircle,
  RotateCcw,
  BookOpen,
  ArrowRight,
  Sparkles,
  Trophy,
  Search,
} from 'lucide-react';
import './QuizView.css';

export default function QuizView({ topic, quizData, onFetchQuiz, onStudyTopic, isLoading }) {
  const [inputTopic, setInputTopic] = useState(topic || '');
  const [currentIdx, setCurrentIdx] = useState(0);
  const [selectedAnswers, setSelectedAnswers] = useState({});
  const [isCompleted, setIsCompleted] = useState(false);

  // Sync inputTopic when parent topic changes
  useEffect(() => {
    if (topic) {
      setInputTopic(topic);
    }
  }, [topic]);

  // Reset quiz state completely when new quiz data is loaded
  useEffect(() => {
    setCurrentIdx(0);
    setSelectedAnswers({});
    setIsCompleted(false);
  }, [quizData]);

  const questions = quizData?.questions || [];
  const totalQuestions = questions.length;
  const currentQuestion = questions[currentIdx];

  const handleSelectOption = (optionIdx) => {
    if (isCompleted) return;
    setSelectedAnswers((prev) => ({
      ...prev,
      [currentIdx]: optionIdx,
    }));
  };

  const handleNext = () => {
    if (currentIdx < totalQuestions - 1) {
      setCurrentIdx((prev) => prev + 1);
    } else {
      finishQuiz();
    }
  };

  const finishQuiz = () => {
    setIsCompleted(true);
    // Fire celebratory confetti if score is high
    try {
      confetti({
        particleCount: 80,
        spread: 70,
        origin: { y: 0.6 },
        colors: ['#8B5CF6', '#6366F1', '#34D399', '#FBBF24'],
      });
    } catch (e) {
      // Ignore if confetti library fails
    }
  };

  const handleRestart = () => {
    setCurrentIdx(0);
    setSelectedAnswers({});
    setIsCompleted(false);
  };

  const handleSearchQuiz = (e) => {
    e.preventDefault();
    if (!inputTopic.trim() || isLoading) return;
    onFetchQuiz(inputTopic.trim());
  };

  // Calculate score
  const calculateScore = () => {
    let score = 0;
    questions.forEach((q, idx) => {
      if (selectedAnswers[idx] === q.correctAnswer) {
        score += 1;
      }
    });
    return score;
  };

  const score = calculateScore();
  const percentage = totalQuestions ? Math.round((score / totalQuestions) * 100) : 0;

  const getFeedbackMessage = () => {
    if (percentage >= 80) return '🎯 Outstanding Understanding!';
    if (percentage >= 60) return '👍 Great Performance!';
    return '📚 Keep Practicing!';
  };

  return (
    <div className="quiz-container container animate-fade-in">
      {/* Top Header Card */}
      <div className="quiz-header-card glass-card">
        <div className="quiz-title-wrap">
          <div className="hero-badge">
            <Sparkles size={13} className="badge-sparkle" />
            <span>INTERACTIVE KNOWLEDGE TEST</span>
          </div>
          <h1 className="quiz-main-heading">Test your understanding</h1>
          <p className="quiz-subtext">Challenge your knowledge with AI-generated multiple choice questions.</p>
        </div>

        {/* Topic Search/Switcher */}
        <form onSubmit={handleSearchQuiz} className="quiz-topic-form">
          <div className="quiz-search-wrap">
            <Search size={18} className="search-icon" />
            <input
              type="text"
              className="input-text quiz-topic-input"
              value={inputTopic}
              onChange={(e) => setInputTopic(e.target.value)}
              placeholder="Enter topic for quiz (e.g. Operating Systems — Paging)"
            />
            <button
              type="submit"
              className="btn btn-primary btn-search-quiz"
              disabled={isLoading || !inputTopic.trim()}
            >
              {isLoading ? 'Generating...' : 'Generate Quiz'}
            </button>
          </div>
        </form>
      </div>

      {/* Loading state */}
      {isLoading && (
        <div className="glass-card quiz-loading-card">
          <div className="spinner large"></div>
          <p>Drafting multiple choice questions for "{inputTopic}"...</p>
        </div>
      )}

      {!isLoading && !isCompleted && !currentQuestion && (
        <div className="glass-card quiz-empty-state">
          <div className="empty-state-icon">
            <HelpCircle size={23} />
          </div>
          <h2>Your next topic, put to the test.</h2>
          <p>Enter a subject above to build a focused multiple-choice quiz and check what you know.</p>
        </div>
      )}

      {/* Active Quiz Runner */}
      {!isLoading && !isCompleted && currentQuestion && (
        <div className="glass-card quiz-runner-card animate-slide-up">
          {/* Progress Bar Header */}
          <div className="quiz-progress-bar-wrap">
            <div className="progress-info">
              <span className="question-stepper">
                Question <strong className="gradient-text">{currentIdx + 1}</strong> of {totalQuestions}
              </span>
              <span className="topic-pill-tag">{quizData.topic}</span>
            </div>
            <div className="progress-track">
              <div
                className="progress-fill"
                style={{ width: `${((currentIdx + 1) / totalQuestions) * 100}%` }}
              ></div>
            </div>
          </div>

          {/* Question Box */}
          <div className="question-body">
            <h2 className="question-text">{currentQuestion.question}</h2>

            <div className="options-grid">
              {currentQuestion.options?.map((optionText, optIdx) => {
                const isSelected = selectedAnswers[currentIdx] === optIdx;
                const optionLetters = ['A', 'B', 'C', 'D'];
                return (
                  <button
                    key={optIdx}
                    className={`option-card ${isSelected ? 'selected' : ''}`}
                    onClick={() => handleSelectOption(optIdx)}
                    type="button"
                    aria-pressed={isSelected}
                  >
                    <span className="option-letter">{optionLetters[optIdx]}</span>
                    <span className="option-text">{optionText}</span>
                  </button>
                );
              })}
            </div>
          </div>

          {/* Footer Controls */}
          <div className="quiz-footer">
            <button
              className="btn btn-secondary"
              onClick={() => setCurrentIdx((prev) => Math.max(0, prev - 1))}
              disabled={currentIdx === 0}
              type="button"
            >
              Previous
            </button>

            <button
              className="btn btn-primary"
              onClick={handleNext}
              disabled={selectedAnswers[currentIdx] === undefined}
              type="button"
            >
              <span>{currentIdx === totalQuestions - 1 ? 'Finish & Submit' : 'Next Question'}</span>
              <ArrowRight size={16} />
            </button>
          </div>
        </div>
      )}

      {/* Completed Results Screen */}
      {!isLoading && isCompleted && (
        <div className="glass-card quiz-results-card animate-slide-up">
          <div className="results-header text-center">
            <div className="trophy-badge">
              <Trophy size={42} className="trophy-icon" />
            </div>
            <h2 className="results-score-title">
              <span className="gradient-text">{score}</span> / {totalQuestions}
            </h2>
            <p className="feedback-message">{getFeedbackMessage()}</p>
            <p className="score-subtitle">You scored {percentage}% on {quizData.topic}</p>
          </div>

          {/* Detailed Question Review */}
          <div className="review-section">
            <h3 className="review-heading">Answer Review</h3>
            <div className="review-list">
              {questions.map((q, idx) => {
                const userAns = selectedAnswers[idx];
                const isCorrect = userAns === q.correctAnswer;
                const optionLetters = ['A', 'B', 'C', 'D'];

                return (
                  <div key={idx} className={`review-card ${isCorrect ? 'correct' : 'incorrect'}`}>
                    <div className="review-card-header">
                      <div className="review-status-icon">
                        {isCorrect ? (
                          <CheckCircle2 size={22} className="icon-correct" />
                        ) : (
                          <XCircle size={22} className="icon-incorrect" />
                        )}
                      </div>
                      <div className="review-question-info">
                        <span className="review-q-num">Question {idx + 1}</span>
                        <h4 className="review-q-title">{q.question}</h4>
                      </div>
                    </div>

                    <div className="review-answers-details">
                      <p className="ans-line">
                        <strong>Your answer:</strong>{' '}
                        <span className={isCorrect ? 'text-success' : 'text-danger'}>
                          {userAns !== undefined
                            ? `${optionLetters[userAns]}. ${q.options[userAns]}`
                            : 'Not answered'}
                        </span>
                      </p>

                      {!isCorrect && (
                        <p className="ans-line">
                          <strong>Correct answer:</strong>{' '}
                          <span className="text-success">
                            {optionLetters[q.correctAnswer]}. {q.options[q.correctAnswer]}
                          </span>
                        </p>
                      )}

                      <div className="explanation-box">
                        <strong>Explanation:</strong> {q.explanation}
                      </div>
                    </div>
                  </div>
                );
              })}
            </div>
          </div>

          {/* Action Buttons */}
          <div className="results-actions">
            <button className="btn btn-secondary" onClick={handleRestart} type="button">
              <RotateCcw size={16} />
              <span>Try Again</span>
            </button>

            <button
              className="btn btn-primary"
              onClick={() => onStudyTopic(quizData.topic)}
              type="button"
            >
              <BookOpen size={16} />
              <span>Study This Topic</span>
            </button>
          </div>
        </div>
      )}
    </div>
  );
}
