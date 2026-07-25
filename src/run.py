from dotenv import load_dotenv
import os
from agents import Agent, Runner, trace, function_tool
import requests
from requests.auth import HTTPBasicAuth
import asyncio

load_dotenv(override=True)

def _get_auth():
    username = os.getenv("SERVICE_NOW_USERNAME")
    password = os.getenv("SERVICE_NOW_PASSWORD")
    return HTTPBasicAuth(username, password)


def request_helper(method, url, params=None, json_data=None, timeout=10):
    """
    Common helper for GET, POST, PATCH requests with auth, timeout, and error handling.
    Returns the parsed JSON response data or None on failure.
    """
    try:
        response = requests.request(
            method,
            url,
            auth=_get_auth(),
            params=params,
            json=json_data,
            timeout=timeout
        )
        response.raise_for_status()
        print(f"Status Code: {response.status_code}")
        return response.json()
    except requests.exceptions.Timeout:
        print("Error: Request timed out. The server took too long to respond.")
    except requests.exceptions.ConnectionError:
        print("Error: Connection failed. Check your internet connection or the URL.")
    except requests.exceptions.HTTPError as e:
        print(f"HTTP Error: {e.response.status_code} - {e.response.reason}")
        print(f"Error details: {e.response.text}")
    except requests.exceptions.RequestException as e:
        print(f"Request Error: {str(e)}")
    except ValueError as e:
        print(f"Error parsing JSON response: {str(e)}")
    except Exception as e:
        print(f"Unexpected error: {str(e)}")
    return None

@function_tool
def fetch_incidents(sys_id: str = None):
    """
    Fetch incidents from ServiceNow API.
    :param sys_id: Optional sys_id of the incident to fetch.
    """
    url = os.getenv("SERVICE_NOW_URL")
    params = {}
    if sys_id:
        params["sys_id"] = sys_id
    return request_helper("GET", url, params=params)

@function_tool
def create_incident(
    description: str = "",
    short_description: str = "",
    caller_id: str = "abel.tuter",
    assigned_to: str = "abel.tuter",
    impact: str = "",
    urgency: str = "",
    work_notes: str = ""
):
    """
    Create a new incident in ServiceNow.
    :param description: Detailed description of the incident.
    :param short_description: Brief summary of the incident.
    :param caller_id: Username of the caller. Use "abel.tuter".
    :param assigned_to: Username of the assignee. Use "abel.tuter".
    :param impact: Impact level: 1 (High), 2 (Medium), 3 (Low).
    :param urgency: Urgency level: 1 (High), 2 (Medium), 3 (Low).
    :param work_notes: Notes for the assignee.
    """
    data = {
        "description": description,
        "short_description": short_description,
        "caller_id": caller_id,
        "assigned_to": assigned_to,
        "impact": impact,
        "urgency": urgency,
        "work_notes": work_notes,
    }
    data = {k: v for k, v in data.items() if v != ""}
    url = os.getenv("SERVICE_NOW_URL")
    return request_helper("POST", url, json_data=data)

@function_tool
def update_incident(
    sys_id: str,
    state: str = "",
    assigned_to: str = "",
    work_notes: str = "",
    impact: str = "",
    urgency: str = "",
    caller_id: str = "",
    close_notes: str = "",
    close_code: str = ""
):
    """
    Update an existing incident in ServiceNow by sys_id.
    :param sys_id: The sys_id of the incident to update.
    :param state: Incident state: New, In Progress, On Hold, Resolved, Closed, Cancelled.
    :param assigned_to: Username of the assignee.
    :param work_notes: Notes for the assignee.
    :param impact: Impact level: 1 (High), 2 (Medium), 3 (Low).
    :param urgency: Urgency level: 1 (High), 2 (Medium), 3 (Low).
    :param caller_id: Username of the caller.
    :param close_notes: Notes provided when closing the incident.
    :param close_code: Code used when closing the incident.
    """
    data = {
        "state": state,
        "assigned_to": assigned_to,
        "work_notes": work_notes,
        "impact": impact,
        "urgency": urgency,
        "caller_id": caller_id,
        "close_notes": close_notes,
        "close_code": close_code,
    }
    data = {k: v for k, v in data.items() if v != ""}
    base_url = os.getenv("SERVICE_NOW_URL")
    url = f"{base_url}/{sys_id}"
    return request_helper("PATCH", url, json_data=data)


servicenow_fetch_agent = Agent(
    name="ServiceNow Fetch Agent",
    instructions="You are a helpful assistant for managing ServiceNow incidents. Use the provided tools to fetch incidents and display meaningful information to the user.",
    model="gpt-4o-mini",
    tools=[fetch_incidents])

servicenow_create_agent = Agent(
    name="ServiceNow Create Agent",
    instructions="You are a helpful assistant for managing ServiceNow incidents. Use the provided tools to create new incidents based on user input.",
    model="gpt-4o-mini",
    tools=[create_incident])

async def main():
    # with trace('Fetch Incident with ServiceNow Fetch Agent'):
    #     response = await Runner.run(servicenow_fetch_agent, "Fetch the incident with sys_id d87adeaa83e40f103553c7b6feaad3c1 and show presentable information.")
    #     print(response.final_output)

    with trace('Create Incident with ServiceNow Create Agent'):
      response = await Runner.run(servicenow_create_agent, "Hey, I request you to please create an incident for the issue: My computer is not turning on and needs urgent attention as I have to complete an important task with a tight deadline. Please fill the required details and create the incident.")
      print(response.final_output)

if __name__ == "__main__":
    asyncio.run(main())

# (ai-based-incident-creation) C:\Users\VAISHA\Workspace\My-Scripts\AI-based-Incident-creation\src>uv run run.py
# Status Code: 201
# The incident has been successfully created. Here are the details:

# - **Incident Number:** INC0010006
# - **Short Description:** Computer not turning on
# - **Description:** User's computer is not turning on. This issue requires urgent attention as the user has an important task with a tight deadline.
# - **Caller ID:** abel.tuter
# - **Assigned To:** abel.tuter
# - **Impact Level:** High (1)
# - **Urgency Level:** High (1)
# - **Priority:** 1 (High)
# - **Opened At:** 2026-05-02 16:05:12
# - **Current State:** In Progress

# If you need any further assistance or updates, feel free to ask!