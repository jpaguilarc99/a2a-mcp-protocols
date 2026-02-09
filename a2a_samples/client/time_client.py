import requests 
import uuid 

# Server Agent URL
base_url = "http://localhost:5000"

# Get Agent Card
res = requests.get(f"{base_url}/.well-known/agent-card")

if res.status_code != 200:
    raise Exception("Failed to get agent card")

agent_info = res.json()
print(f"Connected to agent: {agent_info['name']} - {agent_info['description']}")

# Prepare Task
task_id = str(uuid.uuid4())
task_payload = {
    "id": task_id,
    "message": {
        "role": "user",
        "parts": [
            {"text": "What time is it right now?"}
        ]
    }
}

# Send Task
response = requests.post(f"{base_url}/tasks/send", json=task_payload)
if response.status_code != 200:
    raise Exception(f"Task failed: {response.text}")

response_data = response.json()

# Display the Agent's Reply
messages = response_data.get("messages", [])
if messages:
    final_reply = messages[-1]["parts"][0]["text"]
    print(f"Agent's reply: {final_reply}")
else:    
    print("No reply from agent")