
import os
import requests

# Nautobot API configuration
BASE_URL = "http://localhost:8080/api"
TOKEN = os.environ.get("NAUTOBOT_TOKEN")

if not TOKEN:
    raise ValueError("NAUTOBOT_TOKEN is missing")

headers = {
    "Authorization": f"Token {TOKEN}",
    "Content-Type": "application/json",
    "Accept": "application/json"
}


# Get an existing object's ID
def get_object_id(endpoint, params):
    response = requests.get(
        f"{BASE_URL}/{endpoint}/",
        headers=headers,
        params=params
    )

    response.raise_for_status()

    results = response.json()["results"]

    if not results:
        raise ValueError(
            f"No matching record found: {endpoint} {params}"
        )

    return results[0]["id"]


# New device name
device_name = "PUNE-SW-API-01"

# Check whether device already exists
existing = requests.get(
    f"{BASE_URL}/dcim/devices/",
    headers=headers,
    params={"name": device_name}
)

existing.raise_for_status()

if existing.json()["results"]:
    print("Device already exists:", device_name)

else:
    # Find existing related records
    device_type_id = get_object_id(
        "dcim/device-types",
        {"model": "Catalyst 9300"}
    )

    role_id = get_object_id(
        "extras/roles",
        {"name": "Switch"}
    )

    location_id = get_object_id(
        "dcim/locations",
        {"name": "Pune Data Center"}
    )

    status_id = get_object_id(
        "extras/statuses",
        {"name": "Active"}
    )

    # Device JSON data
    device_data = {
        "name": device_name,
        "device_type": device_type_id,
        "role": role_id,
        "location": location_id,
        "status": status_id
    }

    # Create device using POST
    response = requests.post(
        f"{BASE_URL}/dcim/devices/",
        headers=headers,
        json=device_data
    )

    response.raise_for_status()

    print("Device created successfully!")
    print("Device name:", response.json()["name"])
    print("Device ID:", response.json()["id"])
