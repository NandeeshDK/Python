# This code sample uses the 'requests' library:
# http://docs.python-requests.org
import requests
from requests.auth import HTTPBasicAuth
import json
import os
# url = "https://nandeeshdk2000.atlassian.net//rest/api/3/project"
url = "https://nandeeshdk2000.atlassian.net/rest/api/3/issue"
api_token=os.getenv("api_token")
auth = HTTPBasicAuth("nandeeshdk2000@gmail.com", api_token)

headers = {
  "Accept": "application/json",
  "Content-Type": "application/json"
}

payload = json.dumps( {
  "fields": {
 
    "description": {
      "content": [
        {
          "content": [
            {
              "text": "My first jira ticket.",
              "type": "text"
            }
          ],
          "type": "paragraph"
        }
      ],
      "type": "doc",
      "version": 1
    },
   
 
    "issuetype": {
      "id": "10008"
    },
    "project": {
      "id": "10001"
    },
    "summary": "my first jira ticket sum",
  },
  "update": {}
} )

response = requests.request(
   "POST",
   url,
   data=payload,
   headers=headers,
   auth=auth
)

print(json.dumps(json.loads(response.text), sort_keys=True, indent=4, separators=(",", ": ")))