# Detector Inteligente de Mensajes Fraudulentos

## Descripción

Este proyecto implementa una API con FastAPI que permite analizar
mensajes y determinar si son fraudulentos (spam, phishing, etc.)
utilizando un modelo de lenguaje ejecutado con LM Studio.

------------------------------------------------------------------------

## Requisitos

-   Python 3.13.2\
-   LM Studio instalado\
-   Modelo descargado en LM Studio (`mistral-7b-instruct-v0.3`)

------------------------------------------------------------------------

## 1. Configuración del archivo pyvenv.cfg

Es posible que debas editar el archivo `pyvenv.cfg` si el proyecto fue
movido de equipo o presenta errores de rutas.

Ubicación:\
`/Scripts/pyvenv.cfg`

Modifica los siguientes parámetros con la ruta de tu instalación de
Python:

``` ini
# INGRESA LA RUTA DE
home = C:\Users\TU_USUARIO\AppData\Local\Programs\Python\Python313
include-system-site-packages = false
version = 3.13.2
executable = C:\Users\TU_USUARIO\AppData\Local\Programs\Python\Python313\python.exe
command = C:\Users\TU_USUARIO\AppData\Local\Programs\Python\Python313\python.exe -m venv C:\RUTA\DEL\PROYECTO
```

> Nota: Si el entorno presenta errores, se recomienda eliminarlo y
> crearlo nuevamente:
>
> ``` bash
> python -m venv venv
> ```

------------------------------------------------------------------------

## 2. Configuración del modelo en detector.py

Verifica que el modelo esté correctamente definido en el archivo
`detector.py`:

``` python
modelo = lms.llm("mistral-7b-instruct-v0.3")
```

### Descargar modelo en LM Studio

1.  Abrir LM Studio\
2.  Ir a la sección **Models**\
3.  Buscar y descargar:

```{=html}
<!-- -->
```
    mistral-7b-instruct-v0.3

4.  Iniciar el servidor local desde LM Studio

Enlace oficial:\
https://lmstudio.ai/

------------------------------------------------------------------------

## 3. Activar el entorno virtual

En la terminal (CMD o PowerShell), ejecutar:

``` bash
.\Scripts\activate
```

Si PowerShell bloquea la ejecución:

``` powershell
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```

------------------------------------------------------------------------

## 4. Ejecutar la API

Ejecutar el siguiente comando:

``` bash
python -m uvicorn detector:app --reload
```

------------------------------------------------------------------------

## Acceso a la API

Una vez iniciado el servidor:

-   API: http://127.0.0.1:8000\
-   Documentación interactiva: http://127.0.0.1:8000/docs

------------------------------------------------------------------------

## Endpoints disponibles

-   `GET /` → Estado de la API\
-   `GET /estadisticas` → Estadísticas de análisis\
-   `GET /informe` → Generación de informe con IA\
-   `POST /analizar` → Análisis de mensajes

------------------------------------------------------------------------

## Ejemplo de uso

Endpoint: `POST /analizar`

``` json
{
  "texto": "Has ganado un premio, haz clic aquí"
}
```

------------------------------------------------------------------------

## Notas importantes

-   LM Studio debe estar en ejecución para que el modelo funcione\
-   No ejecutar el archivo con `python detector.py`\
-   Siempre usar `uvicorn` para iniciar la API

------------------------------------------------------------------------

## Problemas comunes

-   Error de librerías → reinstalar dependencias\
-   Error con uvicorn → usar `python -m uvicorn`\
-   Error de rutas → revisar archivo `pyvenv.cfg`

------------------------------------------------------------------------

## Autor

Proyecto académico enfocado en el análisis inteligente de mensajes
fraudulentos utilizando inteligencia artificial.
