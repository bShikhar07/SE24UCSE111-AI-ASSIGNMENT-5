README.txt

PROJECT TITLE:
Bayesian Network Implementation using Python and pgmpy

------------------------------------------------------------
PROJECT DESCRIPTION
------------------------------------------------------------

This project demonstrates:

1. Bayesian Network Modelling
2. Problem Representation using Probabilistic Graphs
3. Inferencing using Bayesian Networks
4. Conditional Probability Tables (CPDs)
5. Predictive Analysis using pgmpy library

The example used is a Student Performance Prediction System.

------------------------------------------------------------
SYSTEM REQUIREMENTS
------------------------------------------------------------

Operating System:
- Ubuntu/Linux
- Windows
- macOS

Software Required:
- Python 3.10 or above
- pip package manager
- Internet connection (for first-time installation)

------------------------------------------------------------
STEP 1: CHECK PYTHON INSTALLATION
------------------------------------------------------------

Open terminal and type:

python3 --version

If Python is installed, output will look like:

Python 3.x.x

------------------------------------------------------------
IF PYTHON IS NOT INSTALLED
------------------------------------------------------------

Ubuntu/Linux:

sudo apt update
sudo apt install python3 python3-pip python3-venv -y

Windows:
1. Download Python from:
   https://www.python.org/downloads/

2. During installation:
   Check "Add Python to PATH"

3. Verify installation:
   python --version

------------------------------------------------------------
STEP 2: CREATE PROJECT FOLDER
------------------------------------------------------------

mkdir BayesianNetwork
cd BayesianNetwork

------------------------------------------------------------
STEP 3: CREATE VIRTUAL ENVIRONMENT
------------------------------------------------------------

Ubuntu/Linux/macOS:

python3 -m venv bayes_env

Windows:

python -m venv bayes_env

------------------------------------------------------------
STEP 4: ACTIVATE VIRTUAL ENVIRONMENT
------------------------------------------------------------

Ubuntu/Linux/macOS:

source bayes_env/bin/activate

Windows:

bayes_env\Scripts\activate

After activation terminal should show:

(bayes_env)

------------------------------------------------------------
IF VENV MODULE IS NOT AVAILABLE
------------------------------------------------------------

Ubuntu/Linux:

sudo apt install python3-venv -y

------------------------------------------------------------
STEP 5: INSTALL REQUIRED LIBRARY
------------------------------------------------------------

Install pgmpy:

pip install pgmpy

------------------------------------------------------------
IF pip INSTALL FAILS
------------------------------------------------------------

Try upgrading pip:

pip install --upgrade pip

Then reinstall:

pip install pgmpy

------------------------------------------------------------
IF "externally-managed-environment" ERROR OCCURS
------------------------------------------------------------

This happens in newer Ubuntu versions.

Use virtual environment properly:

python3 -m venv bayes_env
source bayes_env/bin/activate
pip install pgmpy

DO NOT use:

pip install pgmpy --break-system-packages

unless absolutely necessary.

------------------------------------------------------------
STEP 6: CREATE PYTHON FILE
------------------------------------------------------------

Create file:

nano bayesian_network.py

Paste the Python code into the file.

Save file:
CTRL + O
Press ENTER
CTRL + X

------------------------------------------------------------
STEP 7: RUN THE PROGRAM
------------------------------------------------------------

Ubuntu/Linux/macOS:

python3 bayesian_network.py

Windows:

python bayesian_network.py

------------------------------------------------------------
EXPECTED OUTPUT
------------------------------------------------------------

The program will display:

1. Bayesian Network structure
2. Model validation result
3. Probability distributions
4. Inference results
5. Predictive reasoning output

------------------------------------------------------------
COMMON ERRORS AND FIXES
------------------------------------------------------------

ERROR:
ModuleNotFoundError: No module named 'pgmpy'

SOLUTION:
Activate virtual environment and install pgmpy again.

------------------------------------------------------------

ERROR:
python3: command not found

SOLUTION:
Install Python:

sudo apt install python3 -y

------------------------------------------------------------

ERROR:
pip: command not found

SOLUTION:
Install pip:

sudo apt install python3-pip -y

------------------------------------------------------------

ERROR:
Permission denied

SOLUTION:
Use proper permissions or virtual environment.

------------------------------------------------------------
DEACTIVATE VIRTUAL ENVIRONMENT
------------------------------------------------------------

After completion:

deactivate

------------------------------------------------------------
PROJECT FILES
------------------------------------------------------------

1. README.txt
2. bayesian_network.py

------------------------------------------------------------
LIBRARIES USED
------------------------------------------------------------

1. pgmpy
2. numpy
3. networkx
4. scipy

------------------------------------------------------------
APPLICATIONS OF BAYESIAN NETWORKS
------------------------------------------------------------

1. Medical Diagnosis
2. Weather Prediction
3. Fraud Detection
4. Artificial Intelligence
5. Robotics
6. Recommendation Systems
7. Risk Analysis

------------------------------------------------------------
END OF README
------------------------------------------------------------
