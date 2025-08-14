from sqlalchemy.orm import Session
from ..modelos.usuario import Usuario

def get_user_by_email(db: Session, email: str) -> Usuario | None:
    """
    Obtiene un usuario de la base de datos por su dirección de email.
    """
    return db.query(Usuario).filter(Usuario.email == email).first()

def create_user(db: Session, user_data: dict) -> Usuario:
    """
    Crea un nuevo usuario en la base de datos.
    """
    from ..security import get_password_hash

    hashed_password = get_password_hash(user_data["password"])
    db_user = Usuario(
        email=user_data["email"],
        nombre=user_data["nombre"],
        password_hash=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user