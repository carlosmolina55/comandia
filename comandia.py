import sys
import os
import argparse
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
TU_API_KEY = os.getenv("GEMINI_API_KEY")

if not TU_API_KEY:
    print("❌ Error: No se encontró la clave API en el archivo .env.")
    sys.exit(1)

genai.configure(api_key=TU_API_KEY)

def main():
    # 1. Configurar el lector de argumentos (flags)
    parser = argparse.ArgumentParser(description="Comandia: Tu asistente IA de terminal.")
    
    # Añadimos los atajos (flags)
    parser.add_argument("-w", "--windows", action="store_true", help="Fuerza comandos para Windows CMD")
    parser.add_argument("-p", "--powershell", action="store_true", help="Fuerza comandos para PowerShell")
    parser.add_argument("-m", "--mac", action="store_true", help="Fuerza comandos para macOS")
    parser.add_argument("-e", "--explicar", action="store_true", help="Pide a la IA que explique el comando")
    
    # La petición principal (nargs="+" junta todas las palabras aunque no uses comillas)
    parser.add_argument("peticion", nargs="+", help="Lo que quieres hacer")
    
    # 2. Leer lo que ha escrito el usuario
    try:
        args = parser.parse_args()
    except SystemExit:
        # argparse muestra la ayuda automáticamente si hay un error
        return

    peticion_texto = " ".join(args.peticion)
    
    # 3. Determinar el entorno según el atajo usado (Linux por defecto)
    entorno = "Linux / Bash"
    if args.windows:
        entorno = "Windows CMD"
    elif args.powershell:
        entorno = "Windows PowerShell"
    elif args.mac:
        entorno = "macOS"

    # 4. Modificar las reglas si el usuario pide una explicación
    if args.explicar:
        reglas = "Devuelve el comando y añade una breve y clara explicación de cómo funciona. Puedes usar Markdown."
    else:
        reglas = "Devuelve ÚNICAMENTE el texto del comando listo para copiar y pegar. NO des explicaciones. NO uses formato Markdown."

    # 5. Construir el prompt para la IA
    prompt_sistema = f"""
    Eres un experto en terminal de comandos.
    El usuario necesita un comando para el siguiente entorno: {entorno}.
    
    REGLAS ESTRICTAS:
    {reglas}
    
    Petición del usuario: {peticion_texto}
    """

    try:
        # Solo imprimimos el mensaje si NO es el entorno por defecto
        if entorno != "Linux / Bash":
            print(f"⏳ Consultando para {entorno}...")
        
        model = genai.GenerativeModel('gemini-3-flash-preview')
        response = model.generate_content(prompt_sistema)
        
        if response.candidates and response.candidates[0].finish_reason.name == 'SAFETY':
            print("⚠️ Google ha bloqueado la respuesta por filtros de seguridad.")
            return

        print(f"\n> {response.text.strip()}\n")
        
    except Exception as e:
        print(f"\n❌ Error de la API: {e}\n")

if __name__ == "__main__":
    main()