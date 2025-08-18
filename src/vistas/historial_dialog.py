from PyQt5.QtWidgets import QDialog, QVBoxLayout, QTableWidget, QTableWidgetItem, QHeaderView, QLabel
from PyQt5.QtCore import Qt
from src.db import SessionLocal
from src.controladores.historial_controller import obtener_historial_completo_pedido

class HistorialDialog(QDialog):
    def __init__(self, pedido_id, parent=None):
        super().__init__(parent)
        self.setWindowTitle(f"Historial del Pedido ID: {pedido_id}")
        self.setGeometry(100, 100, 600, 400) # x, y, width, height
        
        main_layout = QVBoxLayout(self)
        main_layout.addWidget(QLabel(f"<h3>Historial de Cambios para Pedido ID: {pedido_id}</h3>"))

        self.historial_table = QTableWidget()
        self.historial_table.setColumnCount(3) # Fecha, Estado, Observación
        self.historial_table.setHorizontalHeaderLabels(["Fecha", "Estado", "Observación"])
        header = self.historial_table.horizontalHeader()
        if header:
            header.setSectionResizeMode(QHeaderView.Stretch)
        self.historial_table.setEditTriggers(QTableWidget.NoEditTriggers)
        
        main_layout.addWidget(self.historial_table)
        
        self.cargar_historial(pedido_id)

    def cargar_historial(self, pedido_id):
        with SessionLocal() as session:
            historial_items = obtener_historial_completo_pedido(session, pedido_id)
        
        self.historial_table.setRowCount(0) # Limpiar tabla
        for row_idx, item in enumerate(historial_items):
            self.historial_table.insertRow(row_idx)
            self.historial_table.setItem(row_idx, 0, QTableWidgetItem(item.fecha.strftime('%d/%m/%Y %H:%M:%S')))
            self.historial_table.setItem(row_idx, 1, QTableWidgetItem(item.estado.capitalize()))
            self.historial_table.setItem(row_idx, 2, QTableWidgetItem(item.observacion if item.observacion else ""))