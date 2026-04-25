import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk

exercises = {
    "Yoga": {"calories": 4, "enjoyment": 5, "indoor": True},
    "Running": {"calories": 9, "enjoyment": 9, "indoor": False},
    "Dance Workout": {"calories": 6, "enjoyment": 10, "indoor": True},
    "Cycling": {"calories": 7, "enjoyment": 10, "indoor": False}
}

images = {
    "Yoga": "yoga.gif",
    "Running": "running.gif",
    "Dance Workout": "dance.gif",
    "Cycling": "cycling.gif"
}

def recommend_exercise():
    energy = energy_var.get()
    weather = weather_var.get()
    goal = goal_var.get()

    if energy == "" or weather == "" or goal == "":
        messagebox.showerror("Error", "Please select all options")
        return

    utilities = {}
    for ex in exercises:
        score = 0
        if goal == "Weight Loss":
            score += exercises[ex]["calories"]
        if goal == "Relaxation" and ex == "Yoga":
            score += 5
        score += exercises[ex]["enjoyment"]
        if energy == "Low" and ex == "Yoga":
            score += 3
        if energy == "High" and ex in ["Running", "Dance Workout"]:
            score += 3
        if weather == "Rainy":
            score += 2 if exercises[ex]["indoor"] else -2
        utilities[ex] = score

    best = max(utilities, key=utilities.get)
    best_score = utilities[best]

    show_result(best, best_score)

def show_result(best, best_score):
    root.withdraw()

    result_window = tk.Toplevel()
    result_window.title("Exercise Result")
    result_window.geometry("450x500")
    result_window.configure(bg="#2C3E50")  

    tk.Label(result_window,
             text="Recommended Exercise",
             font=("Arial",16,"bold"),
             bg="#2C3E50",
             fg="#ECF0F1").pack(pady=10)

    tk.Label(result_window,
             text=f"{best}\nUtility Score: {best_score}",
             font=("Arial",14,"bold"),
             bg="#2C3E50",
             fg="#140A3A").pack(pady=10)

    # Image display
    image_label = tk.Label(result_window,bg="#2C3E50")
    image_label.pack(pady=20)

    try:
        img = Image.open(images[best])
        img = img.resize((250,250))
        photo = ImageTk.PhotoImage(img)
        image_label.config(image=photo)
        image_label.image = photo
    except:
        image_label.config(text="GIF not found", fg="white")

    # Close button
    def close_result():
        result_window.destroy()
        root.deiconify()  # show main window again

    tk.Button(result_window,
              text="Close",
              command=close_result,
              font=("Arial",12,"bold"),
              bg="#140A3A",
              fg="white").pack(pady=15)

# ---------------- MAIN WINDOW ----------------
root = tk.Tk()
root.title("Exercise Recommendation Agent")
root.geometry("600x500")
root.configure(bg="#34495E")  # nice modern blue-grey

# Title
tk.Label(root,
         text="Utility Based Exercise Agent",
         font=("Arial",16,"bold"),
         bg="#34495E",
         fg="#ECF0F1").pack(pady=15)

# Form frame
form_frame = tk.Frame(root,bg="#34495E")
form_frame.pack(pady=10)

# Energy
tk.Label(form_frame,text="Energy Level:",bg="#34495E",fg="#ECF0F1").grid(row=0,column=0,padx=10,pady=10,sticky="w")
energy_var = tk.StringVar()
energy_box = ttk.Combobox(form_frame,textvariable=energy_var,state="readonly")
energy_box["values"] = ("Low","Medium","High")
energy_box.grid(row=0,column=1,padx=10,pady=10)

# Weather
tk.Label(form_frame,text="Weather:",bg="#34495E",fg="#ECF0F1").grid(row=1,column=0,padx=10,pady=10,sticky="w")
weather_var = tk.StringVar()
weather_box = ttk.Combobox(form_frame,textvariable=weather_var,state="readonly")
weather_box["values"] = ("Sunny","Rainy")
weather_box.grid(row=1,column=1,padx=10,pady=10)
# Goal
tk.Label(form_frame,text="Fitness Goal:",bg="#34495E",fg="#ECF0F1").grid(row=2,column=0,padx=10,pady=10,sticky="w")
goal_var = tk.StringVar()
goal_box = ttk.Combobox(form_frame,textvariable=goal_var,state="readonly")
goal_box["values"] = ("Weight Loss","Relaxation")
goal_box.grid(row=2,column=1,padx=10,pady=10)
 
# Button
tk.Button(root,
          text="Recommend Exercise",
          command=recommend_exercise,
          bg="#140A3A",
          fg="white",
          font=("Arial",12,"bold")).pack(pady=25)

root.mainloop()