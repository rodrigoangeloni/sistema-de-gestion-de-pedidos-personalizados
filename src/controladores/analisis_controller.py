from sqlalchemy.orm import Session
from ..modelos.pedido import Pedido
from ..modelos.producto import Producto
from ..modelos.cliente import Cliente
from typing import Dict, Any

def calcular_rentabilidad_producto(db: Session, producto_id: int, costo_fijo_por_unidad: float = 0.0):
    """
    Calcula la rentabilidad total para un producto específico.
    Se asume un costo fijo por unidad para este cálculo.
    """
    producto = db.query(Producto).filter(Producto.id == producto_id).first()
    if not producto:
        return {"error": "Producto no encontrado"}

    pedidos_producto = db.query(Pedido).filter(Pedido.producto == producto.nombre).all()
    
    ingresos_totales = sum(p.precio_total for p in pedidos_producto)
    costos_totales = sum(p.cantidad * costo_fijo_por_unidad for p in pedidos_producto)
    
    rentabilidad = ingresos_totales - costos_totales
    
    return {
        "producto_id": producto.id,
        "nombre_producto": producto.nombre,
        "ingresos_totales": ingresos_totales,
        "costos_totales": costos_totales,
        "rentabilidad_total": rentabilidad,
        "numero_pedidos": len(pedidos_producto)
    }

def calcular_rentabilidad_cliente(db: Session, cliente_id: int, costo_fijo_por_pedido: float = 0.0):
    """
    Calcula la rentabilidad total para un cliente específico.
    Se asume un costo fijo por pedido para este cálculo.
    """
    cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()
    if not cliente:
        return {"error": "Cliente no encontrado"}

    pedidos_cliente = db.query(Pedido).filter(Pedido.cliente_id == cliente.id).all()
    
    ingresos_totales = sum(p.precio_total for p in pedidos_cliente)
    
    # Podríamos refinar esto para considerar el descuento_acumulado del cliente
    # Por ahora, simplemente restamos un costo fijo por pedido
    costos_totales = len(pedidos_cliente) * costo_fijo_por_pedido
    
    rentabilidad = ingresos_totales - costos_totales
    
    return {
        "cliente_id": cliente.id,
        "nombre_cliente": cliente.nombre,
        "ingresos_totales": ingresos_totales,
        "costos_totales": costos_totales,
        "rentabilidad_total": rentabilidad,
        "numero_pedidos": len(pedidos_cliente)
    }

def obtener_resumen_rentabilidad_general(db: Session, costo_fijo_por_unidad: float = 0.0, costo_fijo_por_pedido: float = 0.0):
    """
    Obtiene un resumen de la rentabilidad general del negocio.
    """
    todos_los_pedidos = db.query(Pedido).all()
    
    ingresos_totales_global = sum(p.precio_total for p in todos_los_pedidos)
    
    # Calculo de costos simplificado: suma de costos por unidad de producto en cada pedido
    # y costos fijos por pedido
    costos_productos = 0
    for pedido in todos_los_pedidos:
        # Aquí se debería obtener el costo real del producto si existiera un campo 'costo' en el modelo Producto
        # Por ahora, usamos el costo_fijo_por_unidad para cada cantidad de producto en el pedido
        costos_productos += pedido.cantidad * costo_fijo_por_unidad
    
    costos_pedidos_fijos = len(todos_los_pedidos) * costo_fijo_por_pedido
    
    costos_totales_global = costos_productos + costos_pedidos_fijos
    rentabilidad_global = ingresos_totales_global - costos_totales_global
    
    return {
        "ingresos_totales_global": ingresos_totales_global,
        "costos_totales_global": costos_totales_global,
        "rentabilidad_global": rentabilidad_global,
        "total_pedidos": len(todos_los_pedidos)
    }