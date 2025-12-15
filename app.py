
from flask import Flask, request, jsonify

app = Flask(__name__)

resume_data = {
    "skills": "Python, NLP, Machine Learning, Deep Learning, Transformers",
    "experience": "AI/NLP Engineer Fresher with strong project background",
    "projects": "Resume Chatbot, Sentiment Analyzer, Fake News Detection"
}

@app.route('/chat', methods=['POST'])
def chat():
    question = request.json.get("question","").lower()
    if "skill" in question:
        return jsonify({"answer": resume_data["skills"]})
    if "project" in question:
        return jsonify({"answer": resume_data["projects"]})
    return jsonify({"answer": "I am an AI/NLP Engineer fresher with strong fundamentals."})

if __name__ == "__main__":
    app.run(debug=True)
