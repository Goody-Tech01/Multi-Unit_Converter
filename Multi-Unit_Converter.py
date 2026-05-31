from customtkinter import  *
import requests
from tkinter import messagebox

units= {
    "Length": {"Kilometer": 1000,"Meter": 1,"Centimeter": 0.01,"Millimeter": 0.001,"Mile": 1609.344,
        "Yard": 0.9144,"Foot": 0.3048,"Inch": 0.0254,"Nautical Mile": 1852,},

    "Weight": {"Kilogram": 1000,"Gram": 1,"Milligram": 0.001,"Pound": 453.592,"Ounce": 28.3495,
        "Ton (metric)": 1_000_000,"Stone": 6350.29,},

    "Temperature": {"Celsius": None,"Fahrenheit": None,"Kelvin": None,},

    "Volume": {"Liter": 1,"Milliliter": 0.001,"Cubic Meter": 1000,"Gallon (US)": 3.78541,"Quart (US)": 0.946353,
        "Pint (US)": 0.473176,"Cup (US)": 0.236588,"Fluid Ounce (US)": 0.0295735,"Cubic Inch": 0.0163871,"Cubic Foot": 28.3168,},

    "Area": {"Square Meter": 1,"Square Kilometer": 1_000_000,"Square Centimeter": 0.0001,"Square Mile": 2_589_988.11,
        "Square Yard": 0.836127,"Square Foot": 0.0929030,"Square Inch": 0.00064516,"Hectare": 10_000,"Acre": 4046.86,},

   "Speed": {"Meter/Second": 1,"Kilometer/Hour": 1 / 3.6,"Mile/Hour": 0.44704,"Knot": 0.514444,"Foot/Second": 0.3048,},

    "Time": {"Second": 1,"Millisecond": 0.001,"Microsecond": 1e-6,"Minute": 60,"Hour": 3600,"Day": 86400,"Week": 604800,
        "Month (avg)": 2_629_800,"Year": 31_557_600,},

    "Pressure": {"Pascal": 1,"Kilopascal": 1000,"Megapascal": 1_000_000,"Bar": 100_000,"Atmosphere": 101_325,"PSI": 6894.76,
        "Torr": 133.322,"mmHg": 133.322,},

    "Energy": {"Joule": 1,"Kilojoule": 1000,"Megajoule": 1_000_000,"Calorie": 4.184,"Kilocalorie": 4184,"Watt-Hour": 3600,
        "Kilowatt-Hour": 3_600_000,"Electronvolt": 1.602176634e-19,"BTU": 1055.06,},

    "Currency": {"USD (US Dollar)": 1,"EUR (Euro)": 1.08,"GBP (British Pound)": 1.27,"NGN (Nigerian Naira)": 0.00065,
        "JPY (Japanese Yen)": 0.0067,"CAD (Canadian Dollar)": 0.74,"AUD (Australian Dollar)": 0.65,
        "CNY (Chinese Yuan)": 0.14,"INR (Indian Rupee)": 0.012,"GHS (Ghanaian Cedi)": 0.068,},}

def fetch_live_rates():
    try:
        url = "https://v6.exchangerate-api.com/v6/YOUR_API_KEY/latest/USD"
        response = requests.get(url)
        data = response.json()
        rates = data["conversion_rates"]

        for currency_key in units["Currency"]:
            code = currency_key.split()[0]
            if code in rates:
                units["Currency"][currency_key] = 1 / rates[code]
    except:
        pass



def convert_temperature(value, from_unit, to_unit):

    if from_unit == "Celsius":
        celsius = value
    elif from_unit == "Fahrenheit":
        celsius = (value - 32) * 5 / 9
    elif from_unit == "Kelvin":
        celsius = value - 273.15

    if to_unit == "Celsius":
        return celsius
    elif to_unit == "Fahrenheit":
        return (celsius * 9 / 5) + 32
    elif to_unit == "Kelvin":
        return celsius + 273.15


def do_convert(value, from_unit, to_unit, category):
    if category == "Temperature":
        return convert_temperature(value, from_unit, to_unit)

    units_map = units[category]
    result = value * units_map[from_unit] / units_map[to_unit]
    return result

root=CTk()
root.geometry("900x600")
root.title("Unit Converter")
root.resizable(True,True)

current_category = StringVar(value="Length")

CTkLabel(root,text="Unit Converter",font=("Verdana",30,"bold"),text_color="white").place(x=550,y=25)
CTkLabel(root,text="Convert between different units.",font=("Verdana",18),text_color="white").place(x=521,y=60)


convert_frame= CTkFrame(root,fg_color="#7c3aed",width=800,height=400,corner_radius=15)
convert_frame.place(relx=0.59,rely=0.53,anchor="center")

