import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLineEdit, QLabel
)

# --- Clase Empresa ---
class Empresa(QWidget):
    """
    Widget que muestra 'nombre' y 'dirección'.
    Usa atributos privados y propiedades para acceder/cambiar datos.
    """
    def __init__(self, nombre: str, direccion: str, parent=None):
        super().__init__(parent)

        self.__nombre_lbl = QLabel(nombre)
        self.__direccion_lbl = QLabel(direccion)

        layout = QVBoxLayout(self)
        layout.addWidget(self.__nombre_lbl)
        layout.addWidget(self.__direccion_lbl)

    # --- Propiedad 'nombre' ---
    @property
    def nombre(self) -> str:
        return self.__nombre_lbl.text()

    @nombre.setter
    def nombre(self, nuevo: str):
        self.__nombre_lbl.setText(nuevo)

    # --- Propiedad 'direccion' ---
    @property
    def direccion(self) -> str:
        return self.__direccion_lbl.text()

    @direccion.setter
    def direccion(self, nueva: str):
        self.__direccion_lbl.setText(nueva)


# --- Ventana principal con buscador ---
class BuscadorEmpresas(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Mini 3 - Buscador de Empresas")

        layout = QVBoxLayout(self)

        # Campo de búsqueda
        self.buscar = QLineEdit()
        self.buscar.setPlaceholderText("Escribe parte del nombre o dirección...")
        layout.addWidget(self.buscar)

        # Lista de empresas (cada una es un widget Empresa)
        datos = [
            ("BigTechMeta", "C/ Sin rumbo, 22222 Pueblo Fantasma"),
            ("PinApple", "Av. del Fruto, 45 Madrid"),
            ("Xiao-my", "C/ Innovación, 88 Shenzhen"),
            ("Toogle", "Av. Buscador, 101 Silicon Valley"),
            ("Amatron", "C/ Nube, 999 Seattle"),
        ]
        self.empresas = []
        for nombre, dir_ in datos:
            e = Empresa(nombre, dir_)
            layout.addWidget(e)
            self.empresas.append(e)

        # Conectar señal para filtrar
        self.buscar.textChanged.connect(self.filtrar)

    def filtrar(self, texto: str):
        """Muestra/oculta empresas según el texto en nombre o dirección."""
        t = texto.lower()
        for emp in self.empresas:
            if t in emp.nombre.lower() or t in emp.direccion.lower():
                emp.show()
            else:
                emp.hide()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = BuscadorEmpresas()
    w.show()
    app.exec()
