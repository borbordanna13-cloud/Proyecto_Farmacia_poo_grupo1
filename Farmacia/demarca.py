# Proyecto Final POO - Paralelo Vespertino (GIG-S-VE-3-5) - Grupo 1: Farmacia
# Integrantes:
# Borbor Villao Danna Mallerly
#Villon Arteaga Genesis Dayana
from medicamento import Medicamento


class DeMarca(Medicamento):
    """Medicamento de marca: recargo por marca, sin receta, hasta 5 unidades por venta."""

    LIMITE_UNIDADES = 5

    def __init__(self, nombre, laboratorio, precio_base, stock,
                 marca, recargo_marca=0.25):
        super().__init__(nombre, laboratorio, precio_base, stock)
        self.__marca = None
        self.__recargo_marca = None
        self.marca = marca
        self.recargo_marca = recargo_marca

    @property
    def marca(self):
        return self.__marca

    @marca.setter
    def marca(self, valor):
        if not valor or not str(valor).strip():
            raise ValueError("La marca no puede estar vacía.")
        self.__marca = str(valor).strip()

    @property
    def recargo_marca(self):
        return self.__recargo_marca

    @recargo_marca.setter
    def recargo_marca(self, valor):
        if valor < 0:
            raise ValueError("El recargo no puede ser negativo.")
        self.__recargo_marca = valor

    # ---------- Overrides ----------
    def calcular_precio_final(self):
        return self.precio_base * (1 + self.recargo_marca)

    def validar_venta(self, cantidad, receta=False, cedula_paciente=None):
        valido, mensaje = super().validar_venta(cantidad, receta, cedula_paciente)
        if not valido:
            return valido, mensaje
        if cantidad > self.LIMITE_UNIDADES:
            return False, f"Un medicamento de marca permite máximo {self.LIMITE_UNIDADES} unidades por venta."
        return True, "Venta de medicamento de marca válida (no requiere receta)."

    def descripcion(self):
        return (f"[DE MARCA] {super().descripcion()} | "
                f"Marca: {self.marca} | "
                f"Recargo: {self.recargo_marca * 100:.0f}%")
