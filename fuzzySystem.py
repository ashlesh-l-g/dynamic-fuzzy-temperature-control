import numpy as np
import skfuzzy as fuzz
import skfuzzy.control as ctrl
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import tkinter as tk

# Define fuzzy variables
temperature = ctrl.Antecedent(np.arange(15, 40, 1), 'temperature')
humidity = ctrl.Antecedent(np.arange(20, 90, 1), 'humidity')
people = ctrl.Antecedent(np.arange(0, 20, 1), 'people')
ac_control = ctrl.Consequent(np.arange(16, 30, 1), 'ac_temperature')

# Membership functions
temperature.automf(3)  # Low, Medium, High
humidity.automf(3)
people.automf(3)
ac_control.automf(3)

# Define fuzzy rules
rules = [
    ctrl.Rule(temperature['poor'] | humidity['poor'] | people['poor'], ac_control['poor']),
    ctrl.Rule(temperature['average'] & humidity['average'] & people['average'], ac_control['average']),
    ctrl.Rule(temperature['good'] & humidity['good'] & people['good'], ac_control['good']),
]

# Control System
ac_control_system = ctrl.ControlSystem(rules)
ac_simulation = ctrl.ControlSystemSimulation(ac_control_system)

# Function to calculate AC temperature setting
def get_ac_temperature(t_list, h_list, num_people, t_target):
    t_current = sum(t_list) / len(t_list)  # Average temperature
    h_current = sum(h_list) / len(h_list)  # Average humidity

    ac_simulation.input['temperature'] = t_current
    ac_simulation.input['humidity'] = h_current
    ac_simulation.input['people'] = num_people
    ac_simulation.compute()

    ac_temp = ac_simulation.output['ac_temperature']
    
    # Ensuring AC setting is below target when cooling is needed
    if t_current > t_target:
        final_ac_setting = max(16, t_target - (0.5 * (t_current - t_target)))  # Min AC temp = 16°C
    else:
        final_ac_setting = min(30, t_target + (0.5 * (t_target - t_current)))  # Max AC temp = 30°C

    return final_ac_setting, ac_temp



# Function to plot the original fuzzy output graph
def plot_original_graph(ac_output):
    plt.figure(figsize=(6, 4))
    plt.plot(ac_control.universe, fuzz.trimf(ac_control.universe, [16, 23, 30]), 'b', label="AC Control")
    plt.axvline(ac_output, color='r', linestyle="--", label=f"Output: {ac_output:.2f}°C")
    plt.xlabel("AC Temperature (°C)")
    plt.ylabel("Membership Value")
    plt.title("Fuzzy AC Control Output (Simulation Mode)")
    plt.legend()
    plt.grid()
    plt.show()

# Function to plot fuzzy output graph inside GUI
def plot_graph(root, ac_output):
    fig, ax = plt.subplots(figsize=(5, 3))
    ax.plot(ac_control.universe, fuzz.trimf(ac_control.universe, [16, 23, 30]), 'b', label="AC Control")
    ax.axvline(ac_output, color='r', linestyle="--", label=f"Output: {ac_output:.2f}°C")
    ax.set_xlabel("AC Temperature (°C)")
    ax.set_ylabel("Membership Value")
    ax.set_title("Fuzzy AC Control Output")
    ax.legend()
    ax.grid()

    # Embed Matplotlib figure into Tkinter window
    canvas = FigureCanvasTkAgg(fig, master=root)
    canvas.draw()
    canvas.get_tk_widget().pack()
