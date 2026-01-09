import requests
API_URL="http://127.0.0.1:8000/students"
def fetch_students_data():
    response=requests.get(API_URL)

    if response.status_code!=200:
        raise Exception("Failed to fetch data from API")
    return response.json()