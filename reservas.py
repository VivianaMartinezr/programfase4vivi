# Traemos las clases que creamos en el archivo modelos.py
from modelos import (
    Entidad,
    Cliente,
    Servicio,
    DatoMalIngresado,
    ServicioOcupado,
    guardar_log
)


class Reserva(Entidad):
    def __init__(self, codigo, cliente, servicio, horas):
        super().__init__(codigo)
        # Verificamos que el cliente y el servicio sean válidos
        if not isinstance(cliente, Cliente):
            raise DatoMalIngresado("Debe asignar un cliente válido.")
        if not isinstance(servicio, Servicio):
            raise DatoMalIngresado("Debe asignar un servicio válido.")
        if horas <= 0:
            raise DatoMalIngresado("Las horas de reserva deben ser mayores a 0.")

        self.cliente = cliente
        self.servicio = servicio
        self.horas = horas
        self.estado = "PENDIENTE"
        self.total_pagar = 0

    def confirmar(self, impuesto=0.19, descuento=0):
        # Uso completo de try / except / else / finally pedido en la guía
        try:
            if self.estado == "CONFIRMADA":
                raise DatoMalIngresado("Esta reserva ya estaba confirmada.")
            if not self.servicio.disponible:
                raise ServicioOcupado(f"El servicio {self.servicio._nombre} ya está ocupado.")

            # Calculamos el costo y marcamos el servicio como ocupado
            self.total_pagar = self.servicio.calcular_total(self.horas, impuesto, descuento)
            self.servicio.disponible = False
            self.estado = "CONFIRMADA"

        except (DatoMalIngresado, ServicioOcupado) as error:
            # Si hay error, lo guardamos en registro.log y avisamos
            guardar_log(f"ERROR en reserva {self._codigo}: {error}")
            raise

        else:
            # Si todo salió bien, guardamos el éxito en el log
            guardar_log(f"ÉXITO: Reserva {self._codigo} confirmada por ${self.total_pagar}")

        finally:
            # Este bloque siempre se ejecuta al terminar el proceso
            print(f"Proceso de reserva {self._codigo} verificado.")

    def cancelar(self):
        # Cancela la reserva y vuelve a dejar libre el servicio
        if self.estado == "CANCELADA":
            raise DatoMalIngresado("La reserva ya estaba cancelada.")
        self.estado = "CANCELADA"
        self.servicio.disponible = True
        guardar_log(f"CANCELADA: Reserva {self._codigo} liberó el servicio.")

    def ver_info(self):
        return (
            f"Reserva [{self._codigo}] | Estado: {self.estado} | "
            f"Cliente: {self.cliente.obtener_nombre()} | "
            f"Servicio: {self.servicio.ver_info()} | Total: ${self.total_pagar}"
        )


class SistemaFJ:
    # Clase que guarda toda la información en listas en memoria (sin base de datos)
    def __init__(self):
        self.lista_clientes = []
        self.lista_servicios = []
        self.lista_reservas = []

    def registrar_cliente(self, cliente):
        self.lista_clientes.append(cliente)
        guardar_log(f"Nuevo cliente agregado: {cliente.obtener_nombre()}")

    def registrar_servicio(self, servicio):
        self.lista_servicios.append(servicio)
        guardar_log(f"Nuevo servicio agregado: {servicio._nombre}")

    def guardar_reserva(self, reserva):
        self.lista_reservas.append(reserva)