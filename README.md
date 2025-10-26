# Powershell-Script-Launcher
A python tool that launches powershell scripts. It can be used for various administration tasks ran from powershell scripts and is built to verify Administrator privileges

This is a templated Program. Check the Supertool Repository for an example of a functional version (Organizational data has been removed and will need updated in the python and 
powershell scripts used in the example program). 

Instructions on configuration can be found in the comments of the Launcher.py script. 

# GUI PowerShell Application

This project is a graphical user interface (GUI) application that allows users to execute PowerShell scripts with the click of a button. The application is built using Python and a GUI framework, providing an easy-to-use interface for running scripts.

## Project Structure

```
gui-powershell-app
├── src
│   ├── main.py               # Entry point of the application
│   ├── scripts
│   │   └── example_script.ps1 # PowerShell script to be executed
│   └── ui
│       └── main_window.ui     # UI layout and design
├── requirements.txt           # Project dependencies
└── README.md                  # Project documentation
```

## Requirements

To run this application, you need to have the following dependencies installed:

- Python 3.x
- PyQt5 or Tkinter (depending on the chosen framework)

You can install the required packages using pip:

```
pip install -r requirements.txt
```

## Running the Application

1. Clone the repository or download the project files.
2. Navigate to the project directory.
3. Run the main application script:

```
python src/main.py
```

4. The GUI will open, and you can click the buttons to execute the corresponding PowerShell scripts.

## Packaging a Portable EXE

1. Make sure that the Scripts Folder exists in the same directory as the Python Script
2. Make sure that the Requirements.txt file exists in the same directory as the Python Script
3. Install PyInstaller and run it against the Python Script
4. Find the Scripts folder within the Dist folder and add all of the powershell scripts you defined in the Python Script
5. After packaging the Script, run the .exe file to launch the program.

Note: Documentation on using PyInstaller can be found here: [PyInstaller](https://pyinstaller.org/en/stable/)

## Contributing

Feel free to submit issues or pull requests if you have suggestions or improvements for the project.
