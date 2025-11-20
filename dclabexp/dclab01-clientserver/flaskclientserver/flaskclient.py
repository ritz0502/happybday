import requests
import json  # Needed because `json=` is not fully supported in Python 2's requests
server_ip = "10.10.45.12"  # machine a ip
url = "http://10.10.45.12:5014/message"


while True:
    try:
        message = input("You: ")
    except KeyboardInterrupt:
        print("\nExiting.")
        break
    if message.lower() == "exit":
        break
    try:
        headers = {'Content-Type': 'application/json'}
        payload = {"message": message}
        response = requests.post(url, data=json.dumps(payload), headers=headers)
        print("Server: {}".format(response.text))
    except Exception as e:
        print("Error: {}".format(e))
