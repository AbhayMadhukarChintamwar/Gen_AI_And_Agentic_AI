import requests

url = 'http://localhost:8000/geminiask'

json_data = {
    'prompt':'who is captain america'
}

try:
    response = requests.post(url, json=json_data)
    print(f'Status Code:{response.status_code}')
    print("Response JSON:")
    print(response.json())

except requests.exceptions.RequestException as e:
    print(f'An error occured : {e}') 