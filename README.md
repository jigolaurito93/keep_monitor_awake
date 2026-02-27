# 🛡️ Python Stay-Awake Script

A lightweight, automated utility to prevent system sleep and status idling. This script simulates high-level system activity to bypass "Modern Standby" and automatically shuts down at a designated time.

## ✨ Features
*   **Smart Shutdown:** Automatically stops execution at a specific hour (e.g., 6:00 AM).
*   **Invisible Interaction:** Uses the `F15` virtual key to stay active without interrupting your workflow or typing.
*   **Clean UI:** Provides real-time status updates in the terminal with timestamps.
*   **Fail-Safe:** Supports standard `Ctrl+C` termination and PyAutoGUI's "corner-of-screen" fail-safe.

## 🚀 Getting Started

### 1. Prerequisites
Ensure you have Python installed. You will also need the `pyautogui` library:
```bash
pip install pyautogui
