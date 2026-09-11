# 🚀 StudyPilot — Your AI Study Companion

**StudyPilot** is a full-stack, AI-powered study workspace application designed to transform complex topics into structured learning materials, interactive multiple-choice quizzes, and personalized revision schedules.

---

## 🌟 Key Features

1. **📚 Structured Study Workspace**:
   - **Concept Overview**: Clear, beginner-friendly explanation of the core subject.
   - **Key Concepts**: Visually separated cards highlighting fundamental definitions (e.g., *Page*, *Frame*, *Page Table*, *MMU*).
   - **Real-World Analogy**: Relatable real-world mental models and analogies.
   - **Common Mistakes**: 3–5 frequent student pitfalls to avoid.
   - **Remember This**: Highlighted memory tricks and key takeaways.
   - **Quick Revision**: 5 concise points to review right before an exam.
   - **Practice Questions**: Interactive cards with collapsible **Show / Hide Answer** toggles.

2. **🎯 Interactive Quiz Mode**:
   - 5 AI-generated multiple-choice questions per topic and difficulty level.
   - Animated progress bar and single-question stepper interface.
   - Immediate option selection feedback.
   - Comprehensive results screen with score breakdown, detailed explanations, and celebratory particle animations.
   - Direct action buttons to **Try Again** or **Study This Topic**.

3. **📅 Revision Planner**:
   - Enter topic, days remaining until exam (1–7 days), and available study hours per day (2–6 hrs/day).
   - Generates structured day-by-day timeline schedules.
   - Interactive completion checkboxes with real-time overall progress percentage tracking.

4. **✨ Demo / Fallback Mode (Interview-Ready)**:
   - Graceful fallback mode ensures 100% end-to-end functionality even without a `GEMINI_API_KEY` configured!
   - Built-in pre-formatted datasets for key topics (*Operating Systems — Paging*, *Data Structures — Arrays*, *DBMS — Normalization*, *Machine Learning — Linear Regression*, *Python — OOP*).
   - Dynamic template generator for any arbitrary custom topic.

---

## 🛠️ Tech Stack & Architecture

### **Frontend**
- **React 18** (Functional components, custom Hooks)
- **Vite** (Ultra-fast build tool & dev server)
- **Vanilla CSS3** (Custom design system with design tokens, glassmorphism, HSL color harmony, keyframe micro-animations)
- **Lucide React** (Clean modern UI icons)
- **Canvas Confetti** (Celebratory quiz completion animation)

### **Backend**
- **Python 3.12+**
- **Flask** (Lightweight Python REST API)
- **Flask-CORS** (Cross-Origin Resource Sharing handling)
- **Google Gemini API** (`google-genai` SDK with JSON schema mode)
- **python-dotenv** (Environment configuration)

### **Architecture Flow**
```
React Frontend (Vite :3000)
    ↓  (HTTP REST API / proxy /api)
Flask Backend (Python :5000)
    ↓
Google Gemini API (or Mock Fallback Engine)
    ↓
Structured JSON Response
    ↓
React Study Workspace / Quiz / Revision Schedule
```

---

## 🎨 Visual Design Tokens

- **Background**: `#080B18` (Dark Navy)
- **Secondary Background**: `#0E1324`
- **Card Background**: `#12182B` (Glassmorphic border `rgba(255,255,255,0.08)`)
- **Primary Accent**: `#8B5CF6` (Violet glow)
- **Secondary Accent**: `#6366F1` (Indigo)
- **Primary Text**: `#F8FAFC`
- **Secondary Text**: `#94A3B8`
- **Success Accent**: `#34D399`

---

## 💻 Quick Start Guide

### Prerequisites
- Node.js (v18+)
- Python (v3.10+)

### 1. Backend Setup
```bash
# Navigate to backend directory
cd backend

# Install dependencies
pip install -r requirements.txt

# (Optional) Copy environment template and add your Gemini API key
cp .env.example .env

# Run Flask backend server
python app.py
```
*The Flask API will start at `http://127.0.0.1:5000`.*

### 2. Frontend Setup
```bash
# Navigate to frontend directory
cd frontend

# Install npm packages
npm install

# Start Vite development server
npm run dev
```
*The React UI will open at `http://localhost:3000`.*

---

## 🎤 Interview Presentation Guide

When presenting StudyPilot in an interview, emphasize:

1. **End-to-End Reliability**:
   > *"StudyPilot features a dual-engine design. When an API key is present, it uses Google Gemini with structured JSON output. When offline or unconfigured, it seamlessly uses a fallback engine to guarantee the UI is 100% functional during live demonstrations."*

2. **Clean Component Architecture**:
   > *"The frontend separates concerns into modular components (`Navbar`, `StudyInput`, `StudyMaterial`, `QuizView`, `RevisionPlanner`), managed cleanly by root React state in `App.jsx` without unnecessary third-party overhead."*

3. **Product-Driven UX & Design System**:
   > *"Instead of looking like a basic chatbot, StudyPilot is designed as a calm, focused late-night study workspace with custom glassmorphism, consistent typography (Plus Jakarta Sans & Inter), clear color tokens, and thoughtful micro-interactions."*
