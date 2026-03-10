import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from services.ai_service import AIService

load_dotenv()

app = Flask(__name__)
CORS(app)

# Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# History Model
class History(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    expression = db.Column(db.String(500), nullable=False)
    result = db.Column(db.String(500), nullable=False)
    level = db.Column(db.String(50), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# Create tables
with app.app_context():
    db.create_all()

ai_service = AIService()

@app.route('/api/calculate', methods=['POST'])
def calculate():
    data = request.json
    expression = data.get('expression')
    level = data.get('level')
    
    if not expression or not level:
        return jsonify({"error": "Missing expression or level"}), 400
    
    try:
        result_data = ai_service.get_explanation(expression, level)
        
        # Save to History
        new_history = History(
            expression=expression,
            result=result_data.get('result', ''),
            level=level
        )
        db.session.add(new_history)
        db.session.commit()
        
        return jsonify(result_data)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/history', methods=['GET'])
def get_history():
    try:
        histories = History.query.order_by(History.created_at.desc()).limit(10).all()
        return jsonify([{
            "expression": h.expression,
            "result": h.result,
            "level": h.level,
            "created_at": h.created_at.strftime("%Y-%m-%d %H:%M:%S")
        } for h in histories])
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
