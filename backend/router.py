import requests

ROUTER_URL = "http://192.168.1.1"

def check_router():
    try:
        response = requests.get(
            ROUTER_URL,
            timeout=5
        )

        if response.status_code == 200:
            return {
                "connected": True,
                "message": "Router page is reachable"
            }

        return {
            "connected": False,
            "message": "Router returned an unexpected status"
        }

    except requests.RequestException:
        return {
            "connected": False,
            "message": "Router is not reachable"
        }

if __name__ == "__main__":
    print(check_router())

