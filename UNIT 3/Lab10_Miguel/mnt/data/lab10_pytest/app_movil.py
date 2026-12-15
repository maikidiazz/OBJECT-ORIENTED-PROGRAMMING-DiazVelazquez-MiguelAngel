"""Logica principal de una aplicacion movil."""


# Excepciones personalizadas
class SuscripcionExpiradaError(Exception):
    """Se intenta usar una funcion Pro con la suscripcion expirada."""
    pass


class PuntosInsuficientesError(Exception):
    """El usuario no tiene gemas suficientes para una transaccion."""
    pass


class PerfilMovil:
    def __init__(self, username, gemas=50, racha_dias=1,
                 notificaciones_activas=True):
        if not isinstance(gemas, int) or isinstance(gemas, bool):
            raise TypeError("Las gemas deben ser un numero entero.")
        if gemas < 0:
            raise ValueError("Las gemas no pueden ser negativas.")

        self.username = username
        self.gemas = gemas
        self.racha_dias = racha_dias
        self.notificaciones_activas = notificaciones_activas

    def ganar_gemas(self, cantidad: int) -> int:
        if not isinstance(cantidad, int) or isinstance(cantidad, bool):
            raise TypeError("La cantidad debe ser un numero entero.")
        if cantidad <= 0:
            raise ValueError("La cantidad de gemas debe ser positiva.")

        self.gemas += cantidad
        return self.gemas

    def gastar_gemas(self, cantidad: int) -> int:
        if not isinstance(cantidad, int) or isinstance(cantidad, bool):
            raise TypeError("La cantidad debe ser un numero entero.")
        if cantidad <= 0:
            raise ValueError("La cantidad de gemas debe ser positiva.")
        if cantidad > self.gemas:
            raise PuntosInsuficientesError("No tienes gemas suficientes.")

        self.gemas -= cantidad
        return self.gemas


class PerfilPro(PerfilMovil):
    def __init__(self, username, meses_suscripcion, gemas=50,
                 racha_dias=1, notificaciones_activas=True):
        super().__init__(username, gemas, racha_dias, notificaciones_activas)

        if not isinstance(meses_suscripcion, int) or isinstance(meses_suscripcion, bool):
            raise TypeError("Los meses de suscripcion deben ser un numero entero.")
        if meses_suscripcion <= 0:
            raise ValueError("La suscripcion inicial debe ser mayor que cero.")

        self.meses_suscripcion = meses_suscripcion
        self.es_pro = True

    def descargar_contenido_offline(self) -> str:
        if self.meses_suscripcion <= 0:
            self.es_pro = False
            raise SuscripcionExpiradaError("Tu suscripcion Pro ha expirado.")

        return "Contenido descargado correctamente."
