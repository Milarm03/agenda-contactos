# agenda-contactos

Agenda de contactos por consola. Añadir, buscar, listar y borrar, con los datos guardados en un archivo JSON.

Solo librería estándar de Python.

```
------------------------------
  AGENDA
------------------------------
  1. Ver todos
  2. Añadir
  3. Buscar
  4. Borrar
  0. Salir

> 1

2 contactos:

1. Ana Torres
      654 32 19 87
      ana@correo.es

2. Luis Gómez
      612345678
```

> Un ejercicio para practicar manejo de archivos y validación de datos. Acabo de abrir GitHub y estoy subiendo lo que tenía en local.

## Uso

```bash
python3 agenda.py
```

Crea `contactos.json` en la misma carpeta la primera vez que guardas a alguien.

## Detalles que resuelve

**Validación de teléfonos.** Antes de comprobar el formato, limpia lo que la gente escribe de verdad:

```python
limpio = re.sub(r"[\s\-()]", "", tel)
return re.fullmatch(r"\+?\d{9,15}", limpio) is not None
```

Así `654 32 19 87`, `654-321-987` y `+34654321987` valen todos. Entre 9 y 15 dígitos porque ese es el rango del estándar internacional E.164.

**Archivo corrupto.** Si el JSON se estropea, la agenda avisa y arranca vacía en lugar de reventar:

```python
except (json.JSONDecodeError, IOError):
    print("Aviso: el archivo de contactos no se pudo leer.")
    return []
```

**Tildes.** `json.dump` por defecto escribe `Gu00f3mez` en el archivo. Con `ensure_ascii=False` guarda `Gómez` y el archivo se puede abrir y leer a mano.

**Búsqueda ambigua.** Si buscas "Ana" para borrar y hay tres, te las lista numeradas y eliges. No borra la primera que encuentra.

## Por qué JSON y no SQLite

Para una agenda personal, JSON basta: se lee con un editor de texto, no necesita esquema y el archivo se puede copiar a otro sitio sin más.

El límite: se carga entero en memoria y se reescribe completo en cada guardado. Con cien contactos es instantáneo. Con cien mil habría que pasar a una base de datos.

## Estructura del archivo

```json
[
  {
    "nombre": "Ana Torres",
    "telefono": "654 32 19 87",
    "email": "ana@correo.es"
  }
]
```

## Pendiente

- [ ] Editar un contacto existente
- [ ] Exportar a CSV
- [ ] Tests
- [ ] Grupos o etiquetas

---

Milagrosa Rivero · [github.com/Milarm03](https://github.com/Milarm03)
