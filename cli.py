from weather import fetch_weather, extract_weather, analyze

def main():
    city = input("Enter city: ")

    data = fetch_weather(city)
    if not data:
        print("Failed")
        return

    weather = extract_weather(data)
    analysis = analyze(weather)

    print(weather)
    print(analysis)


if __name__ == "__main__":
    main()