import uuid

sessions = {}

def create_session():
    session_id = str(uuid.uuid4())[:8]
    sessions[session_id] = {"url": "", "status": "active"}
    return session_id

def get_session(session_id):
    return sessions.get(session_id)

def update_url(session_id, url):
    sessions[session_id]["url"] = url


id1 = create_session()
print("Created:", id1)
print("Get it:", get_session(id1))

update_url(id1, "https://google.com")
print("After update:", get_session(id1))

print("Fake session:", get_session("fake123"))