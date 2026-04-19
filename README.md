DevOps Python Assignment

---

Overview

This repository contains solutions to key **DevOps-focused Python problems** designed to demonstrate skills in:

* Q1. Security (Password validation)
* Q2. System Monitoring (CPU usage tracking)
* Q3. Configuration Management (Parsing + API)

These solutions follow best practices including:

* Clean and modular code
* Proper exception handling
* Real-world DevOps use cases

---

Implemented Solutions

Q1: Password Strength Checker

Validates a password based on:

* Minimum 8 characters
* Uppercase & lowercase letters
* At least one digit
* At least one special character

Run

```
python Q1-Devops_Password_Strength_Checker.py
```

---

Q2: CPU Monitoring Script

* Continuously monitors CPU usage
* Alerts when usage exceeds threshold (default: 80%)
* Runs until interrupted

Install Dependency

```
pip install psutil
```

Run

```
python Q2-Devops_CPU_Monitoring_Script.py
```

---

Q3: Configuration Parser + API

* Reads `.ini` configuration file
* Converts to structured dictionary
* Saves data as JSON
* Exposes a **GET API endpoint**

Install Dependency

```
pip install flask
```
Run

```
python Q3-Devops_Configuration_File_Parser-JSON_Storage-API.py
```

API Endpoint

```
http://127.0.0.1:5000/config
```

---

Key Features

* Clean, readable, and modular Python code
* Robust error handling
* Real-world DevOps scenarios
* API integration using Flask
* JSON data storage

---

Technologies Used

* Python 3.11.5
* psutil
* Flask
* configparser
* JSON

---

Learning Outcomes

* Understanding DevOps automation using Python
* Monitoring system performance
* Managing configurations programmatically
* Building simple APIs

---

Author

A.R.Vishnu Kumar

---

