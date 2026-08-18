# now we have to create vector embading of a text


import requests 

api_endpoint=""
payload=""
headers=""
res=requests.post(api_endpoint,json=payload,headers=headers)
act_res=res.json()

print(act_res)









