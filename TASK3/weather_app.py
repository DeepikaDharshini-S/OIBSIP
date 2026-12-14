
import tkinter as tk
from tkinter import messagebox
import requests
import os
from dotenv import load_dotenv


# Load API key securely from .env
load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")

WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"


class WeatherApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Weather App")
        self.root.geometry("520x650")
        self.root.resizable(False, False)
        self.root.configure(bg="#172033")

        self.create_interface()

    def create_interface(self):

        title = tk.Label(
            self.root,
            text="WEATHER DASHBOARD",
            font=("Arial", 23, "bold"),
            bg="#172033",
            fg="white"
        )
        title.pack(pady=(30, 5))

        subtitle = tk.Label(
            self.root,
            text="Check real-time weather conditions",
            font=("Arial", 11),
            bg="#172033",
            fg="#b8c5d9"
        )
        subtitle.pack(pady=5)

        search_frame = tk.Frame(
            self.root,
            bg="#172033"
        )
        search_frame.pack(pady=25)

        self.city_entry = tk.Entry(
            search_frame,
            font=("Arial", 13),
            width=24,
            justify="center"
        )
        self.city_entry.pack(side="left", padx=5, ipady=9)
        self.city_entry.insert(0, "Chennai")

        search_button = tk.Button(
            search_frame,
            text="SEARCH",
            command=self.get_weather,
            bg="#55d6be",
            fg="#172033",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=15,
            pady=10
        )
        search_button.pack(side="left", padx=5)

        self.city_label = tk.Label(
            self.root,
            text="Enter a city to check weather",
            font=("Arial", 17, "bold"),
            bg="#172033",
            fg="white"
        )
        self.city_label.pack(pady=10)

        self.icon_label = tk.Label(
            self.root,
            text="🌤️",
            font=("Arial", 65),
            bg="#172033",
            fg="white"
        )
        self.icon_label.pack(pady=5)

        self.temp_label = tk.Label(
            self.root,
            text="-- °C",
            font=("Arial", 38, "bold"),
            bg="#172033",
            fg="#55d6be"
        )
        self.temp_label.pack(pady=5)

        self.condition_label = tk.Label(
            self.root,
            text="Weather condition",
            font=("Arial", 15),
            bg="#172033",
            fg="white"
        )
        self.condition_label.pack(pady=5)

        details = tk.Frame(
            self.root,
            bg="#24324a",
            padx=25,
            pady=25
        )
        details.pack(padx=35, pady=25, fill="x")

        self.feels_label = self.create_detail(
            details, "Feels Like", "-- °C"
        )

        self.humidity_label = self.create_detail(
            details, "Humidity", "-- %"
        )

        self.wind_label = self.create_detail(
            details, "Wind Speed", "-- m/s"
        )

        self.pressure_label = self.create_detail(
            details, "Pressure", "-- hPa"
        )

        self.status_label = tk.Label(
            self.root,
            text="Ready to search",
            font=("Arial", 9),
            bg="#172033",
            fg="#b8c5d9"
        )
        self.status_label.pack(pady=5)

        tk.Button(
            self.root,
            text="CLEAR",
            command=self.clear_weather,
            bg="#d9534f",
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=25,
            pady=9
        ).pack(pady=10)

        self.root.bind("<Return>", lambda event: self.get_weather())

    def create_detail(self, parent, title, value):

        frame = tk.Frame(
            parent,
            bg="#24324a"
        )
        frame.pack(fill="x", pady=7)

        tk.Label(
            frame,
            text=title,
            font=("Arial", 11),
            bg="#24324a",
            fg="#b8c5d9"
        ).pack(side="left")

        value_label = tk.Label(
            frame,
            text=value,
            font=("Arial", 11, "bold"),
            bg="#24324a",
            fg="#55d6be"
        )
        value_label.pack(side="right")

        return value_label

    def get_weather(self):

        if not API_KEY:
            messagebox.showerror(
                "API Key Missing",
                "Please add your API key to the .env file."
            )
            return

        city = self.city_entry.get().strip()

        if not city:
            messagebox.showwarning(
                "Input Required",
                "Please enter a city name."
            )
            return

        self.status_label.config(
            text="Fetching weather data..."
        )
        self.root.update_idletasks()

        params = {
            "q": city,
            "appid": API_KEY,
            "units": "metric"
        }

        try:
            response = requests.get(
                WEATHER_URL,
                params=params,
                timeout=15
            )

            if response.status_code == 404:
                messagebox.showerror(
                    "City Not Found",
                    "Please enter a valid city name."
                )
                self.status_label.config(
                    text="City not found"
                )
                return

            if response.status_code == 401:
                messagebox.showerror(
                    "API Authentication Error",
                    "Your API key may be invalid or not activated yet."
                )
                self.status_label.config(
                    text="API authentication failed"
                )
                return

            response.raise_for_status()

            data = response.json()
            self.display_weather(data)

        except requests.exceptions.Timeout:
            messagebox.showerror(
                "Timeout",
                "The weather service took too long to respond."
            )
            self.status_label.config(
                text="Request timed out"
            )

        except requests.exceptions.ConnectionError:
            messagebox.showerror(
                "Connection Error",
                "Please check your internet connection."
            )
            self.status_label.config(
                text="Connection failed"
            )

        except requests.exceptions.RequestException as error:
            messagebox.showerror(
                "Weather Error",
                f"Unable to retrieve weather data.\n{error}"
            )
            self.status_label.config(
                text="Weather request failed"
            )

        except (KeyError, TypeError, ValueError):
            messagebox.showerror(
                "Data Error",
                "Unexpected weather data received."
            )
            self.status_label.config(
                text="Unable to read weather data"
            )

    def display_weather(self, data):

        city = data["name"]
        country = data["sys"]["country"]

        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        pressure = data["main"]["pressure"]
        wind_speed = data["wind"]["speed"]

        description = data["weather"][0]["description"].title()
        weather_main = data["weather"][0]["main"]

        icons = {
            "Clear": "☀️",
            "Clouds": "☁️",
            "Rain": "🌧️",
            "Drizzle": "🌦️",
            "Thunderstorm": "⛈️",
            "Snow": "❄️",
            "Mist": "🌫️",
            "Fog": "🌫️",
            "Haze": "🌫️"
        }

        icon = icons.get(weather_main, "🌤️")

        self.city_label.config(
            text=f"{city}, {country}"
        )

        self.icon_label.config(
            text=icon
        )

        self.temp_label.config(
            text=f"{temperature:.1f} °C"
        )

        self.condition_label.config(
            text=description
        )

        self.feels_label.config(
            text=f"{feels_like:.1f} °C"
        )

        self.humidity_label.config(
            text=f"{humidity} %"
        )

        self.wind_label.config(
            text=f"{wind_speed} m/s"
        )

        self.pressure_label.config(
            text=f"{pressure} hPa"
        )

        self.status_label.config(
            text="Weather data updated successfully"
        )

    def clear_weather(self):

        self.city_entry.delete(0, tk.END)

        self.city_label.config(
            text="Enter a city to check weather"
        )

        self.icon_label.config(text="🌤️")
        self.temp_label.config(text="-- °C")
        self.condition_label.config(text="Weather condition")

        self.feels_label.config(text="-- °C")
        self.humidity_label.config(text="-- %")
        self.wind_label.config(text="-- m/s")
        self.pressure_label.config(text="-- hPa")

        self.status_label.config(
            text="Ready to search"
        )


if __name__ == "__main__":

    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()
