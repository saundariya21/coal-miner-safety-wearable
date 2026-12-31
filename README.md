# Transparent OLED Wearable for Coal Miners

Final year B.Tech (IT) project, Easwari Engineering College, 2024-2025.


## Overview
A wearable safety system that monitors hazards in coal mines and alerts miners.

## Design (from the project report)
- ESP32 microcontroller
- MQ135 and MQ4 gas sensors, DHT11 temperature sensor
- OLED display and voice alert module
- LoRa RA02 for long-range communication
- Firebase for cloud storage
- Machine learning for temperature prediction

## What is in this repository
`src/monitor.py` reads temperature values from Firebase, averages 8 readings and writes the result back.
It is a cleaned-up version of the sample code in the report. Device firmware and a trained model are not included.

## Run
    pip install -r requirements.txt
    # set the variables listed in .env.example in your terminal
    python src/monitor.py
    ## Photos

![Wearable hardware](<hardware (1).jpg>)
![Real-time readings on the OLED](oled-realtime.jpg)
![Predicted temperature on the OLED](oled-predicted.jpg)
