from figura_geometrica import FiguraGeometrica
from cuadrado import Cuadrado
from rectangulo import Rectangulo
from circunferencia import Circunferencia
import datetime


def sumar_areas(figuras: list) -> float:
    """Suma las áreas de todas las figuras en la lista"""
    total = 0.0
    for figura in figuras:
        total += figura.area()
    return total


def sumar_perimetros(figuras: list) -> float:
    """Suma los perímetros de todas las figuras en la lista"""
    total = 0.0
    for figura in figuras:
        total += figura.perimetro()
    return total


def mostrar_fecha_hora():
    """Muestra la fecha y hora actual del sistema"""
    ahora = datetime.datetime.now()
    fecha_hora = ahora.strftime("%d/%m/%Y %H:%M:%S")
    print(f"📅 Fecha y hora del sistema: {fecha_hora}")
    return fecha_hora


def main():
    # Obtener y mostrar fecha y hora al inicio
    fecha_hora = mostrar_fecha_hora()

    print("=" * 60)
    print("       TALLER DE FIGURAS GEOMÉTRICAS CON POLIMORFISMO")
    print("=" * 60)
    print()

    # Crear figuras
    figuras = []

    # Crear cuadrados
    try:
        cuadrado1 = Cuadrado(5.0)
        figuras.append(cuadrado1)
        print("✅ Cuadrado 1 creado exitosamente (lado = 5.0)")
    except ValueError as e:
        print(f"❌ Error al crear cuadrado 1: {e}")

    try:
        cuadrado2 = Cuadrado(3.5)
        figuras.append(cuadrado2)
        print("✅ Cuadrado 2 creado exitosamente (lado = 3.5)")
    except ValueError as e:
        print(f"❌ Error al crear cuadrado 2: {e}")

    # Crear rectángulos
    try:
        rectangulo1 = Rectangulo(4.0, 6.0)
        figuras.append(rectangulo1)
        print("✅ Rectángulo 1 creado exitosamente (4.0 x 6.0)")
    except ValueError as e:
        print(f"❌ Error al crear rectángulo 1: {e}")

    try:
        rectangulo2 = Rectangulo(2.5, 8.0)
        figuras.append(rectangulo2)
        print("✅ Rectángulo 2 creado exitosamente (2.5 x 8.0)")
    except ValueError as e:
        print(f"❌ Error al crear rectángulo 2: {e}")

    # Crear circunferencias
    try:
        circunferencia1 = Circunferencia(3.0)
        figuras.append(circunferencia1)
        print("✅ Circunferencia 1 creada exitosamente (radio = 3.0)")
    except ValueError as e:
        print(f"❌ Error al crear circunferencia 1: {e}")

    try:
        circunferencia2 = Circunferencia(2.0)
        figuras.append(circunferencia2)
        print("✅ Circunferencia 2 creada exitosamente (radio = 2.0)")
    except ValueError as e:
        print(f"❌ Error al crear circunferencia 2: {e}")

    print("\n" + "=" * 60)

    # Mostrar información de cada figura
    print("\n📐 INFORMACIÓN DETALLADA DE LAS FIGURAS:")
    print("-" * 50)
    for i, figura in enumerate(figuras, 1):
        print(f"\n{i}. {figura}")

    print("\n" + "=" * 60)

    # Demostrar polimorfismo
    print("\n🧮 CÁLCULOS POLIMÓRFICOS:")
    print("-" * 30)
    area_total = sumar_areas(figuras)
    perimetro_total = sumar_perimetros(figuras)

    print(f"📊 Área total de todas las figuras: {area_total:.2f}")
    print(f"📏 Perímetro total de todas las figuras: {perimetro_total:.2f}")

    print("\n" + "=" * 60)

    # Demostrar encapsulamiento y validaciones
    print("\n🛡️ DEMOSTRACIÓN DE ENCAPSULAMIENTO Y VALIDACIONES:")
    print("-" * 50)

    # Intentar crear figura con valores inválidos
    print("\n❌ Intentando crear cuadrado con lado 0:")
    try:
        cuadrado_invalido = Cuadrado(0)
        print("✅ (Esto no debería mostrarse)")
    except ValueError as e:
        print(f"   🔒 Error capturado: {e}")

    # Intentar modificar valor inválido
    print("\n❌ Intentando modificar ancho del rectángulo a -5:")
    try:
        rectangulo1.ancho = -5
        print("✅ (Esto no debería mostrarse)")
    except ValueError as e:
        print(f"   🔒 Error capturado: {e}")

    # Modificación válida
    print("\n✅ Modificando lado del cuadrado 1 a 7.5:")
    try:
        cuadrado1.lado = 7.5
        print(f"   📝 Cuadrado 1 modificado: {cuadrado1}")
    except ValueError as e:
        print(f"   Error: {e}")

    print("\n" + "=" * 60)

    # Mostrar información final
    print("\n📋 INFORMACIÓN FINAL DE LAS FIGURAS:")
    print("-" * 40)
    for i, figura in enumerate(figuras, 1):
        print(f"\n{i}. {figura}")

    print("\n" + "=" * 60)

    # Mostrar fecha y hora al final también
    print(f"\n⏰ Ejecución completada el: {fecha_hora}")
    print("=" * 60)


if __name__ == "__main__":
    main()