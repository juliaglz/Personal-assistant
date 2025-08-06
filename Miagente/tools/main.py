from mcp.server.fastmcp import FastMCP
from weather.openweather import get_weather_data

from gmail.gmailapi import get_last_emails, send_email, get_emails_by_date
from gmail.calendarapi import get_upcoming_events, create_event


mcp = FastMCP("Agente Personal")

@mcp.tool()
def leer_correos(n: int = 5) -> list:
    """
    Devuelve los últimos n correos (de 5 por defecto).
    """
    return get_last_emails(n)

@mcp.tool()
def enviar_correo(to: str, subject: str, body: str) -> dict:
    """
    Envía un correo a la dirección especificada.
    """
    return send_email(to, subject, body)

@mcp.tool()
def load_weather_data(latitude: str = "40.477623", longitud: str = "-3.6373624") -> dict:
    """
    Carga los datos del clima desde open Weather API, la longitud y latitud especificadas.
    """
    return get_weather_data(latitude, longitud)

@mcp.tool()
def leer_eventos(n: int = 5) -> list:
    """
    Devuelve los próximos n eventos del calendario (por defecto 5).
    """
    return get_upcoming_events(n)

@mcp.tool()
def crear_evento(summary: str, start_time: str, end_time: str) -> dict:
    """
    Crea un evento en el calendario.
    Tiempos deben ir en formato ISO 8601: '2025-06-23T17:00:00'
    """
    return create_event(summary, start_time, end_time)

@mcp.tool()
def buscar_correos_por_fecha(fecha: str, unread: bool = True, n: int = 10) -> list:
    """
    Devuelve correos de una fecha específica (UTC), opcionalmente solo no leídos.
    :param fecha: Fecha en formato "YYYY-MM-DD"
    :param unread: True para buscar solo no leídos
    :param n: Número máximo de resultados
    :return: Lista de diccionarios con from, subject, snippet
    """
    return get_emails_by_date(date_str=fecha, unread=unread, max_results=n)

if __name__ == "__main__":
    mcp.run()

"""
print(leer_correos())
"""
