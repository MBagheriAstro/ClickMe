import pyautogui
import time
import sys
from datetime import datetime

def safe_input(prompt):
    """
    Safe input function that handles stdin issues in executables.
    """
    try:
        return input(prompt)
    except (RuntimeError, EOFError):
        # Fallback for executable environments
        print(prompt, end='', flush=True)
        import msvcrt
        result = ""
        while True:
            char = msvcrt.getch().decode('utf-8', errors='ignore')
            if char == '\r' or char == '\n':
                print()
                break
            elif char == '\b':  # Backspace
                if result:
                    result = result[:-1]
                    print('\b \b', end='', flush=True)
            else:
                result += char
                print(char, end='', flush=True)
        return result

def auto_clicker(x, y, interval=10):
    """
    Automatically clicks on the specified coordinates every interval seconds.
    
    Args:
        x (int): X coordinate to click
        y (int): Y coordinate to click
        interval (int): Time interval between clicks in seconds (default: 10)
    """
    print(f"Auto-clicker started!")
    print(f"Clicking at position ({x}, {y}) every {interval} seconds")
    print(f"Press Ctrl+C to stop the program")
    print("-" * 50)
    
    try:
        while True:
            # Get current time for logging
            current_time = datetime.now().strftime("%H:%M:%S")
            
            # Move mouse to position and click
            pyautogui.click(x, y)
            
            print(f"[{current_time}] Clicked at ({x}, {y})")
            
            # Wait for the specified interval
            time.sleep(interval)
            
    except KeyboardInterrupt:
        print("\nAuto-clicker stopped by user.")
        sys.exit(0)
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)

def get_screen_info():
    """Display screen information and help user choose coordinates."""
    screen_width, screen_height = pyautogui.size()
    print(f"Screen resolution: {screen_width}x{screen_height}")
    print(f"Available coordinates: X (0-{screen_width-1}), Y (0-{screen_height-1})")
    print()

def main():
    print("Auto-Clicker to Prevent Sleep")
    print("=" * 30)
    
    # Enable fail-safe (move mouse to corner to stop)
    pyautogui.FAILSAFE = True
    print("Fail-safe enabled: Move mouse to top-left corner to stop the program")
    print()
    
    # Show screen info
    get_screen_info()
    
    # Get user input for coordinates
    try:
        x_input = safe_input("Enter X coordinate: ")
        y_input = safe_input("Enter Y coordinate: ")
        interval_input = safe_input("Enter interval in seconds (default 10): ")
        
        # Convert inputs to integers
        x = int(x_input)
        y = int(y_input)
        interval = int(interval_input) if interval_input.strip() else 10
        
        # Validate coordinates
        screen_width, screen_height = pyautogui.size()
        if x < 0 or x >= screen_width or y < 0 or y >= screen_height:
            print(f"Error: Coordinates ({x}, {y}) are outside screen bounds!")
            print(f"Valid range: X (0-{screen_width-1}), Y (0-{screen_height-1})")
            input("Press Enter to exit...")
            return
        
        if interval < 1:
            print("Error: Interval must be at least 1 second!")
            input("Press Enter to exit...")
            return
            
    except ValueError:
        print("Error: Please enter valid numbers!")
        input("Press Enter to exit...")
        return
    except Exception as e:
        print(f"Error reading input: {e}")
        print("Please run the program again.")
        input("Press Enter to exit...")
        return
    
    print()
    print("Starting in 3 seconds... Move your mouse to the desired position if needed.")
    time.sleep(3)
    
    # Start the auto-clicker
    auto_clicker(x, y, interval)

if __name__ == "__main__":
    main()
