from supabase import create_client, Client

#1. Credenciales de conexión (Sustituir con las de tu proyecto)
URL = "https://iwlobbhpntzsrifvgqws.supabase.co"
KEY = "sb_publishable_bEfY90miApB2tQB59Ou5sQ_u4LC7r0w"

supabase: Client = create_client (URL, KEY)

print("--- SISTEMA DE REGISTRO DE USUARIOS ---")
correo = input("Ingresa tu correo electronico: ")
contrasena = input("Crea una contraseña (minimo 6 caracteres): ")

#2. Registro y envio automatico de verificación
try:
    respuesta= supabase.auth.sing_up({
    "email": correo,
    "password": contrasena
    })
    print("\n¡Registro exitoso!")
    print("Se ha enviado un correo de verificación a:", correo)
    print("Revisa tu bandeja de entrada o carpeta de spam.")
except Exception as error:
    print("\nOcurrió un error al registrar:", error)
