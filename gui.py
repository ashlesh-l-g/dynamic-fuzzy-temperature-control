import tkinter as tk
from tkinter import messagebox
from fuzzySystem import get_ac_temperature, plot_graph

# Create main window
root = tk.Tk()
root.title("Fuzzy Temperature Control")
root.geometry("500x600")

def create_label_entry(parent, text):
    tk.Label(parent, text=text).pack()
    entry = tk.Entry(parent)
    entry.pack()
    return entry

# Create input fields
temp_entries = [create_label_entry(root, f"Temperature {i+1} (°C):") for i in range(3)]
hum_entries = [create_label_entry(root, f"Humidity {i+1} (%):") for i in range(3)]
people_entry = create_label_entry(root, "Number of People:")
target_temp_entry = create_label_entry(root, "Required Room Temperature (°C):")

# Function to run fuzzy system
def run_fuzzy_system():
    try:
        t_values = [float(entry.get()) for entry in temp_entries]
        h_values = [float(entry.get()) for entry in hum_entries]
        num_people = int(people_entry.get())
        t_target = float(target_temp_entry.get())

        # Get AC temperature and fuzzy output
        ac_temp, ac_output = get_ac_temperature(t_values, h_values, num_people, t_target)

        # Show AC temperature output in GUI
        messagebox.showinfo("AC Temperature Setting", f"Set AC to: {ac_temp:.2f}°C")

        # Print the inputs and output in terminal
        print("\n📊 Input Summary:")
        print(f"Temperatures: {t_values}")
        print(f"Humidity Levels: {h_values}")
        print(f"Number of People: {num_people}")
        print(f"Required Room Temperature: {t_target}°C")
        print(f"\n🌡️ Fuzzy Output Temperature: {ac_output:.2f}°C")
        print(f"🎯 Final Recommended AC Setting: {ac_temp:.2f}°C\n")

        # Display graph in the GUI
        plot_graph(root, ac_output)

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numeric values.")


# Run button
tk.Button(root, text="Run", command=run_fuzzy_system).pack(pady=20)

# Start GUI loop
root.mainloop()
