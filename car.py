import tkinter as tk

def check():
    if car.get() == "Yes":
        result.set("🚗 Car started → Fasten your seatbelt!")
        result_label.config(fg="red")
    else:
        result.set("Car not started.")
        result_label.config(fg="green")

root = tk.Tk()
root.title("Car Seatbelt Agent")
root.geometry("400x250")
root.config(bg="#E6F0FA")  # light blue background

tk.Label(root, text="Did the car start?", font=("Arial", 16), bg="#E6F0FA").pack(pady=10)

car = tk.StringVar()
tk.Radiobutton(root, text="Yes", variable=car, value="Yes", font=("Arial", 14), bg="#E6F0FA").pack()
tk.Radiobutton(root, text="No", variable=car, value="No", font=("Arial", 14), bg="#E6F0FA").pack()

tk.Button(root, text="Check", command=check, font=("Arial", 14), bg="#4CAF50", fg="white").pack(pady=15)

result = tk.StringVar()
result_label = tk.Label(root, textvariable=result, font=("Arial", 16), bg="#E6F0FA")
result_label.pack()

root.mainloop()
