# ============================================
#     CLASE BASE: Vehiculo
# ============================================

# --------------------------------------------
# 1. ABSTRACCIÓN
# --------------------------------------------
# La clase Vehiculo representa solo lo esencial
# que todos los vehículos comparten:
#   - marca
#   - modelo
#   - año
#   - velocidad
#
# No incluye detalles específicos como número de puertas,
# cilindrada o carga, porque eso pertenece a clases más
# especializadas.
# --------------------------------------------

class Vehiculo:
    def __init__(self, marca, modelo, anio):

        # ============================================
        # 2. ENCAPSULAMIENTO
        # --------------------------------------------
        # Atributos protegidos con "_"
        # Acceso mediante getters y setters
        # para proteger la integridad del dato.
        # ============================================

        self._marca = marca
        self._modelo = modelo
        self._anio = anio
        self._velocidad = 0  # inicia en 0

    # ----------- MÉTODO ABSTRACTO (general) -----------
    def mostrar_info(self):
        return f"{self._marca} {self._modelo} ({self._anio}) - Velocidad: {self._velocidad} km/h"

    # ----------- GETTERS Y SETTERS --------------------
    def get_velocidad(self):
        return self._velocidad

    def set_velocidad(self, nueva_velocidad):
        if nueva_velocidad >= 0:
            self._velocidad = nueva_velocidad

    # ----------- MÉTODOS GENERALES --------------------
    def acelerar(self, cantidad):
        if cantidad > 0:
            self._velocidad += cantidad

    def frenar(self, cantidad):
        if cantidad > 0:
            self._velocidad = max(0, self._velocidad - cantidad)


# ============================================
#     HERENCIA: Auto, Moto, Camion
# ============================================

# --------------------------------------------
# 3. HERENCIA
# --------------------------------------------
# Las clases Auto, Moto y Camion heredan de Vehiculo.
# Reutilizan los atributos y métodos sin repetir código.
# --------------------------------------------

class Auto(Vehiculo):
    def __init__(self, marca, modelo, anio, puertas):
        super().__init__(marca, modelo, anio)
        self.puertas = puertas

    # --------------------------------------------
    # 4. POLIMORFISMO: mostrar_info() redefinido
    # --------------------------------------------
    def mostrar_info(self):
        return (f"Auto: {self._marca} {self._modelo} ({self._anio}) - "
                f"{self.puertas} puertas - Velocidad: {self._velocidad} km/h")


class Moto(Vehiculo):
    def __init__(self, marca, modelo, anio, cilindrada):
        super().__init__(marca, modelo, anio)
        self.cilindrada = cilindrada

    def mostrar_info(self):
        return (f"Moto: {self._marca} {self._modelo} ({self._anio}) - "
                f"{self.cilindrada} cc - Velocidad: {self._velocidad} km/h")


class Camion(Vehiculo):
    def __init__(self, marca, modelo, anio, capacidad_ton):
        super().__init__(marca, modelo, anio)
        self.capacidad_ton = capacidad_ton

    def mostrar_info(self):
        return (f"Camión: {self._marca} {self._modelo} ({self._anio}) - "
                f"Capacidad: {self.capacidad_ton} toneladas - "
                f"Velocidad: {self._velocidad} km/h")


# ============================================
#     PROGRAMA PRINCIPAL
# ============================================

a1 = Auto("Toyota", "Corolla", 2020, 4)
m1 = Moto("Yamaha", "FZ", 2019, 150)
c1 = Camion("Volvo", "FH16", 2018, 25)

# Mostrar información (polimorfismo)
print(a1.mostrar_info())
print(m1.mostrar_info())
print(c1.mostrar_info())

# Acelerando vehículos
a1.acelerar(30)
m1.acelerar(50)
c1.acelerar(20)

print("\n--- Después de acelerar ---")
print(a1.mostrar_info())
print(m1.mostrar_info())
print(c1.mostrar_info())

# Encapsulación: modificar velocidad de forma segura
a1.set_velocidad(80)
print("\nNueva velocidad del auto (usando setter):", a1.get_velocidad(), "km/h")
