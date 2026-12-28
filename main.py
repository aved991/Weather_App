import requests

response= requests.get("https://jsonplaceholder.typicode.com/todos/1")
if response.status_code==200:
    print("Request succesful")
else:
    print("Request failed")

data= response.json()
print("user ID:", data["userId"])
print("Task ID:", data["id"])
print("Title:", data["title"])
print("Completed:", data["completed"])


weather_data= {
    "city": "Hyderabad",
    "temperature":{
        "current": 29,
        "minimum": 25,
        "maximum": 33
    }
}