ft_frame= CTkFrame(convert_frame,fg_color="#4c1d95",width=780,height=250,corner_radius=15)
ft_frame.place(relx=0.01,rely=0.05)
CTkLabel(ft_frame,text="FROM",font=("Verdana",15,),text_color="white").place(x=10,y=10)
CTkLabel(ft_frame,text="UNIT",font=("Verdana",15,),text_color="white").place(x=500,y=10)
CTkLabel(ft_frame,text="TO",font=("Verdana",15,),text_color="white").place(x=10,y=150)
CTkLabel(ft_frame,text="UNIT",font=("Verdana",15,),text_color="white").place(x=500,y=150)

from_entry = CTkEntry(ft_frame, width=400, font=("Verdana", 16),fg_color="white",text_color="black",
                      placeholder_text="Enter value:")
from_entry.place(x=60, y=10)

from_unit_dropdown = CTkOptionMenu(ft_frame, width=200, font=("Verdana", 13),
                              fg_color="white",text_color="black",button_color="#6d28d9", button_hover_color="#5b21b6")
from_unit_dropdown.place(x=560, y=8)


to_entry = CTkEntry(ft_frame, width=400, font=("Verdana", 16))
to_entry.place(x=60, y=150)

to_unit_dropdown = CTkOptionMenu(ft_frame, width=200, font=("Verdana", 13),fg_color="#7c3aed",
                                 button_color="#6d28d9", button_hover_color="#5b21b6")
to_unit_dropdown.place(x=560, y=148)

convert_btn = CTkButton(ft_frame, text="Convert ⇒", font=("Verdana", 15, "bold"),fg_color="#5b21b6",
                        hover_color="#6d28d9", width=180, height=36,command=lambda: run_conversion())
convert_btn.place(relx=0.5, rely=0.85, anchor="center")


result_frame= CTkFrame(convert_frame,fg_color="#4c1d95",width=780,height=100,corner_radius=15)
result_frame.place(relx=0.01,rely=0.70)

CTkLabel(result_frame,text="RESULT",font=("Verdana",15,),text_color="white").place(x=10,y=10)

result_label = CTkLabel(result_frame, text="—", font=("Verdana", 20, "bold"), text_color="#c4b5fd")
result_label.place(relx=0.5, rely=0.6, anchor="center")





cat_frame = CTkFrame(root, fg_color="#4c1d95", width=200, height=400, corner_radius=15)
cat_frame.place(relx=0.18, rely=0.53, anchor="center")
CTkLabel(cat_frame, text="SELECT CATEGORY", font=("Verdana", 18), text_color="white").place(x=10, y=10)

button_data = [
    ("📏 Length", "Length", 0.10),
    ("⚖️ Weight", "Weight", 0.19),
    ("🌡 Temperature", "Temperature", 0.28),
    ("🧪 Volume", "Volume", 0.37),
    ("⬜ Area", "Area", 0.46),
    ("🚀 Speed", "Speed", 0.55),
    ("⏰ Time", "Time", 0.64),
    ("🎈 Pressure", "Pressure", 0.73),
    ("⚡ Energy", "Energy", 0.82),
    ("💱 Currency", "Currency", 0.91),
]

category_buttons = {}

def select_category(category):
    current_category.set(category)

    if category == "Currency":
        fetch_live_rates()

    for cate, btn in category_buttons.items():
        btn.configure(fg_color="#4c1d95")

    category_buttons[category].configure(fg_color="#7c3aed")

    unit_list = list(units[category].keys())
    from_unit_dropdown.configure(values=unit_list)
    to_unit_dropdown.configure(values=unit_list)
    from_unit_dropdown.set(unit_list[0])
    to_unit_dropdown.set(unit_list[1] if len(unit_list) > 1 else unit_list[0])


    to_entry.configure(state="normal")
    to_entry.delete(0, "end")
    to_entry.configure(state="readonly")
    result_label.configure(text="—")


for label, category, rely in button_data:
    btn = CTkButton(cat_frame, text=label, font=("Verdana", 16),fg_color="#4c1d95", hover_color="#7c3aed",
        anchor="w", width=180,command=lambda c=category: select_category(c))
    btn.place(relx=0.001, rely=rely)
    category_buttons[category] = btn

def run_conversion():
    ran= from_entry.get().strip()
    if not ran:
        messagebox.showwarning("Missing Input", "Please enter a value to convert.")
        return

    try:
        value = float(ran)
    except ValueError:
        messagebox.showerror("Invalid Input", f'"{ran}" is not a valid number.')
        return

    category = current_category.get()
    from_unit = from_unit_dropdown.get()
    to_unit = to_unit_dropdown.get()

    if from_unit == to_unit:
        result = value
    else:
        result = do_convert(value, from_unit, to_unit, category)

    if abs(result) >= 1e9 or (abs(result) < 1e-4 and result != 0):
        formatted = f"{result:.6e}"
    elif result == int(result):
        formatted = f"{int(result):,}"
    else:
        formatted = f"{result:,.6f}".rstrip("0").rstrip(".")

    to_entry.configure(state="normal")
    to_entry.delete(0, "end")
    to_entry.insert(0, formatted)
    to_entry.configure(state="readonly")

    result_label.configure(
        text=f"{ran} {from_unit}  =  {formatted} {to_unit}")


select_category("Length")

root.mainloop()

