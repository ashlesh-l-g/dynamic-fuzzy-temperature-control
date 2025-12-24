from fuzzySystem import get_ac_temperature

# Example Inputs for Simulation
t_values = [30, 31, 29]  # Three temperature inputs
h_values = [50, 55, 52]  # Three humidity inputs
num_people = 5
t_target = 24  # Target Room Temperature

# Get AC temperature and display the graph
ac_temp, ac_output = get_ac_temperature(t_values, h_values, num_people, t_target, show_plot=True)

# Print the AC setting
print(f"Recommended AC Temperature: {ac_temp:.2f}°C")
