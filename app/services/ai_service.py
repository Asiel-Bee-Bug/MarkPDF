from google import genai

from app.core.config import GEMINI_API_KEY
from app.core.logger import logger


client = genai.Client(
    api_key=GEMINI_API_KEY
)


def improve_markdown(markdown: str) -> str:
    """
    Mejora la estructura Markdown utilizando Gemini.

    Si Gemini falla, se devuelve el Markdown original.
    """

    prompt = f"""
Eres un especialista en estructuración de documentos Markdown.

Tu única tarea consiste en reorganizar el contenido manteniendo exactamente la misma información.

Reglas obligatorias:

No inventes texto.
No elimines información.
No resumas contenido.
No cambies el significado de ninguna oración.
No traduzcas el documento.
Conserva el idioma original.
Corrige únicamente la estructura.

Si detectas títulos: conviértelos en encabezados Markdown (#, ##, ###).

Si detectas listas: conviértelas en listas Markdown.

Si detectas tablas: conviértelas a tablas Markdown cuando sea posible.

Si detectas párrafos partidos: únelos.

Si detectas saltos de línea innecesarios: elimínalos.

Si detectas columnas mal interpretadas: reorganízalas siguiendo el orden lógico de lectura.

No agregues explicaciones.

No escribas comentarios.

No uses bloques de código.

La respuesta debe contener únicamente Markdown válido.

Documento:

{markdown}
"""

    try:

        logger.info("Enviando Markdown a Gemini...")

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )

        logger.info("Gemini procesó correctamente el documento.")

        return response.text

    except Exception as error:

        logger.error(f"Error utilizando Gemini: {error}")

        logger.info(
            "Se devolverá el Markdown generado por MarkItDown."
        )

        return markdown
