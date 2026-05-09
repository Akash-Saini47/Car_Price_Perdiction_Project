from tkinter import *
import pickle
from PIL import Image, ImageTk
from tkinter import messagebox

# Load the model and scaler values
with open('./saved_models/RandomForestRegressor.pkl', 'rb') as file:
    model = pickle.load(file)

with open('./saved_scaling/scaler.pkl', 'rb') as file:
    scaler = pickle.load(file)

# radio btn values    
on_seller_selected_value = ""
on_fuel_selected_value = ""
on_transmission_selected_value = ""

def pred_price():
    try:
        input_values = []

        input_values.append(int(vehicle_age_entry.get()))
        input_values.append(int(km_driven_entry.get()))
        input_values.append(float(car_mileage_entry.get()))
        input_values.append(int(car_engine_entry.get()))
        input_values.append(float(car_power_entry.get()))

        if int(car_seats_entry.get()) <= 7:
            input_values.append(int(car_seats_entry.get()))
        else:
            messagebox.showerror('Input Error', 'Invalid seat selected. Maximum allowed is 7.')
            return

        # seller type
        if on_seller_selected_value == 'Dealer':
            input_values.extend([1, 0, 0])
        elif on_seller_selected_value == 'Individual':
            input_values.extend([0, 1, 0])
        else:
            input_values.extend([0, 0, 1])

        # fuel type
        if on_fuel_selected_value == 'CNG':
            input_values.extend([1, 0, 0, 0, 0])
        elif on_fuel_selected_value == 'Diesel':
            input_values.extend([0, 1, 0, 0, 0])
        elif on_fuel_selected_value == 'Electric':
            input_values.extend([0, 0, 1, 0, 0])
        elif on_fuel_selected_value == 'LPG':
            input_values.extend([0, 0, 0, 1, 0])
        else:
            input_values.extend([0, 0, 0, 0, 1])

        # transmission type
        if on_transmission_selected_value == 'Automatic':
            input_values.extend([1, 0])
        else:
            input_values.extend([0, 1])

        if len(input_values) == 16:
            input_scaled = scaler.transform([input_values])
            predicted_price = model.predict(input_scaled)[0]
            price_label.config(text=f'\ud83d\udcb0 Predicted Price: Rs. {int(predicted_price)}')
        else:
            messagebox.showerror('Input Error', 'Invalid input values.')
    except Exception as e:
        messagebox.showerror('Prediction Error', f'Error in prediction: {e}')


# GUI Setup
root = Tk()
root.title('\ud83d\ude97 Car Price Prediction App')

# Get screen size
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

app_width = int(screen_width * 0.9)
app_height = int(screen_height * 0.9)
root.geometry(f"{app_width}x{app_height}")

# Scrollable canvas setup
canvas = Canvas(root, highlightthickness=0)
canvas.pack(side=LEFT, fill=BOTH, expand=True)

vsb = Scrollbar(root, orient=VERTICAL, command=canvas.yview)
vsb.pack(side=RIGHT, fill=Y)
canvas.configure(yscrollcommand=vsb.set)

scroll_frame = Frame(canvas)
scroll_window = canvas.create_window((0, 0), window=scroll_frame, anchor="nw")

# Load and resize background image
bg_image = Image.open("C:\\Users\\saini\\OneDrive\\Documents\\internship_2025\\Research_engineer_project\\Car_Price_Perdiction_Project\\app\\car_bg.png")
bg_image = bg_image.resize((app_width, app_height), Image.Resampling.LANCZOS)
bg_photo = ImageTk.PhotoImage(bg_image)

bg_label = Label(scroll_frame, image=bg_photo)
bg_label.image = bg_photo
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

# Dynamic update to scroll region
def on_configure(event):
    canvas.configure(scrollregion=canvas.bbox("all"))
    canvas.itemconfig(scroll_window, width=canvas.winfo_width())
scroll_frame.bind("<Configure>", on_configure)

# Mouse scroll event
canvas.bind_all("<MouseWheel>", lambda event: canvas.yview_scroll(int(-1 * (event.delta / 120)), "units"))

# Overlay frame
overlay_width = int(app_width * 0.85)
overlay_x = int((app_width - overlay_width) / 2)

overlay = Frame(scroll_frame, bg='white', bd=0)
overlay.pack(padx=overlay_x, pady=30, fill=BOTH, expand=True)

# Title
Label(overlay, text='\ud83d\ude97 Car Price Prediction App', fg='darkblue', font=('Segoe UI', 28, 'bold'), bg='white').pack(pady=20)

