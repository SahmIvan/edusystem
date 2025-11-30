import os
from flask import Flask, jsonify
from flask_cors import CORS
from pymongo import MongoClient

app = Flask(__name__)
CORS(app)

MONGO_URI = os.environ.get('MONGO_URI')
client = MongoClient(MONGO_URI)
db = client['edusystem_db']
finance_collection = db['finance']

@app.route('/status/<id>')
def get_finance(id):
    data = finance_collection.find_one({"student_id": id}, {'_id': 0})
    
    if data:
        # --- LOGICA DE CALCULO ---
        deuda_base = data.get('deuda', 0)
        
        # Calculo 1: IVA del 16%
        iva = deuda_base * 0.16
        
        # Calculo 2: Interes por mora (10% extra si debe algo)
        interes = deuda_base * 0.10 if deuda_base > 0 else 0
        
        total_a_pagar = deuda_base + iva + interes
        
        # Agregamos los calculos a la respuesta
        response = {
            "estado": data.get('estado'),
            "subtotal": deuda_base,
            "iva": round(iva, 2),
            "interes": round(interes, 2),
            "total": round(total_a_pagar, 2)
        }
        return jsonify(response), 200
        
    return jsonify({"estado": "Desconocido", "total": 0}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)