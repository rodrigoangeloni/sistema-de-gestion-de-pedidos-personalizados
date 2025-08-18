try:
    from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QComboBox, QTableWidget, QTableWidgetItem, QHeaderView, QMessageBox
except ImportError:
    raise ImportError("PyQt5 no está instalado. Instala con 'pip install PyQt5'")

from src.modelos.pedido import Pedido
from src.modelos.cliente import Cliente
from src.modelos.pago import Pago
from src.modelos.historial import HistorialPedido
from src.db import SessionLocal # Usar SessionLocal

class ReportesTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()

        self.reporte_combo = QComboBox()
        self.reporte_combo.addItems(["Pedidos por Estado", "Pagos por Método", "Historial de Pedido"])
        self.generar_btn = QPushButton("Generar Reporte")
        self.generar_btn.clicked.connect(self.generar_reporte)

        self.report_table = QTableWidget()
        header = self.report_table.horizontalHeader() # Obtener el encabezado
        if header: # Verificar si el encabezado no es None
            header.setSectionResizeMode(QHeaderView.Stretch)

        layout.addWidget(QLabel("<h2>Generación de Reportes</h2>"))
        layout.addWidget(self.reporte_combo)
        layout.addWidget(self.generar_btn)
        layout.addWidget(self.report_table)
        self.setLayout(layout)

    def generar_reporte(self):
        reporte_seleccionado = self.reporte_combo.currentText()
        if reporte_seleccionado == "Pedidos por Estado":
            self.reporte_pedidos_por_estado()
        elif reporte_seleccionado == "Pagos por Método":
            self.reporte_pagos_por_metodo()
        elif reporte_seleccionado == "Historial de Pedido":
            self.reporte_historial_de_pedido()

    def reporte_pedidos_por_estado(self):
        self.report_table.clear()
        self.report_table.setColumnCount(2)
        self.report_table.setHorizontalHeaderLabels(["Estado", "Cantidad de Pedidos"])
        
        with SessionLocal() as session: # Usar SessionLocal
            from sqlalchemy import func
            resultados = session.query(Pedido.estado, func.count(Pedido.id)).group_by(Pedido.estado).all()
        
        self.report_table.setRowCount(len(resultados))
        for row_idx, (estado, cantidad) in enumerate(resultados):
            self.report_table.setItem(row_idx, 0, QTableWidgetItem(estado.capitalize()))
            self.report_table.setItem(row_idx, 1, QTableWidgetItem(str(cantidad)))

    def reporte_pagos_por_metodo(self):
        self.report_table.clear()
        self.report_table.setColumnCount(2)
        self.report_table.setHorizontalHeaderLabels(["Método de Pago", "Total Pagado"])
        
        with SessionLocal() as session: # Usar SessionLocal
            from sqlalchemy import func
            resultados = session.query(Pago.metodo, func.sum(Pago.monto)).group_by(Pago.metodo).all()
        
        self.report_table.setRowCount(len(resultados))
        for row_idx, (metodo, total_pagado) in enumerate(resultados):
            self.report_table.setItem(row_idx, 0, QTableWidgetItem(metodo))
            self.report_table.setItem(row_idx, 1, QTableWidgetItem(f"${total_pagado:,.2f}"))

    def reporte_historial_de_pedido(self):
        # Este reporte requeriría seleccionar un pedido específico.
        # Por simplicidad, aquí mostraremos un ejemplo o un mensaje.
        QMessageBox.information(self, "Reporte de Historial", "Para ver el historial de un pedido, vaya a la pestaña 'Pedidos' y haga clic en 'Ver Historial' para el pedido deseado.")
        self.report_table.clear()
        self.report_table.setColumnCount(1)
        self.report_table.setHorizontalHeaderLabels(["Mensaje"])
        self.report_table.setRowCount(1)
        self.report_table.setItem(0, 0, QTableWidgetItem("Seleccione un pedido en la pestaña 'Pedidos' para ver su historial."))