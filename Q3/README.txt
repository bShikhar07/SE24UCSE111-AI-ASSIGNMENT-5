

# KNOWLEDGE GRAPH PROJECT

## Project Overview

This project demonstrates a simple Knowledge Graph using Python.

It uses:

* NetworkX → for graph creation
* Matplotlib → for graph visualization

The program creates entities and relationships and displays them as a graph.

==================================================
WHAT YOU NEED TO DOWNLOAD
=========================

1. Install Python 3

---

Check if Python is already installed:

```
python3 --version
```

If Python is not installed:

Ubuntu/Debian:
sudo apt update
sudo apt install python3 python3-pip python3-venv python3-tk -y

Windows:
Download Python from:
https://www.python.org/downloads/

IMPORTANT:
During Windows installation:
[✔] Check "Add Python to PATH"

==================================================

2. Required Python Libraries

---

This project requires:

* networkx
* matplotlib

They will be installed using pip.

==================================================
RECOMMENDED SETUP (VIRTUAL ENVIRONMENT)
=======================================

## STEP 1: Create Project Folder

```
mkdir knowledge_graph_project
cd knowledge_graph_project
```

==================================================

## STEP 2: Create Virtual Environment

```
python3 -m venv venv
```

==================================================

## STEP 3: Activate Virtual Environment

Linux/Mac:
```
source venv/bin/activate
```
Windows CMD:
```
venv\Scripts\activate
```
Windows PowerShell:
```
.\venv\Scripts\Activate.ps1
```
After activation, your terminal should show:
```
(venv)
```

==================================================

## STEP 4: Install Required Libraries
```
pip install networkx matplotlib
```
==================================================

## STEP 5: Create Python File
Create a file named:
```
kg_demo.py
```
Paste the Knowledge Graph Python code into this file.
==================================================

## STEP 6: Run the Program
```
python kg_demo.py
```
OR
```
python3 kg_demo.py
```
==================================================

# IF GRAPH WINDOW DOES NOT OPEN
Install tkinter:
Ubuntu/Debian:
```
sudo apt install python3-tk -y
```
Windows:
tkinter usually comes preinstalled with Python.
==================================================

# DEACTIVATE VIRTUAL ENVIRONMENT

When finished:

```
deactivate
```

==================================================

# FULL INSTALLATION COMMANDS (UBUNTU/DEBIAN)

```
sudo apt update
sudo apt install python3 python3-pip python3-venv python3-tk -y

mkdir knowledge_graph_project
cd knowledge_graph_project

python3 -m venv venv

source venv/bin/activate

pip install networkx matplotlib

python kg_demo.py
```

==================================================

# PROJECT STRUCTURE

knowledge_graph_project/
│
├── venv/
├── kg_demo.py
└── README.txt

==================================================

# TROUBLESHOOTING

1. "externally-managed-environment" Error

---

Use a virtual environment as shown above.

2. "pip command not found"

---

Install pip:

```
sudo apt install python3-pip -y
```

## 3. "No module named networkx"

Reinstall required libraries:

```
pip install networkx matplotlib
```

## 4. Graph window not appearing

Install tkinter:

```
sudo apt install python3-tk -y
```

==================================================


