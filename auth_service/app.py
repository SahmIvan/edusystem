import os
from flask import Flask, jsonify, request
from flask_cors import CORS
from pymongo import MongoClient

app = Flask(__name__)
CORS(app)

# Leera la URL desde la configuracion de Docker
MONGO_URI = os.environ.get('MONGO_URI') 
client = MongoClient(MONGO_URI)
db = client['edusystem_db']
users_collection = db['users']

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    # Buscamos en la base de datos real
    user = users_collection.find_one({"username": username, "password": password})
    
    if user:
        return jsonify({"status": "success", "student_id": user['student_id']}), 200
    else:
        return jsonify({"status": "error", "message": "Credenciales invalidas"}), 401

@app.route('/health')
def health():
    return jsonify({"status": "ok"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)