import mediapipe as mp
import platform
import sys

print("🟢 Iniciando...")

# Mostrar versión de Python y sistema operativo
print("🔍 Información del sistema:")
print("Python:", sys.version)
print("Sistema operativo:", platform.system())
print("Versión del SO:", platform.version())

# Intentar cargar FaceMesh
mp_face_mesh = mp.solutions.face_mesh

try:
    face_mesh = mp_face_mesh.FaceMesh()
    print("✅ FaceMesh cargado correctamente.")
except Exception as e:
    print("❌ Error al cargar FaceMesh:")
    print(e)
