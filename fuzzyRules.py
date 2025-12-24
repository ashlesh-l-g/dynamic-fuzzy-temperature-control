import skfuzzy.control as ctrl
from fuzzySets import temperature, humidity, people, ac_control

# Define fuzzy rules
rule1 = ctrl.Rule(temperature['high'] & humidity['high'] & people['many'], ac_control['high'])
rule2 = ctrl.Rule(temperature['high'] & humidity['medium'] & people['moderate'], ac_control['high'])
rule3 = ctrl.Rule(temperature['high'] & humidity['low'] & people['few'], ac_control['medium'])

rule4 = ctrl.Rule(temperature['medium'] & humidity['high'] & people['many'], ac_control['medium'])
rule5 = ctrl.Rule(temperature['medium'] & humidity['medium'] & people['moderate'], ac_control['medium'])
rule6 = ctrl.Rule(temperature['medium'] & humidity['low'] & people['few'], ac_control['low'])

rule7 = ctrl.Rule(temperature['low'] & humidity['high'] & people['many'], ac_control['medium'])
rule8 = ctrl.Rule(temperature['low'] & humidity['medium'] & people['moderate'], ac_control['low'])
rule9 = ctrl.Rule(temperature['low'] & humidity['low'] & people['few'], ac_control['low'])

# List of all rules
fuzzy_rules = [rule1, rule2, rule3, rule4, rule5, rule6, rule7, rule8, rule9]
