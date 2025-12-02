import pymongo

# --- TU URL DE MONGO ---
MONGO_URI = "mongodb+srv://dbUser:Password123@cluster0.xwgxezs.mongodb.net/?appName=Cluster0"

client = pymongo.MongoClient(MONGO_URI)
db = client['edusystem_db']

# 1. Limpieza total
print("Borrar datos anteriores")
db.users.delete_many({})
db.profiles.delete_many({})
db.grades.delete_many({})
db.finance.delete_many({})
db.library.delete_many({})
db.library_requests.delete_many({}) # Limpiamos también solicitudes pendientes
db.notes.delete_many({}) # Limpiamos notas viejas

print("Sembrando nuevos alumnos...")

# --- DEFINICIÓN DE LOS 5 ALUMNOS ---

# ALUMNO 1: El Modelo (Todo perfecto)
u1_id = "1"
u1_email = "juan@edu.com"

# ALUMNO 2: La Endeudada (Para probar cálculos de finanzas)
u2_id = "2"
u2_email = "maria@edu.com"

# ALUMNO 3: El Lector (Para probar lista larga de biblioteca)
u3_id = "3"
u3_email = "carlos@edu.com"

# ALUMNO 4: El Nuevo (Sin datos, para ver cómo reacciona la UI vacía)
u4_id = "4"
u4_email = "ana@edu.com"

# ALUMNO 5: El Irregular (Promedio bajo)
u5_id = "5"
u5_email = "luis@edu.com"


# 1. USUARIOS (LOGIN)
db.users.insert_many([
    {"username": u1_email, "password": "123", "student_id": u1_id},
    {"username": u2_email, "password": "123", "student_id": u2_id},
    {"username": u3_email, "password": "123", "student_id": u3_id},
    {"username": u4_email, "password": "123", "student_id": u4_id},
    {"username": u5_email, "password": "123", "student_id": u5_id}
])

# 2. PERFILES (FOTOS Y CARRERAS)
db.profiles.insert_many([
    {"student_id": u1_id, "nombre": "Juan Pérez", "carrera": "Ing. Sistemas", "foto": "https://i.pravatar.cc/150?img=11"},
    {"student_id": u2_id, "nombre": "Maria López", "carrera": "Arquitectura", "foto": "https://i.pravatar.cc/150?img=5"},
    {"student_id": u3_id, "nombre": "Carlos Ruiz", "carrera": "Derecho", "foto": "https://i.pravatar.cc/150?img=3"},
    {"student_id": u4_id, "nombre": "Ana Solares", "carrera": "Medicina", "foto": "https://i.pravatar.cc/150?img=9"},
    {"student_id": u5_id, "nombre": "Luis Gomez", "carrera": "Administración", "foto": "https://i.pravatar.cc/150?img=60"}
])

# 3. CALIFICACIONES
db.grades.insert_many([
    {"student_id": u1_id, "materias": [
        {"materia": "Reingeniería", "calificacion": 100}, 
        {"materia": "Base de Datos", "calificacion": 98},
        {"materia": "Programación Web", "calificacion": 100}
    ]},
    {"student_id": u2_id, "materias": [
        {"materia": "Diseño I", "calificacion": 90}, 
        {"materia": "Historia del Arte", "calificacion": 85}
    ]},
    {"student_id": u3_id, "materias": [
        {"materia": "Derecho Romano", "calificacion": 70},
        {"materia": "Leyes Civiles", "calificacion": 75}
    ]},
    {"student_id": u4_id, "materias": []}, # Sin materias aun
    {"student_id": u5_id, "materias": [
        {"materia": "Contabilidad", "calificacion": 60},
        {"materia": "Finanzas I", "calificacion": 65}
    ]}
])

# 4. FINANZAS (AQUI PROBARAS EL CALCULO DE IVA E INTERESES)
db.finance.insert_many([
    {"student_id": u1_id, "estado": "Al corriente", "deuda": 0},
    {"student_id": u2_id, "estado": "Pago Parcial", "deuda": 5000}, # Generará IVA
    {"student_id": u3_id, "estado": "Deuda Crítica", "deuda": 12000}, # Generará mucho IVA e Interés
    {"student_id": u4_id, "estado": "Becado", "deuda": 0},
    {"student_id": u5_id, "estado": "Pago Pendiente", "deuda": 1500}
])

# 5. BIBLIOTECA
db.library.insert_many([
    {"student_id": u1_id, "libros": [{"titulo": "Clean Code", "fecha": "2023-11-01"}]},
    {"student_id": u2_id, "libros": []},
    {"student_id": u3_id, "libros": [
        {"titulo": "Constitución Política", "fecha": "2023-10-01"},
        {"titulo": "Derecho Penal", "fecha": "2023-10-05"},
        {"titulo": "Historia Universal", "fecha": "2023-10-10"}
    ]},
    {"student_id": u4_id, "libros": [{"titulo": "Anatomía de Gray", "fecha": "2023-11-20"}]},
    {"student_id": u5_id, "libros": []}
])

print("✅ Base de datos poblada con 5 alumnos de prueba.")
print("   1. juan@edu.com (El perfecto)")
print("   2. maria@edu.com (Deuda media)")
print("   3. carlos@edu.com (Mucha deuda y libros)")
print("   4. ana@edu.com (Nueva, sin notas)")
print("   5. luis@edu.com (Promedio bajo)")