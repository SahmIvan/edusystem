import os
from flask import Flask, jsonify
from flask_cors import CORS
from pymongo import MongoClient

app = Flask(__name__)
CORS(app)

MONGO_URI = os.environ.get('MONGO_URI')
client = MongoClient(MONGO_URI)
db = client['edusystem_db']
profiles_collection = db['profiles']

@app.route('/profile/<id>')
def get_profile(id):
    # Buscamos por student_id en Mongo
    profile = profiles_collection.find_one({"student_id": id}, {'_id': 0}) # _id: 0 es para ocultar el ID interno de mongo
    if profile:
        return jsonify(profile), 200
    return jsonify({"error": "No encontrado"}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)