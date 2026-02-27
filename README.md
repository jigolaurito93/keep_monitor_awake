# 🛡️ Python Stay-Awake Utility

A customizable Python script designed to prevent system sleep and status idling. 

## 💡 The Problem
Many corporate or managed computers have restricted power settings that do not allow users to set "Sleep Mode" to "Never." On these systems, the computer may force a sleep or lock state every 5 minutes of inactivity, disrupting long-running tasks or status indicators.

## 🚀 The Solution
This script uses the `pyautogui` library to programmatically simulate activity. By "pressing" an invisible key at regular intervals, it tricks the operating system into thinking a user is active, effectively bypassing restricted sleep timers.

---

## 🛠️ Setup Instructions (Quick Start)

### 1. Install Python
Download and install Python from [python.org](https://www.python.org). 
*   **Important:** Check the box **"Add Python to PATH"** during installation.

### 2. Install Requirements
Open your **Terminal** (Command Prompt or PowerShell) and run:
```bash
pip install pyautogui
```

### 3. Run the Script
Save your code as **stay_awake.py** and run it from your terminal:
```bash
python stay_awake.py
```
Use code with caution.

### ✨ Features & Customization
You can easily modify the variables at the top of the script to fit your needs:
*   SHIFT_END_HOUR: Automatically stops the script at a specific hour (e.g., 6 for 6:00 AM) so your PC can finally sleep when you're done.
*   INTERVAL_SECONDS: Set the frequency of activity. To beat a 5-minute sleep timer, the default 240 seconds (4 minutes) is recommended.
*   AWAKE_KEY: Defaults to 'f15', a "ghost" key that prevents sleep without typing actual characters into your work.

### ⚠️ Important Considerations
Admin Rights: If your system still sleeps, try Running your Terminal as Administrator.
Manual Exit: Press Ctrl + C in the terminal at any time to stop the script.
Created to regain control over restricted system power settings.
