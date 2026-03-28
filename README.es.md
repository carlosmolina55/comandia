🌍 *Read this in: [English](README.md)*

# Comandia

**Comandia** es un asistente de Inteligencia Artificial (usando el modelo `gemini-3-flash-preview` de Google) integrado en la terminal. 

El **objetivo PRINCIPAL** de esta herramienta es **EDUCATIVO**: está diseñada para que los desarrolladores y administradores de sistemas aprendan a usar la terminal. Cuando no sabes un comando, le preguntas a Comandia en lenguaje natural. La herramienta te devuelve el comando exacto y permite pedir explicaciones detalladas para fomentar el aprendizaje.

## Características

- **De Lenguaje Natural a Comando:** Describe lo que quieres hacer y Comandia te proporcionará el comando exacto.
- **Explicaciones Educativas:** Usa el flag `-e` para obtener una descomposición detallada de cómo funciona el comando para que el usuario aprenda.
- **Soporte Multiplataforma:** Por defecto, el sistema asume SIEMPRE que estás usando Linux/Bash, pero también soporta Windows CMD, PowerShell y macOS mediante atajos manuales.

## Requisitos Previos

- Python 3.7 o superior
- Una API Key de Google Gemini

## Instalación

Sigue detalladamente estos pasos para instalar y configurar Comandia en tu sistema.

### 1. Clonar el repositorio

```bash
git clone https://github.com/carlosmolina55/comandia.git
cd comandia
```

### 2. Crear un entorno virtual (Opcional pero Recomendado)

```bash
python -m venv venv

# En Windows:
venv\Scripts\activate

# En Linux/macOS:
source venv/bin/activate
```

### 3. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 4. Configuración estricta de la API Key

Crea un archivo `.env` en la raíz del proyecto (si no existe ya) o modifícalo. Debes añadir tu API key de Google Gemini de forma estricta para protegerla:

```env
GEMINI_API_KEY=tu_api_key_aqui
```

### 5. Añadir Comandia al PATH del sistema

Añadir la carpeta al PATH es vital para que puedas ejecutar el comando `comandia` de forma global desde cualquier lugar de tu terminal.

#### Para Linux / Git Bash (macOS)
1. Abre tu archivo de configuración de la shell (ej. `~/.bashrc`, `~/.zshrc` o `~/.bash_profile`):
   ```bash
   nano ~/.bashrc
   ```
2. Añade la siguiente línea al final del archivo (reemplaza `/ruta/a/la/carpeta/comandia` con la ruta absoluta real al directorio del proyecto):
   ```bash
   export PATH="$PATH:/ruta/a/la/carpeta/comandia"
   ```
3. Guarda y recarga la configuración:
   ```bash
   source ~/.bashrc
   ```

#### Para Windows
1. Abre el Menú de Inicio y busca **"Variables de entorno"** (o *Environment Variables*).
2. Haz clic en **"Editar las variables de entorno del sistema"**.
3. En la ventana de Propiedades del sistema, haz clic en el botón **"Variables de entorno..."**.
4. En "Variables de usuario" o "Variables del sistema", busca la variable `Path`, selecciónala y haz clic en **Editar**.
5. Haz clic en **Nuevo** y pega la ruta absoluta a tu carpeta de `comandia` (ej. `C:\Usuarios\TuUsuario\Documentos\comandia`).
6. Haz clic en **Aceptar** en todas las ventanas para guardar los cambios.
7. Reinicia tu terminal (CMD o PowerShell).

## Uso y Ejemplos

Por defecto, el sistema asume SIEMPRE que el usuario está en **Linux/Bash**.

### Uso por Defecto (Linux/Bash)

Simplemente pregunta lo que quieres hacer:

```bash
comandia "encuentra todos los archivos de python en el directorio actual"
```
**Salida:**
```bash
find . -name "*.py"
```

### La Función Estrella: Explicar Comando (`-e` / `--explicar`)

Si quieres entender *qué* hace el comando paso a paso, añade el flag `-e`. ¡Esta es la función educativa principal de Comandia para demostrar cómo la IA explica el comando!

```bash
comandia "encuentra todos los archivos de python en el directorio actual" -e
```
**Salida:**
```
Comando:
find . -name "*.py"

Explicación:
- `find`: El comando utilizado para buscar archivos y directorios.
- `.`: Especifica que la búsqueda debe comenzar en el directorio actual.
- `-name "*.py"`: Le indica a find que busque archivos que coincidan con el patrón "*.py" (cualquier archivo que termine en .py).
```

### Otros Sistemas y Flags

Utiliza los siguientes atajos manuales para cambiar de sistema o pedir información extra:
- `-w` o `--windows`: Pide el comando para Windows CMD.
- `-p` o `--powershell`: Pide el comando para Windows PowerShell.
- `-m` o `--mac`: Pide el comando para macOS.
- `-h` o `--help`: Muestra el menú de ayuda.

```bash
# Ejemplo para Windows CMD:
comandia "listar todos los archivos ocultos" -w
```

## Créditos

Creado por Carlos Molina Martinez. GitHub: [@carlosmolina55](https://github.com/carlosmolina55)
