# 🛡️ Python Stay-Awake Script

A lightweight, automated utility to prevent system sleep and status idling. This script simulates system activity to bypass "Modern Standby" and includes a customizable auto-shutdown feature.

## ✨ Features
*   **Fully Customizable:** Easily adjust the shutdown time, the activity interval, and the specific key used.
*   **Smart Shutdown:** Automatically stops execution at your designated hour (e.g., end of shift).
*   **Invisible Interaction:** Uses virtual keys (like `F15`) to stay active without interrupting your typing or clicking.
*   **Clean UI:** Provides real-time status updates in the terminal with timestamps.

## ⚙️ Configuration
You can customize the script's behavior by changing the variables in the header section:


| Variable | Description | Default |
| :--- | :--- | :--- |
| `SHIFT_END_HOUR` | **End Time:** The hour (0-23) the script stops. | `6` (6:00 AM) |
| `INTERVAL_SECONDS` | **Frequency:** Seconds between each "stay-awake" action. | `240` (4 mins) |
| `AWAKE_KEY` | **The Key:** The simulated keypress sent to Windows. | `'f15'` |

## 🚀 Getting Started

### 1. Prerequisites
Ensure you have Python installed, then install the required library:
```bash
pip install pyautogui
