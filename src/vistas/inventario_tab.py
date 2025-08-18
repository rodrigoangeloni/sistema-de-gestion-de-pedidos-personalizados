try:
    from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox, QFormLayout, QTableWidget, QTableWidgetItem, QHeaderView
except ImportError:
    raise ImportError("PyQt5 no está instalado. Instala con 'pip install PyQt5'")

from src.modelos.producto import Producto
from src.modelos.inventario import Inventario
from src.db import SessionLocal # Usar SessionLocal

class InventarioTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        form_layout = QFormLayout()

        self.producto_id_input = QLineEdit()
        self.cantidad_input = QLineEdit()

        form_layout.addRow("ID Producto:", self.producto_id_input)
        form_layout.addRow("Cantidad:", self.cantidad_input)

        self.guardar_btn = QPushButton("Actualizar Inventario")
        self.guardar_btn.clicked.connect(self.actualizar_inventario)

        self.inventario_table = QTableWidget()
        self.inventario_table.setColumnCount(3)
        self.inventario_table.setHorizontalHeaderLabels(["ID Producto", "Producto", "Cantidad"])
        header = self.inventario_table.horizontalHeader() # Obtener el encabezado
        if header: # Verificar si el encabezado no es None
            header.setSectionResizeMode(QHeaderView.Stretch)
        self.inventario_table.setEditTriggers(QTableWidget.NoEditTriggers)

        layout.addWidget(QLabel("Gestión de Inventario. Actualiza las cantidades de productos."))
        layout.addLayout(form_layout)
        layout.addWidget(self.guardar_btn)
        layout.addWidget(self.inventario_table)
        self.setLayout(layout)

        self.cargar_inventario()

    def cargar_inventario(self):
        self.inventario_table.setRowCount(0)
        with SessionLocal() as session: # Usar SessionLocal
            inventarios = session.query(Inventario).all()
            for row_idx, inv in enumerate(inventarios):
                self.inventario_table.insertRow(row_idx)
                self.inventario_table.setItem(row_idx, 0, QTableWidgetItem(str(inv.producto_id)))
                self.inventario_table.setItem(row_idx, 1, QTableWidgetItem(inv.producto.nombre if inv.producto else "N/A"))
                self.inventario_table.setItem(row_idx, 2, QTableWidgetItem(str(inv.cantidad)))

    def actualizar_inventario(self):
        producto_id = self.producto_id_input.text().strip()
        cantidad_str = self.cantidad_input.text().strip()

        if not producto_id or not cantidad_str:
            QMessageBox.warning(self, "Validación", "ID Producto y Cantidad son obligatorios.")
            return

        try:
            producto_id = int(producto_id)
            cantidad = int(cantidad_str)
        except ValueError:
            QMessageBox.warning(self, "Validación", "ID Producto y Cantidad deben ser números válidos.")
            return

        with SessionLocal() as session: # Usar SessionLocal
            inventario = session.query(Inventario).filter_by(producto_id=producto_id).first()
            if inventario:
                inventario.cantidad = cantidad
            else:
                producto = session.query(Producto).get(producto_id)
                if not producto:
                    QMessageBox.warning(self, "Error", "Producto no encontrado.")
                    return
                nuevo_inventario = Inventario(producto_id=producto_id, cantidad=cantidad)
                session.add(nuevo_inventario)
            
            try:
                session.commit()
                QMessageBox.information(self, "Éxito", "Inventario actualizado correctamente.")
                self.producto_id_input.clear()
                self.cantidad_input.clear()
                self.cargar_inventario()
            except Exception as e:
                session.rollback()
                QMessageBox.critical(self, "Error", f"Error al actualizar inventario: {str(e)}")