import os
import datetime
from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient

app = Flask(__name__)
CORS(app)

MONGO_URI = os.environ.get('MONGO_URI')
client = MongoClient(MONGO_URI)
db = client['edusystem_db']
collection = db['asistencia']

@app.route('/mark', methods=['POST'])
def mark_attendance():
    data = request.get_json()
    student_id = data.get('student_id')
    
    record = {
        "student_id": student_id,
        "timestamp": datetime.datetime.now(),
        "type": "Asistencia Web"
    }
    try:
        collection.insert_one(record)
        return jsonify({"status": "success"}), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)