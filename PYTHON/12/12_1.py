import requests

def main():
    url = "https://api.chucknorris.io/jokes/random"
    r = requests.get(url, timeout=10)
    r.raise_for_status()
    data = r.json()


    print(data["value"])

if __name__ == "__main__":
    main()
