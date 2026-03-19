import tkinter as tk
from tkinter import messagebox
import time
import threading

def show_popup():
    """Displays a message box reminder."""
    # We need to create a hidden root window for messagebox to work properly in a thread
    root = tk.Tk()
    root.withdraw()
    messagebox.showinfo("Time to stretch!", "Please stand up and move around for a bit.")
    root.destroy()

def start_reminder(interval_seconds=1800):
    """Starts the reminder loop."""
    print(f"Reminder script started. Popup will appear every {interval_seconds // 60} minutes.")
    
    while True:
        # Wait for the interval
        time.sleep(interval_seconds)
        
        # Print message to terminal
        print(f"[{time.strftime('%H:%M:%S')}] Time to stretch! Displaying popup...")
        
        # Show the popup in a separate thread so it doesn't block (optional, but cleaner)
        # However, the user asked for simplicity. Let's keep it simple.
        show_popup()
        
        print("Timer restarted.")

if __name__ == "__main__":
    try:
        # 30 minutes = 1800 seconds
        start_reminder(1800)
    except KeyboardInterrupt:
        print("\nReminder script stopped by user. Stay healthy!")
