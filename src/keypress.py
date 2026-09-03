from threading import Thread
import time
from pynput.keyboard import Controller, Key
import tkinter as tk

# Tecla usada para simular actividad. F13-F24 no tienen binding nativo en Windows,
# pero pueden chocar con macros de teclado/tablet/clickers de presentacion que
# usen ese rango. Si F16 da problemas, prueba con Key.f24.
ACTIVITY_KEY = Key.f16

def press_key_every_minute_with_counter():
    global counter
    keyboard = Controller()
    while True:
        keyboard.press(ACTIVITY_KEY)
        keyboard.release(ACTIVITY_KEY)
        counter += 1
        print(f"{ACTIVITY_KEY} pressed {counter} times")
        time.sleep(60)

def show_counter():
    root = tk.Tk()
    root.title("Key Press Counter")
    counter_label = tk.Label(root, text="Key Pressed: 0", font=("Helvetica", 16))
    counter_label.pack(pady=20)

    def update_counter():
        counter_label.config(text=f"Key Pressed: {counter}")
        root.after(1000, update_counter)

    update_counter()
    root.mainloop()

if __name__ == "__main__":
    counter = 0
    Thread(target=show_counter, daemon=True).start()
    press_key_every_minute_with_counter()
