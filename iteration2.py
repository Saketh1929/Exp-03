def temperature_model(x): return 1 * x**2 - 5 * x + 6
def humidity_model(x): return 0.5 * x**2 - 3 * x + 10
def wind_speed_model(x): return 0.2 * x**2 + 1 * x + 5

def validate(value): return max(0, value)

def main():
    x = 2
    print("Weather Prediction at x=", x)
    print("Temperature:", validate(temperature_model(x)))
    print("Humidity:", validate(humidity_model(x)))
    print("Wind speed:", validate(wind_speed_model(x)))

if __name__ == "__main__":
    main()
