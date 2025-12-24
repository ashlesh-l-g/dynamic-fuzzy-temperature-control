
import numpy as np
import skfuzzy as fuzz
import skfuzzy.control as ctrl

# Define fuzzy input variables
temperature = ctrl.Antecedent(np.arange(15, 36, 1), 'temperature')
humidity = ctrl.Antecedent(np.arange(20, 81, 1), 'humidity')
people = ctrl.Antecedent(np.arange(1, 21, 1), 'people')

# Define fuzzy output variable
ac_control = ctrl.Consequent(np.arange(0, 101, 1), 'ac_control')

# Membership functions for temperature
temperature['low'] = fuzz.trimf(temperature.universe, [15, 15, 25])
temperature['medium'] = fuzz.trimf(temperature.universe, [20, 25, 30])
temperature['high'] = fuzz.trimf(temperature.universe, [25, 35, 35])

# Membership functions for humidity
humidity['low'] = fuzz.trimf(humidity.universe, [20, 20, 50])
humidity['medium'] = fuzz.trimf(humidity.universe, [30, 50, 70])
humidity['high'] = fuzz.trimf(humidity.universe, [50, 80, 80])

# Membership functions for people
people['few'] = fuzz.trimf(people.universe, [1, 1, 10])
people['moderate'] = fuzz.trimf(people.universe, [5, 10, 15])
people['many'] = fuzz.trimf(people.universe, [10, 20, 20])

# Membership functions for AC control
ac_control['low'] = fuzz.trimf(ac_control.universe, [0, 0, 50])
ac_control['medium'] = fuzz.trimf(ac_control.universe, [25, 50, 75])
ac_control['high'] = fuzz.trimf(ac_control.universe, [50, 100, 100])
