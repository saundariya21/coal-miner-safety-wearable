"""Read temperature values from Firebase, average 8 readings, write the result back."""
import os
from time import sleep

import pyrebase

config = {
    "apiKey": os.environ["FIREBASE_API_KEY"],
    "authDomain": os.environ["FIREBASE_AUTH_DOMAIN"],
    "databaseURL": os.environ["FIREBASE_DATABASE_URL"],
    "storageBucket": os.environ["FIREBASE_STORAGE_BUCKET"],
}

SAMPLES = 8
PLACEHOLDER = "1234"  # marks a reading as already used

database = pyrebase.initialize_app(config).database()


def read_temperature():
    """Wait until a new reading (3 characters or fewer) is available."""
    while True:
        value = str(database.child("sensor_data").child("temp").get().val())
        if value.isdigit() and len(value) <= 3:
            return int(value)
        sleep(1)


def main():
    while True:
        total = 0
        for _ in range(SAMPLES):
            total += read_temperature()
            database.child("sensor_data").update({"temp": PLACEHOLDER})
        average = total / SAMPLES
        print(f"Average temperature: {average}")
        database.child("sensor_data").update({"temp_1": str(average)})


if __name__ == "__main__":
    main()
