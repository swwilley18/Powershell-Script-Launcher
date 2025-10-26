"""
This script provides a PyQt5-based GUI application that allows users to execute 
various PowerShell scripts by clicking buttons. Each button corresponds to a 
specific script, and the application uses subprocess to invoke PowerShell with 
the specified script paths.

Customization:
    - Modify the button labels and script paths in the event handlers to match
        your PowerShell scripts.
    - Adjust the access control logic to fit your Active Directory group
        membership requirements.
    - Ensure that the PowerShell execution policy allows running scripts.
    - Add or remove buttons and their corresponding event handlers as needed.
    - Update the AD group names in the PowerShell script for membership checks.
    - Ensure that the scripts are accessible from the machine running this tool.
    - Update the script paths in the event handlers to point to the correct locations.
    - Customize the GUI layout as desired.
    - Relies on a Script Folder containing the PowerShell scripts to be executed and should be 
        located in the same directory as this Python script.
Classes:
    MainWindow(QMainWindow): The main window of the application, containing 
    buttons to trigger PowerShell scripts.
Methods:
    __init__(): Initializes the main window, sets up the layout, and adds buttons 
    for each script.
    run_script_Script1(): Executes PowerShell script 1.
    run_script_Script2(): Executes PowerShell script 2.
    run_script_Script3(): Executes PowerShell script 3.
    run_script_Script4(): Executes PowerShell script 4.
    etc. for each script...
Usage:
    Run this script to launch the GUI. Clicking a button will execute the 
    corresponding PowerShell script. Ensure that the script paths are accessible 
    and that PowerShell is installed on the system.
"""

import sys
import subprocess
import getpass
import ctypes
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QVBoxLayout, QWidget, QMessageBox

class MainWindow(QMainWindow):
    
    def __init__(self):

        super().__init__()
        self.setWindowTitle("SuperTool")
        self.setGeometry(100, 100, 300, 400)


############### Admin AD Group Membership Check ################
        # Determine AD group membership
        # Initialize membership flags
        self.is_admin1 = False
        self.is_admin2 = False
        username = getpass.getuser()

        # Initialize Variable for PowerShell command for getting User's AD group names
        ps_script = """
        Import-Module ActiveDirectory
        $currentUser = $env:USERNAME

        # Replace with actual group names
        $groups = @("{ADMIN_GROUP_NAME1}", "{ADMIN_GROUP_NAME2}")  
        $userGroups = (Get-ADUser $currentUser -Properties MemberOf | Select-Object -ExpandProperty MemberOf) | ForEach-Object {
            ($_ -split ',')[0] -replace '^CN=', ''
        }
        $isAdmin1 = $groups[0] -in $userGroups
        $isAdmin2 = $groups[1] -in $userGroups
        Write-Output "$($isAdmin1),$($isAdmin2)"
        """

        # Run the PowerShell script to check group membership
        try:
            result = subprocess.run([
                "powershell.exe", "-Command", ps_script
            ], capture_output=True, text=True, check=True)
            output = result.stdout.strip().lower()

            # Output will be "true,false", "false,true", etc.
            if "," in output:
                is_admin_str, is_admin2_str = output.split(",")
                self.is_admin1 = is_admin_str == "true"
                self.is_admin2 = is_admin2_str == "true"
            else:
                raise ValueError(f"Unexpected output from group check: {output}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to check group membership:\n{str(e)}")

        layout = QVBoxLayout()

################# Event Handlers for Buttons #################

        # Use this as a template for adding additional buttons to this tool

        # Button 1: {Script Name 1}
        #This command initializes the button and links it to the function that runs the script
        #self.run_script_button_1 = QPushButton("{Button Name 1}")
        #self.run_script_button_1.clicked.connect(self.run_script_1)

        # Button 1: {Script Name 1}
        self.run_script_button_1 = QPushButton("{Button Name 1}")
        self.run_script_button_1.clicked.connect(self.run_script_1)

        # Button 2: {Script Name 2}
        self.run_script_button_2 = QPushButton("{Button Name 2}")
        self.run_script_button_2.clicked.connect(self.run_script_2)

        # Button 3: {Script Name 3}
        self.run_script_button_3 = QPushButton("{Button Name 3}")
        self.run_script_button_3.clicked.connect(self.run_script_3)

        # Button 4: {Script Name 4}
        self.run_script_button_4 = QPushButton("{Button Name 4}")
        self.run_script_button_4.clicked.connect(self.run_script_4)
        
        # Button 5: {Script Name 5}
        self.run_script_button_5 = QPushButton("{Button Name 5}")
        self.run_script_button_5.clicked.connect(self.run_script_5)

        # Button 6: {Script Name 6}
        self.run_script_button_6 = QPushButton("{Button Name 6}")
        self.run_script_button_6.clicked.connect(self.run_script_6)
        
        # Button 7: {Script Name 7}
        self.run_script_button_7 = QPushButton("{Button Name 7}")
        self.run_script_button_7.clicked.connect(self.run_script_7)


