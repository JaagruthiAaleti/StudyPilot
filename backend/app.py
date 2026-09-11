"""
Flask Application for StudyPilot backend REST API.
"""

import os
import logging
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from ai_service import generate_study_material, generate_quiz, generate_revision_plan

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)  # Enable Cross-Origin Resource Sharing for React frontend


@app.route("/api/health", methods=["GET"])
def health_check():
    api_key_configured = bool(os.environ.get("GEMINI_API_KEY") and os.environ.get("GEMINI_API_KEY") != "your_gemini_api_key_here")
    return jsonify({
        "status": "online",
        "service": "StudyPilot API",
        "version": "1.0.0",
        "aiConfigured": api_key_configured,
        "mode": "Live AI Mode" if api_key_configured else "Demo / Fallback Mode"
    }), 200


@app.route("/api/generate-study", methods=["POST"])
def api_generate_study():
    data = request.get_json() or {}
    topic = data.get("topic")
    if not topic or not str(topic).strip():
        logger.warning("Rejecting request: Missing topic in /api/generate-study")
        return jsonify({"error": "Topic is required"}), 400

    topic = str(topic).strip()
    difficulty = data.get("difficulty", "Intermediate")
    mode = data.get("mode", "Learn")

    print(f"\n[BACKEND] RECEIVED TOPIC FOR STUDY: '{topic}' [Difficulty: {difficulty}, Mode: {mode}]")
    logger.info(f"Generating study material for topic: '{topic}' [{difficulty} - {mode}]")
    try:
        result = generate_study_material(topic, difficulty, mode)
        return jsonify(result), 200
    except Exception as e:
        logger.error(f"Failed to generate study material: {e}")
        return jsonify({"error": "Failed to generate study material", "details": str(e)}), 500


@app.route("/api/generate-quiz", methods=["POST"])
def api_generate_quiz():
    data = request.get_json() or {}
    topic = data.get("topic")
    if not topic or not str(topic).strip():
        logger.warning("Rejecting request: Missing topic in /api/generate-quiz")
        return jsonify({"error": "Topic is required"}), 400

    topic = str(topic).strip()
    difficulty = data.get("difficulty", "Intermediate")

    print(f"\n[BACKEND] RECEIVED TOPIC FOR QUIZ: '{topic}' [Difficulty: {difficulty}]")
    logger.info(f"Generating quiz for topic: '{topic}' [{difficulty}]")
    try:
        result = generate_quiz(topic, difficulty)
        return jsonify(result), 200
    except Exception as e:
        logger.error(f"Failed to generate quiz: {e}")
        return jsonify({"error": "Failed to generate quiz", "details": str(e)}), 500


@app.route("/api/generate-plan", methods=["POST"])
def api_generate_plan():
    data = request.get_json() or {}
    topic = data.get("topic")
    if not topic or not str(topic).strip():
        logger.warning("Rejecting request: Missing topic in /api/generate-plan")
        return jsonify({"error": "Topic is required"}), 400

    topic = str(topic).strip()
    try:
        days = int(data.get("days", 2))
        hours_per_day = int(data.get("hoursPerDay", 3))
    except (ValueError, TypeError):
        days = 2
        hours_per_day = 3

    print(f"\n[BACKEND] RECEIVED TOPIC FOR PLAN: '{topic}' [{days} days, {hours_per_day} hrs/day]")
    logger.info(f"Generating revision plan for topic: '{topic}' [{days} days, {hours_per_day} hrs/day]")
    try:
        result = generate_revision_plan(topic, days, hours_per_day)
        return jsonify(result), 200
    except Exception as e:
        logger.error(f"Failed to generate plan: {e}")
        return jsonify({"error": "Failed to generate revision plan", "details": str(e)}), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    is_debug = os.environ.get("FLASK_ENV") == "development"
    logger.info(f"Starting StudyPilot Flask Server on host 0.0.0.0, port {port}...")
    app.run(host="0.0.0.0", port=port, debug=is_debug)
