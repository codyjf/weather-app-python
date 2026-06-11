# Error-Tolerant Python Weather Utility

A command-line Python application that interfaces with WeatherAPI to fetch real-time weather data. This project focuses on defensive data-validation and modular control-flow design.

## Features
* **Modular Architecture:** Complete separation of concerns between network requests (`get_weather`) and terminal presentation (`display_weather`).
* **Robust Error Handling:** Employs a dual-return architecture (tuple tracking data and status tokens) to handle user inputs, API authentication issues, and network drops differently.
* **Typo Protection:** Gracefully catches invalid location queries (HTTP 400) without crashing or terminating the app session.

## How It Works
Instead of returning just a dictionary or `None`, the core API fetching engine returns a `(data, status_token)` tuple. This allows the application loop to make smart execution decisions:
* `SUCCESS` -> Renders weather metrics.
* `CITY_NOT_FOUND` -> Alerts user of typo and keeps loop running.
* `AUTH_ERROR` / `NETWORK_ERROR` -> Safely terminates the program to avoid infinite loops on broken states.

## Setup & Installation
1. Clone this repository.
2. Install dependencies in terminal: `pip install requests`
3. Run the script: `python weather.py`