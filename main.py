import time
from database import WeatherDatabase
from weather_parser import WeatherParser

def main():
    db = WeatherDatabase()
    parser = WeatherParser("Kyiv")   # тут можна змінити місто

    try:
        while True:
            temp = parser.get_temperature()
            db.insert(temp)

            print("[INFO] Очікування 30 хвилин...\n")
            time.sleep(1800)  # 30 хвилин

    except KeyboardInterrupt:
        print("\nПрограму зупинено.")
        db.close()

if __name__ == "__main__":
    main()
