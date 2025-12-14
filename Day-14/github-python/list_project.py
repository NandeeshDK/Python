# This code sample uses the 'requests' library:
# http://docs.python-requests.org
import requests
from requests.auth import HTTPBasicAuth
import json
import os

url = "https://nandeeshdk2000.atlassian.net//rest/api/3/project"
api_token=os.getenv("api_token")
auth = HTTPBasicAuth("nandeeshdk2000@gmail.com", api_token)

headers = {
  "Accept": "application/json"
}

response = requests.request(
   "GET",
   url,
   headers=headers,
   auth=auth
)

print(json.dumps(json.loads(response.text), sort_keys=True, indent=4, separators=(",", ": ")))
# for project in output:
#     print(f"Name: {project['name']}, Key: {project['key']}, ID: {project['id']}")
output=json.loads(response.text)

name=output[0]["name"]
print(name)
name=output[1]["name"]
print(name)