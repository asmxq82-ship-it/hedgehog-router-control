from backend.router import check_router

def main():
    print("Hedgehog Router Control")
    print("-----------------------")

    result = check_router()

    if result["connected"]:
        print("Router page is reachable")
    else:
        print("Router is not reachable")

    print(result["message"])

if __name__ == "__main__":
    main()
