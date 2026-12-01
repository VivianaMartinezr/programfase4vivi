# Importamos nuestras clases desde los otros dos archivos
from modelos import Cliente, Sala, Equipo, Asesoria, ErrorSistema, guardar_log
from reservas import Reserva, SistemaFJ


def iniciar_programa():
    print("=== BIENVENIDO A SOFTWARE FJ ===\n")
    sistema = SistemaFJ()

    # PASO 1: Creamos un cliente y los 3 tipos de servicios
    try:
        cliente1 = Cliente("1098123456", "Viviana Martinez", "viviana@correo.com")
        sistema.registrar_cliente(cliente1)

        sala1 = Sala("S01", "Sala Principal", 50000, 10)
        equipo1 = Equipo("E01", "Computador Portátil", 30000, 10000)
        asesoria1 = Asesoria("A01", "Soporte Redes", 80000, "Seguridad")

        sistema.registrar_servicio(sala1)
        sistema.registrar_servicio(equipo1)
        sistema.registrar_servicio(asesoria1)
        print("1. Cliente y servicios creados con éxito.\n")
    except ErrorSistema as e:
        print(f"Error al crear datos: {e}")

    # PASO 2: Probamos que el programa NO se caiga si metemos datos malos
    print("--- Probando control de errores ---")
    try:
        cliente_malo = Cliente("", "Juan", "correo_sin_arroba")
    except ErrorSistema as e:
        guardar_log(f"Error controlado correctamente: {e}")
        print(f"2. El sistema atrapó un dato malo sin cerrarse: {e}\n")

    # PASO 3: Creamos y confirmamos reservas (usando polimorfismo y sobrecarga)
    print("--- Confirmando reservas ---")
    try:
        # Reserva normal (usa el 19% de IVA por defecto y 0% descuento)
        reserva1 = Reserva("R01", cliente1, sala1, 2)
        reserva1.confirmar()
        sistema.guardar_reserva(reserva1)

        # Reserva con descuento opcional del 10% (0.10)
        reserva2 = Reserva("R02", cliente1, equipo1, 3)
        reserva2.confirmar(impuesto=0.19, descuento=0.10)
        sistema.guardar_reserva(reserva2)
        print("3. Reservas confirmadas correctamente.\n")
    except ErrorSistema as e:
        print(f"Error en reserva: {e}")

    # PASO 4: Intentamos reservar la misma sala ocupada para probar el bloqueo
    print("--- Probando bloqueo de servicio ocupado ---")
    try:
        reserva_repetida = Reserva("R03", cliente1, sala1, 1)
        reserva_repetida.confirmar()
    except ErrorSistema as e:
        print(f"4. Bloqueo exitoso: {e}\n")

    # PASO 5: Cancelamos una reserva y mostramos el resumen final
    print("--- Cancelando reserva R01 y mostrando resumen ---")
    reserva1.cancelar()

    for r in sistema.lista_reservas:
        print(r.ver_info())

    print("\n=== PROGRAMA TERMINADO SIN ERRORES (Revisa el archivo registro.log) ===")


# Ejecuta el programa principal
if __name__ == "__main__":
    iniciar_programa()