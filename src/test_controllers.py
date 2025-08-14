import unittest
import datetime # Importar datetime
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.db import Base, get_session
from src.modelos.cliente import Cliente
from src.modelos.pedido import Pedido
from src.modelos.pago import Pago
from src.modelos.historial import HistorialPedido

from src.controladores.cliente_controller import guardar_cliente, obtener_clientes, validar_cliente_datos
from src.controladores.pedido_controller import guardar_pedido, PedidoController
from src.controladores.pago_controller import guardar_pago, PagoController
from src.controladores.historial_controller import registrar_historial_evento, obtener_historial_completo_pedido

class TestControllers(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        # Configurar una base de datos SQLite en memoria para pruebas
        cls.engine = create_engine('sqlite:///:memory:')
        Base.metadata.create_all(cls.engine)
        cls.Session = sessionmaker(bind=cls.engine)

    def setUp(self):
        # Crear una nueva sesión para cada prueba
        # Es crucial que cada test tenga su propia sesión aislada y que los datos se limpien.
        # SQLAlchemy con get_session() ya maneja la sesión y el commit/rollback
        # Por lo tanto, no necesitamos pasar self.session a los controladores directamente.
        # Los controladores usarán get_session() internamente.
        Base.metadata.drop_all(self.engine)
        Base.metadata.create_all(self.engine)

    def tearDown(self):
        # No es necesario cerrar la sesión aquí si get_session() la maneja.
        pass

    def test_guardar_cliente_nuevo(self):
        cliente = guardar_cliente("1234567", "Juan Perez", "juan@example.com", "123456789", "Calle Falsa 123")
        self.assertIsNotNone(cliente.id)
        self.assertEqual(cliente.nombre, "Juan Perez")
        self.assertEqual(cliente.email, "juan@example.com")

    def test_guardar_cliente_existente(self):
        # Usar get_session para asegurar que el primer cliente se persista antes de la actualización
        with get_session() as session:
            session.add(Cliente(ci="1234567", nombre="Juan Perez", email="juan@example.com", telefono="123456789", direccion="Calle Falsa 123"))
            session.commit()
        
        cliente_actualizado = guardar_cliente("1234567", "Juan Perez Actualizado", "juan.nuevo@example.com", "987654321", "Calle Verdadera 456")
        self.assertEqual(cliente_actualizado.nombre, "Juan Perez Actualizado")
        self.assertEqual(cliente_actualizado.email, "juan.nuevo@example.com")

    def test_validar_cliente_datos_valido(self):
        es_valido, mensaje = validar_cliente_datos("12345", "Ana Lopez", "ana@example.com", "5551234")
        self.assertTrue(es_valido)
        self.assertEqual(mensaje, "")

    def test_validar_cliente_datos_invalido(self):
        es_valido, mensaje = validar_cliente_datos("", "Ana Lopez", "ana@example.com", "5551234")
        self.assertFalse(es_valido)
        self.assertIn("obligatorios", mensaje)

        es_valido, mensaje = validar_cliente_datos("123", "Ana Lopez", "ana@example.com", "5551234")
        self.assertFalse(es_valido)
        self.assertIn("inválida", mensaje)

        es_valido, mensaje = validar_cliente_datos("1234567", "Ana Lopez", "email_invalido", "5551234")
        self.assertFalse(es_valido)
        self.assertIn("correo electrónico inválido", mensaje)

    def test_guardar_pedido(self):
        cliente = guardar_cliente("1234567", "Test Cliente", "test@test.com", "123", "dir")
        pedido = guardar_pedido("Producto A", "Desc A", 2, 100.0, "Contado", datetime.date.today(), "pendiente", cliente.id)
        self.assertIsNotNone(pedido.id)
        self.assertEqual(pedido.producto, "Producto A")
        self.assertEqual(pedido.precio_total, 200.0)

        # Verificar que se registró un evento en el historial
        historial = obtener_historial_completo_pedido(pedido.id)
        self.assertEqual(len(historial), 1)
        self.assertEqual(historial[0].estado, "pendiente")

    def test_obtener_pedidos(self):
        cliente1 = guardar_cliente("C1", "Cliente Uno", "c1@c.com", "1", "dir1")
        cliente2 = guardar_cliente("C2", "Cliente Dos", "c2@c.com", "2", "dir2")

        guardar_pedido("Producto X", "Desc X", 1, 50.0, "Contado", datetime.date.today(), "pendiente", cliente1.id)
        guardar_pedido("Producto Y", "Desc Y", 1, 75.0, "Fraccionado", datetime.date.today(), "en proceso", cliente1.id)
        guardar_pedido("Producto Z", "Desc Z", 1, 100.0, "Contado", datetime.date.today(), "listo", cliente2.id)

        with get_session() as session:
            controller = PedidoController(session)
            all_pedidos = controller.obtener_pedidos()
            self.assertEqual(len(all_pedidos), 3)

            pedidos_cliente1 = controller.obtener_pedidos(cliente_ci="C1")
            self.assertEqual(len(pedidos_cliente1), 2)

            pedidos_producto_x = controller.obtener_pedidos(producto="Producto X")
            self.assertEqual(len(pedidos_producto_x), 1)

            pedidos_estado_pendiente = controller.obtener_pedidos(estado="pendiente")
            self.assertEqual(len(pedidos_estado_pendiente), 1)

    def test_guardar_pago(self):
        cliente = guardar_cliente("C3", "Cliente Pago", "cp@c.com", "3", "dir3")
        pedido = guardar_pedido("Servicio", "Instalacion", 1, 500.0, "Fraccionado", datetime.date.today(), "pendiente", cliente.id)

        # Primer pago parcial
        pago1 = guardar_pago(pedido.id, 200.0, datetime.date.today(), "Efectivo", "realizado")
        self.assertIsNotNone(pago1.id)
        
        # Obtener el pedido actualizado de una nueva sesión para asegurar que los cambios se persistan
        with get_session() as session:
            pedido_actualizado = session.query(Pedido).get(pedido.id)
            self.assertIsNotNone(pedido_actualizado) # Asegurarse de que el pedido no es None
            controller = PagoController(session)
            saldo, total = controller.calcular_saldo_pendiente(pedido.id)
            self.assertEqual(saldo, 300.0)
            self.assertEqual(total, 500.0)
            self.assertEqual(pedido_actualizado.estado, "pendiente")

        # Segundo pago, completando el total
        pago2 = guardar_pago(pedido.id, 300.0, datetime.date.today(), "Transferencia", "realizado")
        
        with get_session() as session:
            pedido_actualizado = session.query(Pedido).get(pedido.id)
            self.assertIsNotNone(pedido_actualizado) # Asegurarse de que el pedido no es None
            controller = PagoController(session)
            saldo, total = controller.calcular_saldo_pendiente(pedido.id)
            self.assertEqual(saldo, 0.0)
            self.assertEqual(pedido_actualizado.estado, "pagado")

    def test_registrar_historial_evento(self):
        cliente = guardar_cliente("C4", "Cliente Historial", "ch@c.com", "4", "dir4")
        pedido = guardar_pedido("Producto Historial", "Desc Historial", 1, 10.0, "Contado", datetime.date.today(), "pendiente", cliente.id)

        registrar_historial_evento(pedido.id, "en proceso", "Inició la producción")
        registrar_historial_evento(pedido.id, "listo", "Producto terminado, listo para entrega")

        historial = obtener_historial_completo_pedido(pedido.id)
        self.assertEqual(len(historial), 3) # Incluye el evento inicial de guardar_pedido
        self.assertEqual(historial[1].estado, "en proceso")
        self.assertEqual(historial[2].estado, "listo")

if __name__ == '__main__':
    unittest.main()