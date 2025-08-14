try:
    from PyQt5.QtWidgets import (
        QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox,
        QFormLayout, QComboBox, QDateEdit, QHBoxLayout, QTableWidget, QTableWidgetItem, QHeaderView
    )
except ImportError:
    raise ImportError("PyQt5 no está instalado. Instala con 'pip install PyQt5'")

from PyQt5.QtCore import QDate, Qt
from controladores.pago_controller import guardar_pago, PagoController
from controladores.pedido_controller import PedidoController # Para obtener pedidos
from db import get_session

class PagosTab(QWidget):
    def __init__(self):
        super().__init__()
        main_layout = QVBoxLayout()
        
        # --- Sección de Registro de Pagos ---
        registro_group_layout = QVBoxLayout()
        registro_group_layout.addWidget(QLabel("<h2>Registro de Nuevo Pago</h2>"))
        
        form_layout = QFormLayout()
        
        self.pedido_combo = QComboBox()
        
        self.refresh_pedidos_btn = QPushButton("Actualizar Pedidos")
        self.refresh_pedidos_btn.clicked.connect(self.cargar_pedidos)
        
        pedido_layout = QHBoxLayout()
        pedido_layout.addWidget(self.pedido_combo)
        pedido_layout.addWidget(self.refresh_pedidos_btn)
        
        self.monto_input = QLineEdit()
        self.fecha_input = QDateEdit()
        self.fecha_input.setDate(QDate.currentDate())
        self.metodo_input = QComboBox()
        self.metodo_input.addItems(["Efectivo", "Transferencia", "Tarjeta"])
        self.estado_input = QComboBox()
        self.estado_input.addItems(["realizado", "pendiente"]) # Estado del pago
        
        self.saldo_label = QLabel("Saldo Pendiente: $0.00 / $0.00") # Etiqueta para mostrar saldo
        
        form_layout.addRow("Pedido:", pedido_layout)
        form_layout.addRow("Monto:", self.monto_input)
        form_layout.addRow("Fecha:", self.fecha_input)
        form_layout.addRow("Método:", self.metodo_input)
        form_layout.addRow("Estado del Pago:", self.estado_input)
        form_layout.addRow(self.saldo_label)
        
        self.guardar_btn = QPushButton("Registrar Pago")
        self.guardar_btn.clicked.connect(self.guardar_pago)
        
        registro_group_layout.addLayout(form_layout)
        registro_group_layout.addWidget(self.guardar_btn)
        main_layout.addLayout(registro_group_layout)
        
        # --- Sección de Visualización de Pagos por Pedido ---
        main_layout.addWidget(QLabel("<h2>Pagos del Pedido Seleccionado</h2>"))
        
        self.pagos_table = QTableWidget()
        self.pagos_table.setColumnCount(5) # ID, Monto, Fecha, Método, Estado
        self.pagos_table.setHorizontalHeaderLabels(["ID Pago", "Monto", "Fecha", "Método", "Estado"])
        self.pagos_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.pagos_table.setEditTriggers(QTableWidget.NoEditTriggers)
        
        main_layout.addWidget(self.pagos_table)
        
        self.setLayout(main_layout)
        
        # Conectar la selección del combo box a la actualización de pagos y saldo
        self.pedido_combo.currentIndexChanged.connect(self.actualizar_info_pedido)
        
        # Cargar clientes iniciales después de inicializar self.guardar_btn
        self.cargar_pedidos()
        # Cargar información inicial al abrir la pestaña
        self.actualizar_info_pedido()

    def cargar_pedidos(self):
        """Carga los pedidos en el QComboBox."""
        self.pedido_combo.clear()
        with get_session() as session:
            controller = PedidoController(session)
            pedidos_data = controller.obtener_pedidos() # Obtener todos los pedidos como tuplas
        
        if not pedidos_data:
            self.pedido_combo.addItem("No hay pedidos registrados", None)
            self.guardar_btn.setEnabled(False)
        else:
            for pedido_id, producto, precio_total, cliente_nombre, cliente_ci in pedidos_data:
                self.pedido_combo.addItem(f"Pedido ID: {pedido_id} - {producto} (Total: ${precio_total:,.2f})", pedido_id)
            self.guardar_btn.setEnabled(True)
        self.actualizar_info_pedido() # Actualizar info después de recargar pedidos

    def actualizar_info_pedido(self):
        """Actualiza la tabla de pagos y el saldo pendiente para el pedido seleccionado."""
        pedido_id = self.pedido_combo.currentData()
        self.pagos_table.setRowCount(0) # Limpiar tabla de pagos
        self.saldo_label.setText("Saldo Pendiente: $0.00 / $0.00")
        
        if pedido_id is None:
            return

        with get_session() as session:
            pago_controller = PagoController(session)
            pagos = pago_controller.obtener_pagos_por_pedido(pedido_id)
            saldo_pendiente, precio_total = pago_controller.calcular_saldo_pendiente(pedido_id)

        if saldo_pendiente is not None:
            self.saldo_label.setText(f"Saldo Pendiente: ${saldo_pendiente:,.2f} / ${precio_total:,.2f}")
        
        for row_idx, pago in enumerate(pagos):
            self.pagos_table.insertRow(row_idx)
            self.pagos_table.setItem(row_idx, 0, QTableWidgetItem(str(pago.id)))
            self.pagos_table.setItem(row_idx, 1, QTableWidgetItem(f"${pago.monto:,.2f}"))
            self.pagos_table.setItem(row_idx, 2, QTableWidgetItem(pago.fecha.strftime('%d/%m/%Y')))
            self.pagos_table.setItem(row_idx, 3, QTableWidgetItem(pago.metodo))
            self.pagos_table.setItem(row_idx, 4, QTableWidgetItem(pago.estado.capitalize()))

    def guardar_pago(self):
        pedido_id = self.pedido_combo.currentData()
        if pedido_id is None:
            QMessageBox.warning(self, "Validación", "Debe seleccionar un pedido.")
            return

        try:
            monto = float(self.monto_input.text().strip())
        except ValueError:
            QMessageBox.warning(self, "Validación", "Monto inválido. Ingrese un número.")
            return
        
        if monto <= 0:
            QMessageBox.warning(self, "Validación", "El monto debe ser mayor a cero.")
            return

        fecha = self.fecha_input.date().toPyDate()
        metodo = self.metodo_input.currentText()
        estado = self.estado_input.currentText() # Estado del pago: "realizado" o "pendiente"

        try:
            guardar_pago(
                pedido_id=pedido_id,
                monto=monto,
                fecha=fecha,
                metodo=metodo,
                estado=estado
            )
            QMessageBox.information(self, "Éxito", "Pago registrado correctamente.")
            self.monto_input.clear()
            self.fecha_input.setDate(QDate.currentDate())
            self.metodo_input.setCurrentIndex(0)
            self.estado_input.setCurrentIndex(0)
            self.actualizar_info_pedido() # Refrescar la tabla de pagos y el saldo
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al registrar pago: {str(e)}")