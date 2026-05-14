# ejercicio_codificacion.py
import base64
import hashlib
import os

# ---------- Configuración ----------
SAMPLE_TEXT = "Canción №1 — café ☕️"
SAMPLE_BIN = "uanl.png"          # Cambiar si el archivo tiene otro nombre
B64_TEXT_FILE = "sample_b64.txt"
RECONSTRUCTED = "sample_rebuilt.jpg"
CHUNK = 8192
# ------------------------------------

def mostrar_tamanos(text):
    """Muestra longitud en caracteres y en bytes para UTF-8 y UTF-16."""
    print("Texto original:", text)
    print("Número de caracteres:", len(text))
    b_utf8 = text.encode("utf-8")
    b_utf16 = text.encode("utf-16")
    print("Bytes (UTF-8):", len(b_utf8))
    print("Bytes (UTF-16):", len(b_utf16))
    print("UTF-8 (hex, primeros 12):", b_utf8[:12].hex())
    print("UTF-16 (hex, primeros 12):", b_utf16[:12].hex())

def probar_decodificacion_erronea():
    """Muestra manejo de errores al decodificar bytes malformados."""
    mal = b'\xff\xfe\x61\x00'  # ejemplo de bytes que fallan con utf-8
    print("\nIntento de decodificar bytes malformados con UTF-8:")
    try:
        print("Resultado:", mal.decode("utf-8"))
    except UnicodeDecodeError as e:
        print("UnicodeDecodeError:", e)
    print("Con errors='replace':", mal.decode("utf-8", errors="replace"))
    print("Con errors='ignore':", mal.decode("utf-8", errors="ignore"))

def file_sha256(path):
    """Calcula SHA-256 de un archivo leyendo por bloques."""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            data = f.read(CHUNK)
            if not data:
                break
            h.update(data)
    return h.hexdigest()

def encode_file_to_base64(in_path, out_path):
    """
    Lee archivo binario y escribe su Base64 en out_path (texto UTF-8).
    Adecuado para archivos pequeños en prácticas.
    """
    with open(in_path, "rb") as fin:
        data = fin.read()
    b64 = base64.b64encode(data).decode("ascii")
    with open(out_path, "w", encoding="utf-8") as fout:
        fout.write(b64)

def decode_base64_to_file(in_path, out_path):
    """Lee Base64 desde in_path (UTF-8), decodifica y escribe binario en out_path."""
    with open(in_path, "r", encoding="utf-8") as fin:
        b64 = fin.read()
    data = base64.b64decode(b64)
    with open(out_path, "wb") as fout:
        fout.write(data)

def main():
    print("=== E29: Codificación y transporte seguro de datos ===\n")

    # Parte A: tamaños y diferencias entre codificaciones
    mostrar_tamanos(SAMPLE_TEXT)

    # Parte B: manejo de errores de decodificación
    probar_decodificacion_erronea()

    # Parte C: codificar/decodificar archivo con Base64
    if not os.path.exists(SAMPLE_BIN):
        print(f"\nArchivo binario de ejemplo no encontrado: {SAMPLE_BIN}")
        print("Coloca un archivo pequeño con ese nombre en la misma carpeta y vuelve a ejecutar.")
        return

    print("\nCalculando hash SHA-256 del archivo original...")
    original_hash = file_sha256(SAMPLE_BIN)
    print("SHA-256 original:", original_hash)

    print("\nCodificando archivo a Base64 y guardando en", B64_TEXT_FILE)
    encode_file_to_base64(SAMPLE_BIN, B64_TEXT_FILE)
    print("Archivo codificado guardado.")

    print("Decodificando Base64 y reconstruyendo archivo en", RECONSTRUCTED)
    decode_base64_to_file(B64_TEXT_FILE, RECONSTRUCTED)
    print("Reconstrucción completada.")

    rebuilt_hash = file_sha256(RECONSTRUCTED)
    print("SHA-256 reconstruido:", rebuilt_hash)

    if original_hash == rebuilt_hash:
        print("\nÉxito: los hashes coinciden. La reconstrucción fue íntegra.")
    else:
        print("\nError: los hashes NO coinciden. Verifica el proceso.")

if __name__ == "__main__":
    main()