def create_labeled_entry(parent, label_text):
    container = Frame(parent, bg='white')
    container.pack(pady=10)

    label = Label(container, text=label_text, font=('Segoe UI', 12, 'bold'), bg='white', fg='#333', anchor='e', width=15)
    label.grid(row=0, column=0, sticky='e', padx=(0, 10))

    entry = Entry(container, font=('Segoe UI', 12), bg='#f5f5f5', fg='black',
                  relief='flat', highlightthickness=1, highlightbackground='#ccc', width=40, justify='left')
    entry.grid(row=0, column=1, sticky='w')

    return entry

car_name_entry = create_labeled_entry(overlay, 'Car Name:')
vehicle_age_entry = create_labeled_entry(overlay, 'Vehicle Age:')
km_driven_entry = create_labeled_entry(overlay, 'KM Driven:')
car_mileage_entry = create_labeled_entry(overlay, 'Car Mileage:')
car_engine_entry = create_labeled_entry(overlay, 'Car Engine:')
car_power_entry = create_labeled_entry(overlay, 'Car Power:')
car_seats_entry = create_labeled_entry(overlay, 'Car Seats:')

# Seller type radio
seller_type_frame = Frame(overlay, bg='white')
seller_type_frame.pack(pady=10)
Label(seller_type_frame, text='Seller Type:', font=('Segoe UI', 12, 'bold'), bg='white', fg='#333').pack(side=LEFT, padx=10)

seller_type_values = {'Dealer': 'Dealer', 'Individual': 'Individual', 'Trustmark Dealer': 'Trustmark Dealer'}
selected_seller = StringVar(root, value='Dealer')

def on_seller_selected():
    global on_seller_selected_value
    on_seller_selected_value = selected_seller.get()

for text, value in seller_type_values.items():
    Radiobutton(seller_type_frame, text=text, variable=selected_seller, value=value,
                command=on_seller_selected, font=('Segoe UI', 10), bg='white', activebackground='white', highlightthickness=0).pack(side=LEFT, padx=10)

# Fuel type radio
fuel_type_frame = Frame(overlay, bg='white')
fuel_type_frame.pack(pady=10)
Label(fuel_type_frame, text='Fuel Type:', font=('Segoe UI', 12, 'bold'), bg='white', fg='#333').pack(side=LEFT, padx=10)

fuel_type_values = {'CNG': 'CNG', 'Diesel': 'Diesel', 'Electric': 'Electric', 'LPG': 'LPG', 'Petrol': 'Petrol'}
selected_fuel = StringVar(root, value='Petrol')

def on_fuel_selected():
    global on_fuel_selected_value
    on_fuel_selected_value = selected_fuel.get()

for text, value in fuel_type_values.items():
    Radiobutton(fuel_type_frame, text=text, variable=selected_fuel, value=value,
                command=on_fuel_selected, font=('Segoe UI', 10), bg='white', activebackground='white', highlightthickness=0).pack(side=LEFT, padx=10)

# Transmission type radio
transmission_type_frame = Frame(overlay, bg='white')
transmission_type_frame.pack(pady=10)
Label(transmission_type_frame, text='Transmission Type:', font=('Segoe UI', 12, 'bold'), bg='white', fg='#333').pack(side=LEFT, padx=10)

transmission_type_values = {'Automatic': 'Automatic', 'Manual': 'Manual'}
selected_transmission = StringVar(root, value='Manual')

def on_transmission_selected():
    global on_transmission_selected_value
    on_transmission_selected_value = selected_transmission.get()

for text, value in transmission_type_values.items():
    Radiobutton(transmission_type_frame, text=text, variable=selected_transmission, value=value,
                command=on_transmission_selected, font=('Segoe UI', 10), bg='white', activebackground='white', highlightthickness=0).pack(side=LEFT, padx=10)

# Set default values
on_seller_selected()
on_fuel_selected()
on_transmission_selected()

# Predict Button
Button(overlay, text='\ud83d\udcc8 Predict Price', command=pred_price,
       font=('Segoe UI', 14, 'bold'), bg='#28a745', fg='white',
       activebackground='#218838', relief='flat', bd=0, padx=20, pady=5, cursor='hand2').pack(pady=15)

# Price Label
price_label = Label(overlay, text='\ud83d\udcb0 Predicted Price: Rs. 0',
                    font=('Segoe UI', 16, 'bold'), bg='white', fg='#1a1a1a', pady=10)
price_label.pack()

root.mainloop()
