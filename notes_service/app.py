import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient
from bson.objectid import ObjectId # Necesario para buscar por ID y borrar

app = Flask(__name__)
CORS(app)

MONGO_URI = os.environ.get('MONGO_URI')
client = MongoClient(MONGO_URI)
db = client['edusystem_db']
notes_collection = db['notes']

# 1. READ (Leer notas del alumno)
@app.route('/notes/<student_id>', methods=['GET'])
def get_notes(student_id):
    # Buscamos notas y convertimos el _id de Mongo a string para que sea JSON serializable
    notes = []
    for doc in notes_collection.find({"student_id": student_id}):
        doc['_id'] = str(doc['_id'])
        notes.append(doc)
    return jsonify(notes), 200

# 2. CREATE (Crear nueva nota)
@app.route('/notes', methods=['POST'])
def create_note():
    data = request.get_json()
    new_note = {
        "student_id": data['student_id'],
        "text": data['text']
    }
    result = notes_collection.insert_one(new_note)
    return jsonify({"status": "success", "id": str(result.inserted_id)}), 201

# 3. DELETE (Borrar nota por ID de la nota)
@app.route('/notes/<note_id>', methods=['DELETE'])
def delete_note(note_id):
    try:
        # ObjectId convierte el string ID a formato Mongo
        result = notes_collection.delete_one({"_id": ObjectId(note_id)})
        if result.deleted_count > 0:
            return jsonify({"status": "deleted"}), 200
        return jsonify({"status": "not found"}), 404
    except:
        return jsonify({"status": "error"}), 500

# 4. UPDATE (Editar nota existente)
@app.route('/notes/<note_id>', methods=['PUT'])
def update_note(note_id):
    data = request.get_json()
    new_text = data.get('text')
    
    try:
        result = notes_collection.update_one(
            {"_id": ObjectId(note_id)},
            {"$set": {"text": new_text}}
        )
        if result.modified_count > 0:
            return jsonify({"status": "updated"}), 200
        return jsonify({"status": "no changes"}), 200
    except:
        return jsonify({"status": "error"}), 500
    
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)