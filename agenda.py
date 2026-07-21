import json
import os
import re

ARCHIVO = "contactos.json"


def cargar():
    if not os.path.exists(ARCHIVO):
        return []

    try:
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        # si el archivo esta corrupto mejor empezar de cero
        # que reventar al arrancar
        print("Aviso: el archivo de contactos no se pudo leer.")
        return []


def guardar(contactos):
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        # ensure_ascii=False para que las tildes se vean bien
        json.dump(contactos, f, indent=2, ensure_ascii=False)


def telefono_valido(tel):
    # quitamos espacios, guiones y parentesis antes de comprobar
    limpio = re.sub(r"[\s\-()]", "", tel)
    return re.fullmatch(r"\+?\d{9,15}", limpio) is not None


def email_valido(email):
    if not email:
        return True  # el email es opcional
    return re.fullmatch(r"[^@\s]+@[^@\s]+\.[a-zA-Z]{2,}", email) is not None


def buscar(contactos, texto):
    texto = texto.lower()
    return [
        c for c in contactos
        if texto in c["nombre"].lower()
        or texto in c["telefono"]
        or texto in c.get("email", "").lower()
    ]


def mostrar_uno(c, numero=None):
    prefijo = f"{numero}. " if numero else "   "
    print(f"{prefijo}{c['nombre']}")
    print(f"      {c['telefono']}")
    if c.get("email"):
        print(f"      {c['email']}")


def listar(contactos):
    if not contactos:
        print("\nLa agenda está vacía.")
        return

    palabra = "contacto" if len(contactos) == 1 else "contactos"
    print(f"\n{len(contactos)} {palabra}:\n")

    for i, c in enumerate(sorted(contactos, key=lambda x: x["nombre"].lower()), 1):
        mostrar_uno(c, i)
        print()


def anadir(contactos):
    print()
    nombre = input("Nombre: ").strip()
    if not nombre:
        print("El nombre no puede estar vacío.")
        return

    if any(c["nombre"].lower() == nombre.lower() for c in contactos):
        print("Ya tienes un contacto con ese nombre.")
        return

    telefono = input("Teléfono: ").strip()
    if not telefono_valido(telefono):
        print("Ese teléfono no parece válido.")
        return

    email = input("Email (opcional): ").strip()
    if not email_valido(email):
        print("Ese email no parece válido.")
        return

    contactos.append({
        "nombre": nombre,
        "telefono": telefono,
        "email": email,
    })
    guardar(contactos)
    print(f"\n{nombre} guardado.")


def borrar(contactos):
    texto = input("\n¿A quién borro? ").strip()
    if not texto:
        return

    encontrados = buscar(contactos, texto)

    if not encontrados:
        print("No encuentro a nadie con ese nombre.")
        return

    if len(encontrados) > 1:
        print(f"\nHay {len(encontrados)} coincidencias:\n")
        for i, c in enumerate(encontrados, 1):
            mostrar_uno(c, i)
        print()
        try:
            elegido = int(input("¿Cuál? (0 para cancelar) "))
        except ValueError:
            return
        if elegido < 1 or elegido > len(encontrados):
            return
        contacto = encontrados[elegido - 1]
    else:
        contacto = encontrados[0]

    confirmar = input(f"\n¿Seguro que borro a {contacto['nombre']}? (s/n) ")
    if confirmar.lower() == "s":
        contactos.remove(contacto)
        guardar(contactos)
        print("Borrado.")


def buscar_menu(contactos):
    texto = input("\nBuscar: ").strip()
    if not texto:
        return

    encontrados = buscar(contactos, texto)

    if not encontrados:
        print("Nada.")
        return

    print()
    for c in encontrados:
        mostrar_uno(c)
        print()


def main():
    contactos = cargar()

    opciones = {
        "1": ("Ver todos", listar),
        "2": ("Añadir", anadir),
        "3": ("Buscar", buscar_menu),
        "4": ("Borrar", borrar),
    }

    while True:
        print("\n" + "-" * 30)
        print("  AGENDA")
        print("-" * 30)
        for tecla, (texto, _) in opciones.items():
            print(f"  {tecla}. {texto}")
        print("  0. Salir")

        opcion = input("\n> ").strip()

        if opcion == "0":
            break

        if opcion in opciones:
            opciones[opcion][1](contactos)
        else:
            print("Esa opción no existe.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n")
