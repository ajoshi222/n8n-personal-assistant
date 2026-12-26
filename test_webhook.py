# import requests

# user_message = "can you tell me universe 2-3 lines"
# request_message = {"message": user_message}
# url = "https://anku222.app.n8n.cloud/webhook-test/5968acb8-2e79-4e57-a039-1f3506f785d7"

# response = requests.post(url, json=request_message)
# print("Status:", response.status_code)
# print("Raw:", response.text)

# try:
#     data = response.json()
#     if isinstance(data, list) and data and "output" in data[0]:
#         print(data[0]["output"])
#     elif isinstance(data, dict):
#         print(data.get("output", data))
# except ValueError:
#     pass

import requests


user_message = "Can you tell me about black holes in 3-4 lines"

request_message = {"message": user_message}

url = "https://anku222.app.n8n.cloud/webhook-test/5968acb8-2e79-4e57-a039-1f3506f785d7"

response = requests.post(url, json=request_message)

print(response.status_code)

print(response.json()[0]["output"]) 