import tkinter as tk
from tkinter import ttk
import ttkbootstrap as tb
from PIL import Image, ImageTk
import csv
import os
from datetime import datetime
import subprocess
from tkinter import messagebox

status=""
csv_file = "carbon_footprint_records.csv"

def append_to_csv(data):
    file_exists = os.path.isfile(csv_file)
    headers = ['Time', 'Driving (km)', 'Electricity (kWh)', 'Flights (hours)','Carbon Footprint', 'Status']
    if not file_exists:
        with open(csv_file, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=headers)
            writer.writeheader()
    
    with open(csv_file, 'a', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writerow(data)

def open_excel_file(): 
    if os.path.isfile(csv_file):
        try:
            subprocess.Popen(['start', csv_file], shell=True)
        except Exception:
            print("Error opening file")
    else:
        print("File not found.")
        
def calculate_footprint():
    global home_window
    try:
        driving_km = float(driving_entry.get())
        electricity_kwh = float(electricity_entry.get())
        flights_hours = float(flights_entry.get())
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers.")
        return
    footprint = (driving_km * 0.21) + (electricity_kwh * 0.92) + (flights_hours * 90)
    global status
    if footprint < 300:
        status = "In Control"
        image = Image.open("Picture1.png")
    elif 300 <=footprint <= 900:
        status = "Midway"
        image = Image.open("Picture3.png")
    else:
        status = "Not in Control"
        image = Image.open("Picture2.png")
    
    result_label['text'] = f"Estimated Monthly Carbon Footprint: {footprint:.2f} kg"
    status_label['text'] = f"Status: {status}"
    
    resized = image.resize((200, 150))
    photo = ImageTk.PhotoImage(resized)
    
    home_window.photo = photo
    
    if hasattr(home_window, 'image_label'):
        home_window.image_label.config(image=photo)
    else:
        home_window.image_label = ttk.Label(home_window, image=photo)
        home_window.image_label.pack(pady=20)

    now = datetime.now().strftime("%Y-%m-%d")
    data = {'Time': now,
        'Driving (km)': driving_km,
        'Electricity (kWh)': electricity_kwh,
        'Flights (hours)': flights_hours,
        'Carbon Footprint': footprint,
        'Status': status}
    append_to_csv(data)
    
def open_home_window():
    global home_window
    
    home_window = tk.Toplevel()
    home_window.title("Home")
    home_window.geometry("600x7500")
    
    home_label = ttk.Label(home_window, text=f"Welcome to the Home Screen {username}")
    home_label.pack(pady=20)
    

    ttk.Label(home_window, text="Avg Kilometers driven this month:").pack(pady=(10, 5))
    global driving_entry
    driving_entry = ttk.Entry(home_window)
    driving_entry.pack(pady=5)
    
    ttk.Label(home_window, text="Electricity usage in kWh this month:").pack(pady=(10, 5))
    global electricity_entry
    electricity_entry = ttk.Entry(home_window)
    electricity_entry.pack(pady=5)
    
    ttk.Label(home_window, text="Hours of flight this month:").pack(pady=(10, 5))
    global flights_entry
    flights_entry = ttk.Entry(home_window)
    flights_entry.pack(pady=5)
    
    calculate_button = ttk.Button(home_window, text="Calculate Footprint", command=calculate_footprint)
    calculate_button.pack(pady=20)
    
    global result_label
    result_label = ttk.Label(home_window, text="")
    result_label.pack(pady=10)

    global status_label
    status_label = ttk.Label(home_window, text='Status: Not Calculated Yet',
    font=("Helvetica", 10, "bold"),
    foreground="red",
    anchor="center")
    status_label.pack(pady=(20, 5))

    open_button = ttk.Button(home_window, text="Open Excel File", command=open_excel_file)
    open_button.pack(pady=(20, 4))

    tips_button = ttk.Button(home_window, text="Tips", command=lambda:[home_window.withdraw(),open_tips()])
    tips_button.pack(pady=(20, 3))

    home_button = ttk.Button(home_window, text="Close", command=home_window.destroy)
    home_button.pack(pady=(20, 2))

def open_tips():
    tips_window = tb.Toplevel()
    tips_window.title("Tips")
    tips_window.geometry("500x500")

    ttk.Label(tips_window, text="Tips to reduce carbon Footprint",
    font=("Helvetica", 16, "bold"),
    background="lightgreen",
    foreground="darkblue",
    padding=10,
    anchor="center").pack(pady=(20, 5))

    text = ("• Reduce meat consumption.",
        "• Opt for energy-efficient appliances.",
        "• Use public transport or carpool.",
        "• Minimize water and energy waste.",
        "• Recycle and compost waste.",
        "• Use energy-efficient appliances and LED bulbs.",
        "• Unplug devices when not in use to prevent energy loss.",
        "• Install a programmable thermostat to optimize heating & cooling.")
    
    final_text = "\n".join(text)
    label = ttk.Label(tips_window, text=final_text, font=("Helvetica", 12))
    label.pack(pady=20)

    back_button = ttk.Button(tips_window, text="Close", command=tips_window.destroy)
    back_button.pack(pady=(20, 2))

    

def show_login_window():
    main_window.withdraw()

    global login_window, username_entry,password_entry
    login_window = tb.Toplevel()
    login_window.title("Login")
    login_window.geometry("500x300")

    ttk.Label(login_window, text="Username").pack(pady=(20, 5))
    username_entry= ttk.Entry(login_window)
    username_entry.pack(pady=5)


    ttk.Label(login_window, text="Password").pack(pady=(10, 5))
    password_entry = ttk.Entry(login_window, show="*")
    password_entry.pack(pady=5)

    global username
    username=username_entry.get()

    login_button = ttk.Button(login_window, text="Login", command=validate_login)
    login_button.pack(pady=20)

def validate_login():
    username = username_entry.get()
    password = password_entry.get()
    if not username or not password:
        messagebox.showerror("Input Error", "Both Username and Password fields must be filled.")
    else:
        login_window.destroy()
        open_home_window()


main_window = tb.Window(themename="minty")
main_window.title("Main")
main_window.geometry("500x600")

ttk.Label(main_window, text="What is a carbon footprint? you ask.",
    font=("Helvetica", 16, "bold"),
    background="lightgreen",
    foreground="darkblue",
    padding=10,
    anchor="center").pack(pady=(20, 5))

ttk.Label(main_window, text='''We all leave a mark on our planet.Think of your carbon footprint as your
personal impact.
In technical terms, your carbon footprint is the amount of greenhouse gas
you produce in units of carbon dioxide. This footprint is determined by
your daily lifestyle and activities, such as travel (car, plane, train, etc),
electrical use,consumption of products and services, foods you eat, etc.''',
    font=("Helvetica", 10, "bold"),
    foreground="darkblue",
    padding=10,
    anchor="center").pack(pady=(20, 5))
ttk.Label(main_window, text='''Login and keep track of your monthly footprint and learn
          more on how you can improve your results''',
    font=("Helvetica", 10, "bold"),
    foreground="darkblue",
    padding=10,
    anchor="center").pack(pady=(20, 5))


login_button = ttk.Button(main_window, text="Login", command=show_login_window)
login_button.pack(pady=20)

image = Image.open("carbon.jpg")
resized= image.resize((350, 200))
photo = ImageTk.PhotoImage(resized)

image_label = ttk.Label(main_window, image=photo)
image_label.pack(pady=20)

image_label.image = photo

main_window.mainloop()

