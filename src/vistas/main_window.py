from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QTabWidget, QVBoxLayout, QLabel
from .pedidos_tab import PedidosTab
from .registro_tab import RegistroTab
from .inventario_tab import InventarioTab
from .pagos_tab import PagosTab
from .reportes_tab import ReportesTab

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gestión de Pedidos")
        self.resize(800, 600)
        tab_widget = QTabWidget()
        tab_widget.addTab(PedidosTab(), "Pedidos")
        tab_widget.addTab(RegistroTab(), "Registro de Cliente")
        tab_widget.addTab(PagosTab(), "Pagos")
        tab_widget.addTab(InventarioTab(), "Inventario")
        tab_widget.addTab(ReportesTab(), "Reportes")
        self.setCentralWidget(tab_widget)

def run_app():
    import sys
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())