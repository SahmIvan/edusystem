import pymongo

# --- PEGA TU URL DE MONGO AQUI ABAJO ---
MONGO_URI = "mongodb+srv://dbUser:Password123@cluster0.xwgxezs.mongodb.net/?appName=Cluster0"

client = pymongo.MongoClient(MONGO_URI)
db = client['edusystem_db']

# Limpiamos datos viejos por si acaso
db.users.delete_many({})
db.profiles.delete_many({})
db.grades.delete_many({})
db.finance.delete_many({})
db.library.delete_many({})

print("Borrando datos viejos...")

# 1. Usuarios (Login)
db.users.insert_many([
    {"username": "juan", "password": "123", "student_id": "1"},
    {"username": "maria", "password": "abc", "student_id": "2"}
])

# 2. Perfiles
db.profiles.insert_many([
    {"student_id": "1", "nombre": "Juan Perez", "carrera": "Sistemas", "foto": "https://i.pravatar.cc/150?img=11"},
    {"student_id": "2", "nombre": "Maria Lopez", "carrera": "Arquitectura", "foto": "https://i.pravatar.cc/150?img=5"}
])

# 3. Calificaciones
db.grades.insert_many([
    {"student_id": "1", "materias": [{"materia": "Reingenieria", "calificacion": 95}, {"materia": "BD", "calificacion": 90}]},
    {"student_id": "2", "materias": [{"materia": "Diseño", "calificacion": 100}, {"materia": "Arte", "calificacion": 80}]}
])

# 4. Finanzas
db.finance.insert_many([
    {"student_id": "1", "estado": "Al corriente", "deuda": 0},
    {"student_id": "2", "estado": "Deuda Pendiente", "deuda": 1500}
])

# 5. Biblioteca
db.library.insert_many([
    {"student_id": "1", "libros": [{"titulo": "Python 101", "fecha": "2023-11-01"}]},
    {"student_id": "2", "libros": [{"titulo": "RElational Databases", "fecha": "2023-10-09"}]}
])

print("✅ Base de datos poblada con éxito en la Nube.")