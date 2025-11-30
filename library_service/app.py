import os
from flask import Flask, jsonify, request
from flask_cors import CORS
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)
CORS(app)

MONGO_URI = os.environ.get('MONGO_URI')
client = MongoClient(MONGO_URI)
db = client['edusystem_db']

# Coleccion 1: Prestamos activos (Lo que llenaste con seed_data.py)
library_collection = db['library'] 
# Coleccion 2: Solicitudes nuevas (Lo que creas desde el frontend)
requests_collection = db['library_requests']

# 1. GET: Trae prestamos REALES de Mongo + Solicitudes pendientes
@app.route('/books/<student_id>', methods=['GET'])
def get_library_data(student_id):
    # A. OBTENER PRESTAMOS DE LA BD (CORRECCION)
    # Buscamos en la coleccion 'library' que llenaste con el seed
    student_record = library_collection.find_one({"student_id": student_id}, {'_id': 0})
    
    # Si existe el alumno, sacamos su lista de libros, si no, lista vacia
    loans = student_record.get('libros', []) if student_record else []
    
    # B. OBTENER SOLICITUDES DE LA BD
    requests = []
    for doc in requests_collection.find({"student_id": student_id}):
        doc['_id'] = str(doc['_id'])
        requests.append(doc)
        
    return jsonify({"loans": loans, "requests": requests}), 200

# 2. POST: Crear nueva solicitud
@app.route('/request', methods=['POST'])
def create_request():
    data = request.get_json()
    book_name = data.get('book_name')
    
    if len(book_name) < 3:
        return jsonify({"status": "error", "message": "Nombre muy corto"}), 400

    new_request = {
        "student_id": data.get('student_id'),
        "book_name": book_name,
        "status": "Pendiente de Aprobación"
    }
    
    result = requests_collection.insert_one(new_request)
    return jsonify({"status": "success", "id": str(result.inserted_id)}), 201

# 3. DELETE: Cancelar solicitud
@app.route('/request/<req_id>', methods=['DELETE'])
def delete_request(req_id):
    try:
        requests_collection.delete_one({"_id": ObjectId(req_id)})
        return jsonify({"status": "deleted"}), 200
    except:
        return jsonify({"status": "error"}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)