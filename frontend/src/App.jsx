import React, { useState, useEffect } from 'react';
import Navbar from './components/Navbar';
import StudyInput from './components/StudyInput';
import StudyMaterial from './components/StudyMaterial';
import QuizView from './components/QuizView';
import RevisionPlanner from './components/RevisionPlanner';
import LoadingState from './components/LoadingState';
import Toast from './components/Toast';
import { checkHealth, fetchStudyMaterial, fetchQuiz, fetchRevisionPlan } from './api/client';

export default function App() {
  const [activeTab, setActiveTab] = useState('study');
  const [currentTopic, setCurrentTopic] = useState('Operating Systems — Paging');
  
  // Data States
  const [studyData, setStudyData] = useState(null);
  const [quizData, setQuizData] = useState(null);
  const [planData, setPlanData] = useState(null);

  // UI States
  const [isLoading, setIsLoading] = useState(false);
  const [apiStatus, setApiStatus] = useState(null);
  const [toast, setToast] = useState(null);

  // Check Backend Health on Mount
  useEffect(() => {
    async function initHealth() {
      const status = await checkHealth();
      setApiStatus(status);
    }
    initHealth();
  }, []);

  // Show toast utility
  const showToast = (message, type = 'error') => {
    setToast({ message, type });
  };

  // Action 1: Generate Study Material
  const handleGenerateStudy = async (topic, difficulty = 'Intermediate', mode = 'Learn') => {
    if (!topic || !topic.trim()) return;
    const cleanTopic = topic.trim();
    console.log('[FRONTEND] GENERATING STUDY MATERIAL FOR TOPIC:', cleanTopic);
    setIsLoading(true);
    setCurrentTopic(cleanTopic);
    
    // Clear previous state so old results from another topic do not persist
    setStudyData(null);
    setQuizData(null);
    setPlanData(null);

    try {
      const result = await fetchStudyMaterial(cleanTopic, difficulty, mode);
      setStudyData(result);
      setActiveTab('study');
    } catch (err) {
      console.error('[FRONTEND] Error generating study material:', err);
      showToast(err.message || 'Failed to generate study material.');
    } finally {
      setIsLoading(false);
    }
  };

  // Action 2: Generate Quiz
  const handleFetchQuiz = async (topic, difficulty = 'Intermediate') => {
    const targetTopic = (topic || currentTopic || '').trim();
    if (!targetTopic) return;
    console.log('[FRONTEND] GENERATING QUIZ FOR TOPIC:', targetTopic);
    setIsLoading(true);
    setCurrentTopic(targetTopic);

    // Clear previous quiz data and stale data from other topics
    setQuizData(null);
    if (studyData && studyData.topic !== targetTopic) setStudyData(null);
    if (planData && planData.topic !== targetTopic) setPlanData(null);

    try {
      const result = await fetchQuiz(targetTopic, difficulty);
      setQuizData(result);
      setActiveTab('quiz');
    } catch (err) {
      console.error('[FRONTEND] Error generating quiz:', err);
      showToast(err.message || 'Failed to generate quiz questions.');
    } finally {
      setIsLoading(false);
    }
  };

  // Action 3: Generate Revision Plan
  const handleFetchPlan = async (topic, days = 2, hoursPerDay = 3) => {
    const targetTopic = (topic || currentTopic || '').trim();
    if (!targetTopic) return;
    console.log('[FRONTEND] GENERATING PLAN FOR TOPIC:', targetTopic);
    setIsLoading(true);
    setCurrentTopic(targetTopic);

    // Clear previous plan data and stale data from other topics
    setPlanData(null);
    if (studyData && studyData.topic !== targetTopic) setStudyData(null);
    if (quizData && quizData.topic !== targetTopic) setQuizData(null);

    try {
      const result = await fetchRevisionPlan(targetTopic, days, hoursPerDay);
      setPlanData(result);
      setActiveTab('revision');
    } catch (err) {
      console.error('[FRONTEND] Error generating plan:', err);
      showToast(err.message || 'Failed to generate revision schedule.');
    } finally {
      setIsLoading(false);
    }
  };

  // Helper from Study View -> Launch Quiz
  const handleLaunchQuizFromStudy = (topic) => {
    handleFetchQuiz(topic);
  };

  // Helper from Study View -> Launch Plan
  const handleLaunchPlanFromStudy = (topic) => {
    handleFetchPlan(topic);
  };

  // Helper from Quiz/Plan -> Launch Study Guide
  const handleLaunchStudyFromOther = (topic) => {
    handleGenerateStudy(topic);
  };

  return (
    <div className="app-root">
      {/* Top Header Navigation */}
      <Navbar activeTab={activeTab} setActiveTab={setActiveTab} apiStatus={apiStatus} />

      {/* Main Content Area */}
      <main className="main-content">
        {/* Loading Screen Override when generating */}
        {isLoading && activeTab === 'study' && !studyData && (
          <LoadingState topic={currentTopic} />
        )}

        {/* Tab 1: STUDY WORKSPACE */}
        {activeTab === 'study' && (
          <>
            {isLoading && studyData ? (
              <LoadingState topic={currentTopic} />
            ) : studyData ? (
              <StudyMaterial
                data={studyData}
                onBack={() => setStudyData(null)}
                onStartQuiz={handleLaunchQuizFromStudy}
                onGeneratePlan={handleLaunchPlanFromStudy}
              />
            ) : (
              <div className="container">
                <StudyInput onGenerate={handleGenerateStudy} isLoading={isLoading} />
              </div>
            )}
          </>
        )}

        {/* Tab 2: INTERACTIVE QUIZ MODE */}
        {activeTab === 'quiz' && (
          <QuizView
            topic={currentTopic}
            quizData={quizData}
            onFetchQuiz={handleFetchQuiz}
            onStudyTopic={handleLaunchStudyFromOther}
            isLoading={isLoading}
          />
        )}

        {/* Tab 3: REVISION PLANNER */}
        {activeTab === 'revision' && (
          <RevisionPlanner
            topic={currentTopic}
            planData={planData}
            onFetchPlan={handleFetchPlan}
            onStudyTopic={handleLaunchStudyFromOther}
            isLoading={isLoading}
          />
        )}
      </main>

      {/* Floating Toast Alerts */}
      <Toast
        message={toast?.message}
        type={toast?.type}
        onClose={() => setToast(null)}
      />
    </div>
  );
}
