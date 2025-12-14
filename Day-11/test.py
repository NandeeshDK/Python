import requests

response=requests.get("https://api.github.com/repos/kubernetes/kubernetes/pulls")

complete_response=response.json()
print(response.status_code)
print(len(complete_response))
dict={}
for i in  range(len(complete_response)):
    user=complete_response[i]["user"]["login"]
    if user in dict: 
        current=dict[user]+1
        dict.update({user:current})
    else:
         dict.update({user:1})
print(dict)