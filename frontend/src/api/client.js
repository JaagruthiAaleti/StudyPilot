/**
 * API Client for StudyPilot Flask REST API
 */

const API_BASE = (import.meta.env.VITE_API_URL || '').replace(/\/$/, '');

export async function checkHealth() {
  try {
    const res = await fetch(`${API_BASE}/api/health`);
    if (!res.ok) throw new Error('Health check failed');
    return await res.json();
  } catch (err) {
    console.warn('Backend API connection check failed:', err);
    return { status: 'offline', mode: 'Offline Demo Mode' };
  }
}

export async function fetchStudyMaterial(topic, difficulty = 'Intermediate', mode = 'Learn') {
  const res = await fetch(`${API_BASE}/api/generate-study`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ topic, difficulty, mode }),
  });

  if (!res.ok) {
    const errData = await res.json().catch(() => ({}));
    const msg = errData.details ? `${errData.error}: ${errData.details}` : (errData.error || 'Failed to generate study material.');
    throw new Error(msg);
  }

  return await res.json();
}

export async function fetchQuiz(topic, difficulty = 'Intermediate') {
  const res = await fetch(`${API_BASE}/api/generate-quiz`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ topic, difficulty }),
  });

  if (!res.ok) {
    const errData = await res.json().catch(() => ({}));
    const msg = errData.details ? `${errData.error}: ${errData.details}` : (errData.error || 'Failed to generate quiz.');
    throw new Error(msg);
  }

  return await res.json();
}

export async function fetchRevisionPlan(topic, days = 2, hoursPerDay = 3) {
  const res = await fetch(`${API_BASE}/api/generate-plan`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ topic, days, hoursPerDay }),
  });

  if (!res.ok) {
    const errData = await res.json().catch(() => ({}));
    const msg = errData.details ? `${errData.error}: ${errData.details}` : (errData.error || 'Failed to generate revision plan.');
    throw new Error(msg);
  }

  return await res.json();
}
