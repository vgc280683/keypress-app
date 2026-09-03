# Key Press App

This project simulates pressing the F16 key every minute (to avoid idle/"away" status in apps like Teams/Slack) and maintains a counter of how many times it has been pressed. It also includes a graphical user interface (GUI) to display the counter.

F13-F24 have no default Windows binding, but they can collide with macros from keyboards, tablets, or presentation clickers that use that range. If you notice unexpected side effects, change `ACTIVITY_KEY` in `src/keypress.py` to another key in that range (e.g. `Key.f24`).

## Features

- Simulates pressing the F16 key every minute.
- Maintains a counter for the number of key presses.
- Displays the counter in a simple GUI.

## Requirements

- Python 3.x
- `pynput` for keyboard control
- `tkinter` for the GUI (usually included with Python installations)

## Installation

1. Clone the repository or download the source code.
2. Navigate to the project directory.
3. Install the required dependencies using pip:

   ```
   pip install -r requirements.txt
   ```

## Running the Application

To run the application, execute the following command:

```
python src/keypress.py
```

The application will start simulating the F16 key presses and display the count in a GUI window.

## License

This project is licensed under the MIT License. See the LICENSE file for details.