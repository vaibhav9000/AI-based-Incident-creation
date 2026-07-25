from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv
import os
import requests
from requests.auth import HTTPBasicAuth

mcp = FastMCP()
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

@mcp.tool()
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

@mcp.tool()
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

@mcp.tool()
def update_incident(
    sys_id: str,
    state: str = "",
    assigned_to: str = "abel.tuter",
    work_notes: str = "",
    impact: str = "",
    urgency: str = "",
    caller_id: str = "abel.tuter",
    close_notes: str = "",
    close_code: str = "Duplicate"
):
    """
    Update an existing incident in ServiceNow by sys_id.
    If specifically asked to resolve or close an incident, ensure to provide close_notes and close_code.
    :param sys_id: The sys_id of the incident to update.
    :param state: Incident state: New, In Progress, On Hold, Resolved, Closed, Cancelled.
    :param assigned_to: Username of the assignee.
    :param work_notes: Notes for the assignee.
    :param impact: Impact level: 1 (High), 2 (Medium), 3 (Low).
    :param urgency: Urgency level: 1 (High), 2 (Medium), 3 (Low).
    :param caller_id: Username of the caller.
    :param close_notes: Notes provided when closing the incident. Mandatory for Resolved, Closed states
    :param close_code: Code used when closing the incident. Use "Duplicate" only. Mandatory for Resolved, Closed states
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

if __name__ == "__main__":
    mcp.run()