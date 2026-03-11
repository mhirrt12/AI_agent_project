import tkinter as tk
from PIL import Image, ImageTk, ImageDraw

class WeatherAgent:
    def __init__(self):
        self.history = []
        self.max_history = 5

    def add_data(self, temp, humidity, pressure):
        self.history.append({"temp": temp, "humidity": humidity, "pressure": pressure})
        if len(self.history) > self.max_history:
            self.history.pop(0)

    def predict_weather(self, temp, humidity, pressure):
        self.add_data(temp, humidity, pressure)

        rainy_trend = False
        if len(self.history) >= 2:
            if (self.history[-1]["humidity"] > self.history[-2]["humidity"] and
                self.history[-1]["pressure"] < self.history[-2]["pressure"]):
                rainy_trend = True

        if rainy_trend or humidity > 80:
            return "Rainy"
        elif temp > 25 and humidity < 60:
            return "Sunny"
        else:
            return "Cloudy"


class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Weather Prediction System")
        self.root.geometry("500x600")
        self.root.configure(bg="#f0f0f0")

        self.agent = WeatherAgent()
        self.images = self.create_weather_images()
        self.setup_ui()

    def create_weather_images(self):
        images = {}
        size = 200

        sun = Image.new("RGB", (size, size), "white")
        draw = ImageDraw.Draw(sun)
        draw.ellipse((50,50,150,150), fill="yellow")
        images["Sunny"] = ImageTk.PhotoImage(sun)

        rain = Image.new("RGB", (size, size), "white")
        draw = ImageDraw.Draw(rain)
        draw.ellipse((50,50,150,120), fill="gray")
        draw.line((80,120,80,160), fill="blue", width=3)
        draw.line((100,120,100,160), fill="blue", width=3)
        draw.line((120,120,120,160), fill="blue", width=3)
        images["Rainy"] = ImageTk.PhotoImage(rain)

        cloud = Image.new("RGB", (size, size), "white")
        draw = ImageDraw.Draw(cloud)
        draw.ellipse((50,60,150,120), fill="gray")
        draw.ellipse((70,50,130,110), fill="gray")
        images["Cloudy"] = ImageTk.PhotoImage(cloud)

        return images

    def setup_ui(self):
        header = tk.Label(self.root, text="Weather Prediction System",
                          font=("Arial", 18, "bold"), bg="#1f618d", fg="white")
        header.pack(fill="x", pady=10)

        self.weather_label = tk.Label(self.root, text="Weather will appear here", font=("Arial",14))
        self.weather_label.pack(pady=10)

        self.image_label = tk.Label(self.root)
        self.image_label.pack(pady=10)

        input_frame = tk.Frame(self.root, bg="#f0f0f0")
        input_frame.pack(pady=10)

        tk.Label(input_frame, text="Temperature (°C):").grid(row=0, column=0, padx=5, pady=5)
        self.temp_entry = tk.Entry(input_frame)
        self.temp_entry.grid(row=0, column=1)

        tk.Label(input_frame, text="Humidity (%):").grid(row=1, column=0, padx=5, pady=5)
        self.humidity_entry = tk.Entry(input_frame)
        self.humidity_entry.grid(row=1, column=1)

        tk.Label(input_frame, text="Pressure (hPa):").grid(row=2, column=0, padx=5, pady=5)
        self.pressure_entry = tk.Entry(input_frame)
        self.pressure_entry.grid(row=2, column=1)

        predict_btn = tk.Button(self.root, text="Predict Weather",
                                command=self.predict_weather,
                                bg="#3498db", fg="white")
        predict_btn.pack(pady=10)

        self.history_label = tk.Label(self.root, text="Past readings will appear here",
                                      justify="left", bg="#f0f0f0")
        self.history_label.pack(pady=10)

        self.update_history()

    def predict_weather(self):
        try:
            temp = float(self.temp_entry.get())
            humidity = float(self.humidity_entry.get())
            pressure = float(self.pressure_entry.get())
        except ValueError:
            self.weather_label.config(text="Please enter valid numbers!")
            return

        prediction = self.agent.predict_weather(temp, humidity, pressure)

        self.weather_label.config(text=f"Predicted Weather: {prediction}")
        self.image_label.config(image=self.images[prediction])

        self.update_history()

    def update_history(self):
        text = "History:\n"
        for i, data in enumerate(self.agent.history):
            text += f"Reading {i+1}: Temp={data['temp']}°C, Humidity={data['humidity']}%, Pressure={data['pressure']}hPa\n"

        self.history_label.config(text=text)


def main():
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()