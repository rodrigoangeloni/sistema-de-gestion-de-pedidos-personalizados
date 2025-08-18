try:
    from PyQt5.QtWidgets import (
        QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox,
        QFormLayout, QComboBox, QDateEdit, QSpinBox, QHBoxLayout,
        QTableWidget, QTableWidgetItem, QHeaderView, QDialog
    )
except ImportError:
    raise ImportError("PyQt5 no está instalado. Instala con 'pip install PyQt5'")

from PyQt5.QtCore import QDate, Qt
from src.controladores.pedido_controller import guardar_pedido, obtener_pedidos
from src.api_v1.schemas.pedido_schemas import PedidoCreate
from datetime import datetime
from src.controladores.cliente_controller import obtener_clientes
from src.db import SessionLocal # Importar SessionLocal para gestionar la sesión de DB
from src.vistas.historial_dialog import HistorialDialog # Importar el nuevo diálogo de historial

class PedidosTab(QWidget):
    def __init__(self):
        super().__init__()
        main_layout = QVBoxLayout()
        
        # --- Sección de Registro de Pedidos ---
        registro_group_layout = QVBoxLayout()
        registro_group_layout.addWidget(QLabel("<h2>Registro de Nuevo Pedido</h2>"))
        
        form_layout = QFormLayout()
        
        self.cliente_combo = QComboBox()
        
        self.refresh_clientes_btn = QPushButton("Actualizar Clientes")
        self.refresh_clientes_btn.clicked.connect(self.cargar_clientes)
        
        cliente_layout = QHBoxLayout()
        cliente_layout.addWidget(self.cliente_combo)
        cliente_layout.addWidget(self.refresh_clientes_btn)
        
        self.producto_input = QLineEdit()
        self.descripcion_input = QLineEdit()
        self.cantidad_input = QSpinBox()
        self.cantidad_input.setMinimum(1)
        self.precio_input = QLineEdit()
        self.modalidad_combo = QComboBox()
        self.modalidad_combo.addItems(["Contado", "Fraccionado"])
        self.fecha_entrega_input = QDateEdit()
        self.fecha_entrega_input.setDate(QDate.currentDate())
        self.estado_combo = QComboBox()
        self.estado_combo.addItems(["pendiente", "en proceso", "listo", "entregado"])
        
        form_layout.addRow("Cliente:", cliente_layout)
        form_layout.addRow("Producto:", self.producto_input)
        form_layout.addRow("Descripción:", self.descripcion_input)
        form_layout.addRow("Cantidad:", self.cantidad_input)
        form_layout.addRow("Precio unitario:", self.precio_input)
        form_layout.addRow("Modalidad de pago:", self.modalidad_combo)
        form_layout.addRow("Fecha estimada de entrega:", self.fecha_entrega_input)
        form_layout.addRow("Estado:", self.estado_combo)
        
        self.guardar_btn = QPushButton("Guardar Pedido")
        self.guardar_btn.clicked.connect(self.guardar_pedido)
        
        registro_group_layout.addLayout(form_layout)
        registro_group_layout.addWidget(self.guardar_btn)
        main_layout.addLayout(registro_group_layout)
        
        # --- Sección de Búsqueda y Visualización de Pedidos ---
        main_layout.addWidget(QLabel("<h2>Buscar y Ver Pedidos</h2>"))
        
        search_layout = QHBoxLayout()
        self.search_ci_input = QLineEdit()
        self.search_ci_input.setPlaceholderText("C.I. del Cliente")
        self.search_producto_input = QLineEdit()
        self.search_producto_input.setPlaceholderText("Nombre del Producto")
        self.search_estado_combo = QComboBox()
        self.search_estado_combo.addItems(["", "pendiente", "en proceso", "listo", "entregado"]) # Opción vacía para todos
        self.search_btn = QPushButton("Buscar Pedidos")
        self.search_btn.clicked.connect(self.buscar_pedidos)
        
        search_layout.addWidget(QLabel("Buscar por:"))
        search_layout.addWidget(self.search_ci_input)
        search_layout.addWidget(self.search_producto_input)
        search_layout.addWidget(self.search_estado_combo)
        search_layout.addWidget(self.search_btn)
        
        main_layout.addLayout(search_layout)
        
        self.pedidos_table = QTableWidget()
        self.pedidos_table.setColumnCount(10) # Añadir columna para "Acciones" (Ver Historial)
        self.pedidos_table.setHorizontalHeaderLabels([
            "ID", "Cliente (C.I.)", "Producto", "Cant.", "P. Unitario", "P. Total",
            "Modalidad", "F. Entrega", "Estado", "Acciones" # Nueva columna
        ])
        self.pedidos_table.setEditTriggers(QTableWidget.NoEditTriggers) # Hacer la tabla no editable
        
        # Obtener la cabecera y establecer el modo de redimensionamiento
        header = self.pedidos_table.horizontalHeader()
        if header: # Asegurarse de que el encabezado no sea None
            header.setSectionResizeMode(QHeaderView.Stretch) # Aplicar a todas las columnas
        
        main_layout.addWidget(self.pedidos_table)
        
        self.setLayout(main_layout)
        
        # Cargar clientes iniciales después de inicializar self.guardar_btn
        self.cargar_clientes()
        # Cargar pedidos iniciales al abrir la pestaña
        self.buscar_pedidos()

    def cargar_clientes(self):
        self.cliente_combo.clear()
        with SessionLocal() as session: # Usar SessionLocal para obtener la sesión
            clientes_data = obtener_clientes(session) # Pasar la sesión a obtener_clientes
        if not clientes_data:
            self.cliente_combo.addItem("No hay clientes registrados", None)
            self.guardar_btn.setEnabled(False)
        else:
            for cliente in clientes_data:
                nombre = cliente.nombre
                ci = cliente.ci
                id_cliente = cliente.id
                self.cliente_combo.addItem(f"{nombre} ({ci})", id_cliente)
            self.guardar_btn.setEnabled(True)

    def guardar_pedido(self):
        cliente_id = self.cliente_combo.currentData()
        producto = self.producto_input.text().strip()
        descripcion = self.descripcion_input.text().strip()
        cantidad = self.cantidad_input.value()
        try:
            precio_unitario = float(self.precio_input.text().strip())
        except ValueError:
            QMessageBox.warning(self, "Validación", "Precio unitario inválido.")
            return
        modalidad_pago = self.modalidad_combo.currentText()
        fecha_entrega = self.fecha_entrega_input.date().toPyDate()
        estado = self.estado_combo.currentText()
        
        if not producto or cantidad < 1 or precio_unitario <= 0 or cliente_id is None:
            QMessageBox.warning(self, "Validación", "Producto, cantidad, precio y selección de cliente son obligatorios y válidos.")
            return

        try:
            # Crear un objeto PedidoCreate
            pedido_data = PedidoCreate(
                producto=producto,
                descripcion=descripcion,
                cantidad=cantidad,
                precio_unitario=precio_unitario,
                precio_total=cantidad * precio_unitario, # Calcular precio_total
                modalidad_pago=modalidad_pago,
                fecha_entrega=datetime.combine(fecha_entrega, datetime.min.time()),
                estado=estado,
                cliente_id=cliente_id,
                fecha_vencimiento=datetime.combine(fecha_entrega, datetime.min.time()), # Por simplicidad, misma que fecha_entrega
                monto_pagado=0.0, # Inicialmente 0
                saldo_pendiente=cantidad * precio_unitario, # Inicialmente igual a precio_total
                estado_pago="pendiente" # Estado de pago inicial
            )
            
            with SessionLocal() as session:
                guardar_pedido(session, pedido_data)

            QMessageBox.information(self, "Éxito", "Pedido guardado correctamente.")
            
            # Limpiar campos después de guardar
            self.producto_input.clear()
            self.descripcion_input.clear()
            self.cantidad_input.setValue(1)
            self.precio_input.clear()
            self.modalidad_combo.setCurrentIndex(0)
            self.fecha_entrega_input.setDate(QDate.currentDate())
            self.estado_combo.setCurrentIndex(0)
            
            self.buscar_pedidos() # Refrescar la tabla de pedidos
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al guardar: {str(e)}")

    def buscar_pedidos(self):
        cliente_ci = self.search_ci_input.text().strip()
        producto = self.search_producto_input.text().strip()
        estado = self.search_estado_combo.currentText()
        
        # Si el estado es vacío, se interpreta como "todos los estados"
        if estado == "":
            estado = None

        with SessionLocal() as session:
            pedidos = obtener_pedidos(session,
                cliente_ci=cliente_ci if cliente_ci else None,
                producto=producto if producto else None,
                estado=estado
            )
        
        self.pedidos_table.setRowCount(0) # Limpiar tabla
        for row_idx, pedido in enumerate(pedidos):
            self.pedidos_table.insertRow(row_idx)
            self.pedidos_table.setItem(row_idx, 0, QTableWidgetItem(str(pedido.id)))
            
            # Obtener nombre y C.I. del cliente asociado
            cliente_info = ""
            if pedido.cliente: # Asumiendo que el modelo Pedido tiene una relación 'cliente'
                cliente_info = f"{pedido.cliente.nombre} ({pedido.cliente.ci})"
            self.pedidos_table.setItem(row_idx, 1, QTableWidgetItem(cliente_info))
            
            self.pedidos_table.setItem(row_idx, 2, QTableWidgetItem(pedido.producto))
            self.pedidos_table.setItem(row_idx, 3, QTableWidgetItem(str(pedido.cantidad)))
            self.pedidos_table.setItem(row_idx, 4, QTableWidgetItem(f"${pedido.precio_unitario:,.2f}"))
            self.pedidos_table.setItem(row_idx, 5, QTableWidgetItem(f"${pedido.precio_total:,.2f}"))
            self.pedidos_table.setItem(row_idx, 6, QTableWidgetItem(pedido.modalidad_pago))
            
            # Asegurarse de que fecha_entrega sea un objeto de fecha/hora antes de formatear
            if isinstance(pedido.fecha_entrega, (datetime, QDate)):
                self.pedidos_table.setItem(row_idx, 7, QTableWidgetItem(pedido.fecha_entrega.strftime('%d/%m/%Y')))
            else:
                self.pedidos_table.setItem(row_idx, 7, QTableWidgetItem(str(pedido.fecha_entrega))) # Mostrar como string si no es fecha
            
            self.pedidos_table.setItem(row_idx, 8, QTableWidgetItem(pedido.estado.capitalize()))

            # Añadir botón "Ver Historial"
            ver_historial_btn = QPushButton("Ver Historial")
            ver_historial_btn.clicked.connect(lambda _, p_id=pedido.id: self.mostrar_historial(p_id))
            self.pedidos_table.setCellWidget(row_idx, 9, ver_historial_btn) # Columna 9 para acciones

    def mostrar_historial(self, pedido_id):
        dialog = HistorialDialog(pedido_id, self)
        dialog.exec_() # Mostrar el diálogo de forma modal