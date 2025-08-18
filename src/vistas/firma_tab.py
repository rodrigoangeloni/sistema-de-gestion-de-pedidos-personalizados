try:
    from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox, QComboBox, QDateEdit, QTableWidget, QTableWidgetItem, QHeaderView
except ImportError:
    raise ImportError("PyQt5 no está instalado. Instala con 'pip install PyQt5'")

import datetime
from src.modelos.pedido import Pedido
from src.modelos.cliente import Cliente
from src.modelos.firma_digital import FirmaDigital
from src.db import get_session # Usar get_session

class FirmaTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()

        self.pedido_combo = QComboBox()
        self.cargar_pedidos()

        self.cliente_combo = QComboBox()
        self.cargar_clientes()

        self.fecha_input = QDateEdit()
        self.fecha_input.setDate(datetime.date.today())
        self.recibido_por_input = QLineEdit()
        self.firma_digital_input = QLineEdit() # Esto podría ser un campo para un hash o ruta a imagen

        form_layout = QVBoxLayout()
        form_layout.addWidget(QLabel("<h2>Registrar Firma Digital de Entrega</h2>"))
        form_layout.addWidget(QLabel("Pedido:"))
        form_layout.addWidget(self.pedido_combo)
        form_layout.addWidget(QLabel("Cliente:"))
        form_layout.addWidget(self.cliente_combo)
        form_layout.addWidget(QLabel("Fecha de Entrega:"))
        form_layout.addWidget(self.fecha_input)
        form_layout.addWidget(QLabel("Recibido por:"))
        form_layout.addWidget(self.recibido_por_input)
        form_layout.addWidget(QLabel("Firma Digital (Hash/Ruta):"))
        form_layout.addWidget(self.firma_digital_input)

        self.guardar_btn = QPushButton("Registrar Entrega con Firma")
        self.guardar_btn.clicked.connect(self.registrar_entrega)

        self.firmas_table = QTableWidget()
        self.firmas_table.setColumnCount(5)
        self.firmas_table.setHorizontalHeaderLabels(["ID Pedido", "Cliente", "Fecha", "Recibido Por", "Firma Digital"])
        self.firmas_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.firmas_table.setEditTriggers(QTableWidget.NoEditTriggers)

        layout.addLayout(form_layout)
        layout.addWidget(self.guardar_btn)
        layout.addWidget(self.firmas_table)
        self.setLayout(layout)

        self.cargar_firmas()

    def cargar_pedidos(self):
        self.pedido_combo.clear()
        with get_session() as session:
            pedidos = session.query(Pedido).all()
            for pedido in pedidos:
                self.pedido_combo.addItem(f"{pedido.producto} (ID: {pedido.id})", pedido.id)

    def cargar_clientes(self):
        self.cliente_combo.clear()
        with get_session() as session:
            clientes = session.query(Cliente).all()
            for cliente in clientes:
                self.cliente_combo.addItem(f"{cliente.nombre} (CI: {cliente.ci})", cliente.id)

    def registrar_entrega(self):
        pedido_id = self.pedido_combo.currentData()
        cliente_id = self.cliente_combo.currentData()
        fecha = self.fecha_input.date().toPyDate()
        recibido_por = self.recibido_por_input.text().strip()
        firma_digital = self.firma_digital_input.text().strip()

        if not pedido_id or not cliente_id or not recibido_por or not firma_digital:
            QMessageBox.warning(self, "Validación", "Todos los campos son obligatorios.")
            return

        with get_session() as session:
            try:
                nueva_firma = FirmaDigital(
                    pedido_id=pedido_id,
                    cliente_id=cliente_id,
                    fecha=fecha,
                    recibido_por=recibido_por,
                    firma_digital=firma_digital
                )
                session.add(nueva_firma)
                session.commit()
                QMessageBox.information(self, "Éxito", "Entrega con firma digital registrada correctamente.")
                self.recibido_por_input.clear()
                self.firma_digital_input.clear()
                self.cargar_firmas()
            except Exception as e:
                session.rollback()
                QMessageBox.critical(self, "Error", f"Error al registrar entrega: {str(e)}")

    def cargar_firmas(self):
        self.firmas_table.setRowCount(0)
        with get_session() as session:
            firmas = session.query(FirmaDigital).all()
            for row_idx, firma in enumerate(firmas):
                self.firmas_table.insertRow(row_idx)
                self.firmas_table.setItem(row_idx, 0, QTableWidgetItem(str(firma.pedido_id)))
                
                # Obtener nombre del cliente y producto del pedido
                pedido = session.query(Pedido).get(firma.pedido_id)
                cliente = session.query(Cliente).get(firma.cliente_id)
                
                pedido_info = pedido.producto if pedido else "N/A"
                cliente_info = cliente.nombre if cliente else "N/A"

                self.firmas_table.setItem(row_idx, 1, QTableWidgetItem(f"{cliente_info} (Pedido: {pedido_info})"))
                self.firmas_table.setItem(row_idx, 2, QTableWidgetItem(firma.fecha.strftime('%d/%m/%Y')))
                self.firmas_table.setItem(row_idx, 3, QTableWidgetItem(firma.recibido_por))
                self.firmas_table.setItem(row_idx, 4, QTableWidgetItem(firma.firma_digital))