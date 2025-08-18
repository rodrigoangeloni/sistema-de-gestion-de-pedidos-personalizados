try:
    from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox, QFormLayout
except ImportError:
    raise ImportError("PyQt5 no está instalado. Instala con 'pip install PyQt5'")

from src.controladores.cliente_controller import guardar_cliente, validar_cliente_datos # Importar la función de validación
from src.db import SessionLocal # Importar SessionLocal

class RegistroTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        form_layout = QFormLayout()

        self.ci_input = QLineEdit()
        self.nombre_input = QLineEdit()
        self.email_input = QLineEdit()
        self.telefono_input = QLineEdit()
        self.direccion_input = QLineEdit()

        form_layout.addRow("Cédula de Identidad:", self.ci_input)
        form_layout.addRow("Nombre y Apellido:", self.nombre_input)
        form_layout.addRow("Email:", self.email_input)
        form_layout.addRow("Teléfono:", self.telefono_input)
        form_layout.addRow("Dirección:", self.direccion_input)

        self.guardar_btn = QPushButton("Guardar Cliente")
        self.guardar_btn.clicked.connect(self.guardar_cliente_handler) # Cambiar el nombre del método para evitar conflicto

        layout.addWidget(QLabel("Registro y edición de clientes. Completa los datos y guarda."))
        layout.addLayout(form_layout)
        layout.addWidget(self.guardar_btn)
        self.setLayout(layout)

    def guardar_cliente_handler(self): # Renombrado el método
        ci = self.ci_input.text().strip()
        nombre = self.nombre_input.text().strip()
        email = self.email_input.text().strip()
        telefono = self.telefono_input.text().strip()
        direccion = self.direccion_input.text().strip()

        # Usar la función de validación del controlador
        es_valido, mensaje = validar_cliente_datos(ci, nombre, email, telefono)
        if not es_valido:
            QMessageBox.warning(self, "Error de Validación", mensaje)
            return

        try:
            with SessionLocal() as session: # Usar SessionLocal para obtener la sesión
                guardar_cliente(ci, nombre, email, telefono, direccion, db_session=session)
            QMessageBox.information(self, "Éxito", "Cliente guardado correctamente.")
            self.ci_input.clear()
            self.nombre_input.clear()
            self.email_input.clear()
            self.telefono_input.clear()
            self.direccion_input.clear()
        except ValueError as e: # Capturar la excepción lanzada por el controlador
            QMessageBox.critical(self, "Error al Guardar", str(e))
        except Exception as e:
            QMessageBox.critical(self, "Error Inesperado", f"Error al guardar: {str(e)}")