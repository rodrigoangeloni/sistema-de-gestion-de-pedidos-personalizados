import re
from sqlalchemy.orm import Session, joinedload # Importar joinedload
from ..db import SessionLocal
from ..modelos.cliente import Cliente
from ..api_v1.schemas.cliente_schemas import ClienteCreate
from ..modelos.pedido import Pedido # Importar Pedido para la relación

def obtener_clientes(db_session: Session, skip: int = 0, limit: int = 100):
    """
    Obtiene todos los clientes de la base de datos, con paginación.
    Optimizado para cargar pedidos relacionados junto con los clientes.
    """
    return db_session.query(Cliente).options(joinedload(Cliente.pedidos)).order_by(Cliente.nombre).offset(skip).limit(limit).all()

def validar_cliente_datos(ci, nombre, email, telefono):
    """
    Realiza validaciones de los datos del cliente.
    Retorna True si los datos son válidos, False y un mensaje de error en caso contrario.
    """
    if not ci or not nombre:
        return False, "C.I. y Nombre son campos obligatorios."
    
    if not ci.isdigit() or len(ci) < 5 or len(ci) > 15:
        return False, "C.I. inválida. Debe contener solo números y tener entre 5 y 15 dígitos."

    if email and not re.match(r"[^@]+@[^@]+\.[^@]+", email):
        return False, "Formato de correo electrónico inválido."

    if telefono and (not telefono.isdigit() or len(telefono) < 7):
        return False, "Número de teléfono inválido. Debe contener solo números y tener al menos 7 dígitos."
    
    return True, ""

def guardar_cliente(ci, nombre, email, telefono, direccion, db_session: Session, historial_crediticio_interno=None, nivel_fidelizacion=None, segmento_cliente=None, descuento_acumulado=0.0, limite_credito=0.0):
    """
    Guarda un nuevo cliente en la base de datos o actualiza uno existente.
    """
    es_valido, mensaje = validar_cliente_datos(ci, nombre, email, telefono)
    if not es_valido:
        raise ValueError(mensaje)

    cliente_existente = db_session.query(Cliente).filter_by(ci=ci).first()

    if cliente_existente:
        cliente_existente.nombre = nombre
        cliente_existente.email = email
        cliente_existente.telefono = telefono
        cliente_existente.direccion = direccion
        cliente_existente.historial_crediticio_interno = historial_crediticio_interno if historial_crediticio_interno is not None else cliente_existente.historial_crediticio_interno
        cliente_existente.nivel_fidelizacion = nivel_fidelizacion if nivel_fidelizacion is not None else cliente_existente.nivel_fidelizacion
        cliente_existente.segmento_cliente = segmento_cliente if segmento_cliente is not None else cliente_existente.segmento_cliente
        cliente_existente.descuento_acumulado = descuento_acumulado if descuento_acumulado is not None else cliente_existente.descuento_acumulado
        cliente_existente.limite_credito = limite_credito if limite_credito is not None else cliente_existente.limite_credito
        db_session.add(cliente_existente)
        db_session.commit()
        db_session.refresh(cliente_existente)
        return cliente_existente
    else:
        nuevo_cliente = Cliente(ci=ci, nombre=nombre, email=email, telefono=telefono, direccion=direccion, historial_crediticio_interno=historial_crediticio_interno, nivel_fidelizacion=nivel_fidelizacion, segmento_cliente=segmento_cliente, descuento_acumulado=descuento_acumulado, limite_credito=limite_credito)
        db_session.add(nuevo_cliente)
        db_session.commit()
        db_session.refresh(nuevo_cliente)
        return nuevo_cliente