# Controlador para la lógica de negocio del Historial de Pedidos

from db import get_session
from modelos.historial import HistorialPedido
from modelos.pedido import Pedido # Para asociar el historial a un pedido
import datetime

class HistorialController:
    def __init__(self, session):
        self.session = session

    def registrar_evento(self, pedido_id, estado, observacion=None):
        """
        Registra un evento en el historial de un pedido.
        """
        historial_item = HistorialPedido(
            pedido_id=pedido_id,
            fecha=datetime.datetime.now(),
            estado=estado,
            observacion=observacion
        )
        self.session.add(historial_item)
        return historial_item

    def obtener_historial_por_pedido(self, pedido_id):
        """
        Obtiene todo el historial de un pedido específico, ordenado por fecha.
        """
        return self.session.query(HistorialPedido).filter_by(pedido_id=pedido_id).order_by(HistorialPedido.fecha).all()

def registrar_historial_evento(pedido_id, estado, observacion=None):
    """
    Función de utilidad para registrar un evento en el historial de un pedido.
    """
    with get_session() as session:
        controller = HistorialController(session)
        return controller.registrar_evento(pedido_id, estado, observacion)

def obtener_historial_completo_pedido(pedido_id):
    """
    Función de utilidad para obtener el historial completo de un pedido.
    """
    with get_session() as session:
        controller = HistorialController(session)
        return controller.obtener_historial_por_pedido(pedido_id)