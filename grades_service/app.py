import os
from flask import Flask, jsonify
from flask_cors import CORS
from pymongo import MongoClient

app = Flask(__name__)
CORS(app)

MONGO_URI = os.environ.get('MONGO_URI')
client = MongoClient(MONGO_URI)
db = client['edusystem_db']
grades_collection = db['grades']

@app.route('/grades/<id>')
def get_grades(id):
    data = grades_collection.find_one({"student_id": id}, {'_id': 0})
    if data:
        return jsonify(data.get('materias', [])), 200
    return jsonify([]), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)