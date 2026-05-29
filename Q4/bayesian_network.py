# Bayesian Network Example using pgmpy

from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

# ---------------------------------------------------
# STEP 1: Define the Bayesian Network Structure
# ---------------------------------------------------

model = DiscreteBayesianNetwork([
    ('Difficulty', 'Grade'),
    ('Intelligence', 'Grade'),
    ('Intelligence', 'SAT'),
    ('Grade', 'Letter')
])

print("Bayesian Network Structure:")
print(model.edges())

# ---------------------------------------------------
# STEP 2: Define Conditional Probability Tables (CPDs)
# ---------------------------------------------------

# Difficulty: Easy(0), Hard(1)
cpd_difficulty = TabularCPD(
    variable='Difficulty',
    variable_card=2,
    values=[[0.6], [0.4]]
)

# Intelligence: Low(0), High(1)
cpd_intelligence = TabularCPD(
    variable='Intelligence',
    variable_card=2,
    values=[[0.7], [0.3]]
)

# Grade: A(0), B(1), C(2)
cpd_grade = TabularCPD(
    variable='Grade',
    variable_card=3,
    values=[
        [0.3, 0.05, 0.9, 0.5],
        [0.4, 0.25, 0.08, 0.3],
        [0.3, 0.7, 0.02, 0.2]
    ],
    evidence=['Difficulty', 'Intelligence'],
    evidence_card=[2, 2]
)

# SAT: Low(0), High(1)
cpd_sat = TabularCPD(
    variable='SAT',
    variable_card=2,
    values=[
        [0.95, 0.2],
        [0.05, 0.8]
    ],
    evidence=['Intelligence'],
    evidence_card=[2]
)

# Letter: Weak(0), Strong(1)
cpd_letter = TabularCPD(
    variable='Letter',
    variable_card=2,
    values=[
        [0.1, 0.4, 0.99],
        [0.9, 0.6, 0.01]
    ],
    evidence=['Grade'],
    evidence_card=[3]
)

# ---------------------------------------------------
# STEP 3: Add CPDs to the Model
# ---------------------------------------------------

model.add_cpds(
    cpd_difficulty,
    cpd_intelligence,
    cpd_grade,
    cpd_sat,
    cpd_letter
)

# ---------------------------------------------------
# STEP 4: Validate the Model
# ---------------------------------------------------

print("\nChecking model validity...")
print(model.check_model())

# ---------------------------------------------------
# STEP 5: Perform Inference
# ---------------------------------------------------

inference = VariableElimination(model)

# Query 1: Probability distribution of Grade
print("\nProbability Distribution of Grade:")
result1 = inference.query(variables=['Grade'])
print(result1)

# Query 2: Probability of Intelligence given SAT = High
print("\nProbability of Intelligence given SAT=High:")
result2 = inference.query(
    variables=['Intelligence'],
    evidence={'SAT': 1}
)
print(result2)

# Query 3: Probability of Letter given Grade = A
print("\nProbability of Letter given Grade=A:")
result3 = inference.query(
    variables=['Letter'],
    evidence={'Grade': 0}
)
print(result3)

# ---------------------------------------------------
# STEP 6: Predictive Inference Example
# ---------------------------------------------------

print("\nPredicting Grade for:")
print("Difficulty = Hard")
print("Intelligence = High")

prediction = inference.query(
    variables=['Grade'],
    evidence={
        'Difficulty': 1,
        'Intelligence': 1
    }
)

print(prediction)
