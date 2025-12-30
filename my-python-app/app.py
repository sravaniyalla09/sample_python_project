import requests

def fetch_data():
    url = "https://api.github.com"
    response = requests.get(url)
    print(f"Connecting to {url}... Status: {response.status_code}")

if __name__ == "__main__":
    fetch_data()