##################### Access Control #####################
        # Check if the user is an admin 1 or admin 2 and set flags
        # and show/hide buttons accordingly.
        # If the user is not in the required groups, show an error message and close the app.

        # This Section Controls Button Visibility Based on AD Group Membership
        # Customize this to your specifications
        if self.is_admin1:
            layout.addWidget(self.run_script_button_1)
            layout.addWidget(self.run_script_button_2)
            layout.addWidget(self.run_script_button_3)
            layout.addWidget(self.run_script_button_4)
            layout.addWidget(self.run_script_button_5)
            layout.addWidget(self.run_script_button_6)
            layout.addWidget(self.run_script_button_7)
        elif self.is_admin2:
            layout.addWidget(self.run_script_button_1)
            layout.addWidget(self.run_script_button_3)
            layout.addWidget(self.run_script_button_4)
            layout.addWidget(self.run_script_button_6)
        else:
            # If the user is not in either admin group, show an error
            QMessageBox.critical(self, "Access Denied", "You do not have permission to use this tool. Run this tool with an administrator account")
            self.close()
            return

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)



################# powershell script definitions #################


#Use this as a template to add additional functionality to this program
    #Specifies the path to the script that will run when the button is clicked
    #Must be added to the Button Layout above
    #def run_script_create_SSL_CSRs(self):
    #    script_path = os.path.join(os.path.dirname(__file__), "scripts", "Script7.ps1")
    #    subprocess.Popen(["powershell.exe", "-ExecutionPolicy", "Bypass", "-File", script_path],
    #        stdout=subprocess.PIPE,
    #        stderr=subprocess.PIPE,
    #        shell=True
    #    )

    # Use the code below to capture output if needed for troubleshooting, It needs added to the script
    # definition above
    # Capture output
    #    stdout, stderr = process.communicate()
    #    print("STDOUT:", stdout.decode())
    #    print("STDERR:", stderr.decode()


# Defines the function that will run when the event handler is triggered by a button click
    def run_script_1(self):
        import os
        script_path = os.path.join(os.path.dirname(__file__), "scripts", "Script1.ps1")
        subprocess.Popen(["powershell.exe", "-ExecutionPolicy", "Bypass", "-File", script_path], 
                         shell=True)

    def run_script_2(self):
        import os
        script_path = os.path.join(os.path.dirname(__file__), "scripts", "Script2.ps1")
        subprocess.Popen(["powershell.exe", "-ExecutionPolicy", "Bypass", "-File", script_path], 
                         shell=True)

    def run_script_3(self):
        import os
        script_path = os.path.join(os.path.dirname(__file__), "scripts", "Script3.ps1")
        subprocess.Popen(["powershell.exe", "-ExecutionPolicy", "Bypass", "-File", script_path], 
                         shell=True)

    def run_script_4(self):
        import os
        script_path = os.path.join(os.path.dirname(__file__), "scripts", "Script4.ps1")
        subprocess.Popen(["powershell.exe", "-ExecutionPolicy", "Bypass", "-File", script_path], 
                         shell=True)

    def run_script_5(self):
        import os
        script_path = os.path.join(os.path.dirname(__file__), "scripts", "Script5.ps1")
        subprocess.Popen(["powershell.exe", "-ExecutionPolicy", "Bypass", "-File", script_path], 
                         shell=True)

    def run_script_6(self):
        import os
        script_path = os.path.join(os.path.dirname(__file__), "scripts", "Script6.ps1")
        subprocess.Popen(["powershell.exe", "-ExecutionPolicy", "Bypass", "-File", script_path], 
                         shell=True)  

    def run_script_7(self):
        import os
        script_path = os.path.join(os.path.dirname(__file__), "scripts", "Script7.ps1")
        subprocess.Popen(["powershell.exe", "-ExecutionPolicy", "Bypass", "-File", script_path], 
                         shell=True)  


################### Main Function ###################
# This is the main function that runs the application
# It initializes the QApplication, creates an instance of MainWindow, and starts the event loop.
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())