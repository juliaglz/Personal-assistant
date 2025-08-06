import os.path
from datetime import datetime, timedelta
from googleapiclient.discovery import build
from gmail.auth.googleauth import get_credentials

def get_service():
    creds = get_credentials()
    return build("calendar", "v3", credentials=creds)

def get_upcoming_events(max_results=5):
    service = get_service()
    now = datetime.utcnow().isoformat() + "Z"
    events_result = service.events().list(
        calendarId="primary", timeMin=now,
        maxResults=max_results, singleEvents=True,
        orderBy="startTime").execute()
    events = events_result.get("items", [])
    result = []
    for event in events:
        start = event["start"].get("dateTime", event["start"].get("date"))
        result.append({
            "summary": event.get("summary", "Sin título"),
            "start": start
        })
    return result

def create_event(summary: str, start_time: str, end_time: str) -> dict:
    service = get_service()
    event = {
        "summary": summary,
        "start": {"dateTime": start_time, "timeZone": "Europe/Madrid"},
        "end": {"dateTime": end_time, "timeZone": "Europe/Madrid"},
    }
    created_event = service.events().insert(calendarId="primary", body=event).execute()
    return {"status": "created", "id": created_event["id"], "summary": summary}
