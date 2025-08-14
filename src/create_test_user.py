from src.db import get_session
from src.controladores.usuario_controller import create_user

def main():
    """
    Crea un usuario de prueba para la API.
    """
    print("Creando usuario de prueba...")
    with get_session() as db:
        user_data = {
            "email": "test@example.com",
            "nombre": "Test User",
            "password": "testpassword"
        }
        try:
            user = create_user(db, user_data)
            print(f"Usuario '{user.email}' creado exitosamente.")
        except Exception as e:
            print(f"No se pudo crear el usuario. ¿Quizás ya existe? Error: {e}")

if __name__ == "__main__":
    main()