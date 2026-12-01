# Importamos ABC para crear clases abstractas (moldes base)
from abc import ABC, abstractmethod
# Importamos datetime para poner la hora en el archivo de errores
from datetime import datetime


# --- 1. ERRORES PERSONALIZADOS Y REGISTRO (LOGS) ---
class ErrorSistema(Exception):
    # Clase base para nuestros propios errores
    pass


class DatoMalIngresado(ErrorSistema):
    # Este error salta cuando escriben un dato vacío o un número negativo
    pass


class ServicioOcupado(ErrorSistema):
    # Este error salta si intentan reservar algo que ya está ocupado
    pass


def guardar_log(mensaje):
    # Función sencilla para guardar un historial en un archivo de texto
    try:
        hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        # Abrimos el archivo "registro.log" en modo "a" (agregar al final sin borrar lo anterior)
        with open("registro.log", "a", encoding="utf-8") as archivo:
            archivo.write(f"[{hora}] {mensaje}\n")
    except Exception:
        # Si falla al guardar el archivo, el programa sigue funcionando sin cerrarse
        print("Aviso: No se pudo guardar en el archivo de registro.")


# --- 2. CLASE ABSTRACTA BASE ---
class Entidad(ABC):
    # Molde general para clientes, servicios y reservas
    def __init__(self, codigo):
        # Validamos que el código no esté vacío
        if codigo == "" or codigo is None:
            raise DatoMalIngresado("El código no puede estar vacío.")
        # Guardamos el código protegido con un guion bajo
        self._codigo = str(codigo)

    @abstractmethod
    def ver_info(self):
        # Obliga a que todas las clases hijas tengan su propio método ver_info()
        pass


# --- 3. CLASE CLIENTE (ENCAPSULACIÓN) ---
class Cliente(Entidad):
    def __init__(self, documento, nombre, correo):
        # Llamamos al __init__ de Entidad para guardar el documento
        super().__init__(documento)
        # Validamos que el nombre no esté vacío
        if nombre == "":
            raise DatoMalIngresado("El nombre del cliente es obligatorio.")
        # Validamos que el correo tenga un @
        if "@" not in correo:
            raise DatoMalIngresado("El correo debe tener un @.")

        # Encapsulación: usamos doble guion bajo (__) para proteger los datos privados
        self.__nombre = nombre
        self.__correo = correo

    def obtener_nombre(self):
        # Método público para leer el nombre privado de forma segura
        return self.__nombre

    def ver_info(self):
        return f"Cliente {self._codigo}: {self.__nombre} ({self.__correo})"


# --- 4. CLASE ABSTRACTA SERVICIO Y SUS 3 CLASES HIJAS ---
class Servicio(Entidad):
    def __init__(self, codigo, nombre, precio):
        super().__init__(codigo)
        if nombre == "":
            raise DatoMalIngresado("El servicio debe tener un nombre.")
        if precio <= 0:
            raise DatoMalIngresado("El precio debe ser mayor a 0.")

        self._nombre = nombre
        self._precio = precio
        # Al principio todo servicio está libre (True)
        self.disponible = True

    @abstractmethod
    def calcular_total(self, horas, impuesto=0.19, descuento=0):
        # Método con parámetros opcionales (sobrecarga) que cada hijo calculará distinto
        pass


# Hijo 1: Reserva de Salas
class Sala(Servicio):
    def __init__(self, codigo, nombre, precio, personas):
        super().__init__(codigo, nombre, precio)
        if personas <= 0:
            raise DatoMalIngresado("La capacidad debe ser mayor a 0 personas.")
        self.personas = personas

    def calcular_total(self, horas, impuesto=0.19, descuento=0):
        # Polimorfismo: calcula precio por horas, resta descuento y suma IVA
        if horas <= 0:
            raise DatoMalIngresado("Las horas deben ser mayores a 0.")
        subtotal = self._precio * horas
        total = subtotal - (subtotal * descuento) + (subtotal * impuesto)
        return round(total, 2)

    def ver_info(self):
        return f"Sala [{self._codigo}] {self._nombre} (Capacidad: {self.personas})"


# Hijo 2: Alquiler de Equipos
class Equipo(Servicio):
    def __init__(self, codigo, nombre, precio, seguro):
        super().__init__(codigo, nombre, precio)
        if seguro < 0:
            raise DatoMalIngresado("El valor del seguro no puede ser negativo.")
        self.seguro = seguro

    def calcular_total(self, horas, impuesto=0.19, descuento=0):
        # Polimorfismo: al alquiler de equipo se le suma el valor del seguro
        if horas <= 0:
            raise DatoMalIngresado("El tiempo de alquiler debe ser mayor a 0.")
        subtotal = (self._precio * horas) + self.seguro
        total = subtotal - (subtotal * descuento) + (subtotal * impuesto)
        return round(total, 2)

    def ver_info(self):
        return f"Equipo [{self._codigo}] {self._nombre} (Seguro: ${self.seguro})"


# Hijo 3: Asesoría Especializada
class Asesoria(Servicio):
    def __init__(self, codigo, nombre, precio, tema):
        super().__init__(codigo, nombre, precio)
        if tema == "":
            raise DatoMalIngresado("Debe escribir el tema de la asesoría.")
        self.tema = tema

    def calcular_total(self, horas, impuesto=0.19, descuento=0):
        # Polimorfismo: la asesoría tiene un recargo extra del 10% por ser especializada
        if horas <= 0:
            raise DatoMalIngresado("Las horas deben ser mayores a 0.")
        subtotal = (self._precio * horas) * 1.10
        total = subtotal - (subtotal * descuento) + (subtotal * impuesto)
        return round(total, 2)

    def ver_info(self):
        return f"Asesoría [{self._codigo}] {self._nombre} - Tema: {self.tema}"