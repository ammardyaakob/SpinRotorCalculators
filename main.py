import math
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QMainWindow, QLineEdit, QHBoxLayout, QLabel, QVBoxLayout
from PyQt6.QtCore import Qt

# Only needed for access to command line arguments
import sys

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Pulse Length Calculator")

        MainVLayout = QVBoxLayout()
        InputsVLayout = QVBoxLayout()
        
        # Diameter
        DiaLayout = QHBoxLayout()
        self.DiaLabel = QLabel()
        self.DiaLabel.setText("Rotor Diameter (mm): ")
        self.DiaLabel.setMinimumWidth(200)
        self.DiaTextBox = QLineEdit()
        self.DiaTextBox.setPlaceholderText("Insert diameter here...")
        DiaLayout.addWidget(self.DiaLabel)
        DiaLayout.addWidget(self.DiaTextBox)
        InputsVLayout.addLayout(DiaLayout)
        
        # FoV Row
        FoVLayout = QHBoxLayout()
        self.FoVLabel = QLabel()
        self.FoVLabel.setText("FoV (mm): ")
        self.FoVLabel.setMinimumWidth(200)
        self.FoVTextBox = QLineEdit()
        self.FoVTextBox.setPlaceholderText("Insert FoV here...")
        FoVLayout.addWidget(self.FoVLabel)
        FoVLayout.addWidget(self.FoVTextBox)
        InputsVLayout.addLayout(FoVLayout)

        # Horizontal Resolution
        HResLayout = QHBoxLayout()
        self.HResLabel = QLabel()
        self.HResLabel.setText("Horizontal Resolution: ")
        self.HResLabel.setMinimumWidth(200)
        self.HResTextBox = QLineEdit()
        self.HResTextBox.setPlaceholderText("Insert horizontal resolution here...")
        HResLayout.addWidget(self.HResLabel)
        HResLayout.addWidget(self.HResTextBox)
        InputsVLayout.addLayout(HResLayout)

        # RPM
        RPMLayout = QHBoxLayout()
        self.RPMLabel = QLabel()
        self.RPMLabel.setText("RPM: ")
        self.RPMLabel.setMinimumWidth(200)
        self.RPMTextBox = QLineEdit()
        self.RPMTextBox.setPlaceholderText("Insert RPM here...")
        RPMLayout.addWidget(self.RPMLabel)
        RPMLayout.addWidget(self.RPMTextBox)
        InputsVLayout.addLayout(RPMLayout)

        # Results
        PulseLayout = QHBoxLayout()
        self.PulseLabel = QLabel()
        self.PulseLabel.setMinimumWidth(200)
        self.PulseValue = QLabel()
        self.PulseLabel.setText("Maximum Laser Pulse Length: ")
        PulseLayout.addWidget(self.PulseLabel)
        PulseLayout.addWidget(self.PulseValue)
        InputsVLayout.addLayout(PulseLayout)

        # Circumference
        CircumferenceLayout = QHBoxLayout()
        self.CircumferenceLabel = QLabel()
        self.CircumferenceLabel.setMinimumWidth(200)
        self.CircumferenceValue = QLabel()
        self.CircumferenceLabel.setText("Circumference (m): ")
        CircumferenceLayout.addWidget(self.CircumferenceLabel)
        CircumferenceLayout.addWidget(self.CircumferenceValue)
        InputsVLayout.addLayout(CircumferenceLayout)

        # Speed
        SpeedLayout = QHBoxLayout()
        self.SpeedLabel = QLabel()
        self.SpeedLabel.setMinimumWidth(200)
        self.SpeedValue = QLabel()
        self.SpeedLabel.setText("Speed (m/s): ")
        SpeedLayout.addWidget(self.SpeedLabel)
        SpeedLayout.addWidget(self.SpeedValue)
        InputsVLayout.addLayout(SpeedLayout)

        # Period
        PeriodLayout = QHBoxLayout()
        self.PeriodLabel = QLabel()
        self.PeriodLabel.setMinimumWidth(200)
        self.PeriodValue = QLabel()
        self.PeriodLabel.setText("Period (s): ")
        PeriodLayout.addWidget(self.PeriodLabel)
        PeriodLayout.addWidget(self.PeriodValue)
        InputsVLayout.addLayout(PeriodLayout)

        # Frequency
        FrequencyLayout = QHBoxLayout()
        self.FrequencyLabel = QLabel()
        self.FrequencyLabel.setMinimumWidth(200)
        self.FrequencyValue = QLabel()
        self.FrequencyLabel.setText("Frequency (Hz): ")
        FrequencyLayout.addWidget(self.FrequencyLabel)
        FrequencyLayout.addWidget(self.FrequencyValue)
        InputsVLayout.addLayout(FrequencyLayout)

        

        widget = QWidget()
        
        self.CalcButton = QPushButton()
        self.CalcButton.setText("Calculate")
        self.CalcButton.clicked.connect(self.calculatePulseLength)

        MainVLayout.addLayout(InputsVLayout)
        MainVLayout.addWidget(self.CalcButton)
        MainVLayout.addStretch()
        widget.setLayout(MainVLayout)
        self.setCentralWidget(widget)

    def calculatePulseLength(self):
        # get values from text boxes
        FoV = float(self.FoVTextBox.text()) / 1000 # convert to meters
        diameter = float(self.DiaTextBox.text()) / 1000 # convert to meters
        horPixels = int(self.HResTextBox.text())
        rpm = int(self.RPMTextBox.text())

        frequency = rpm/60
        period = 1/frequency

        circumference = diameter * math.pi

        speed = circumference / period

        maxPulse = (FoV / horPixels) / speed
        self.PulseValue.setText(f"{maxPulse*1000000000:.1f} ns")

        self.CircumferenceValue.setText(f"{circumference:.2f}")
        self.SpeedValue.setText(f"{speed:.2f}")
        self.PeriodValue.setText(f"{period:.2f}")
        self.FrequencyValue.setText(f"{frequency:.2f}")


class FoVCalculatorWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("FoV Calculator")

        MainVLayout = QVBoxLayout()
        InputsVLayout = QVBoxLayout()
        
        # Working Distance (WD)
        WDLayout = QHBoxLayout()
        self.WDLabel = QLabel()
        self.WDLabel.setText("Working Distance (mm): ")
        self.WDLabel.setMinimumWidth(200)
        self.WDTextBox = QLineEdit()
        self.WDTextBox.setPlaceholderText("Insert working distance here...")
        WDLayout.addWidget(self.WDLabel)
        WDLayout.addWidget(self.WDTextBox)
        InputsVLayout.addLayout(WDLayout)

        # Field of View Angle (degrees)
        FoVDegLayout = QHBoxLayout()
        self.FoVDegLabel = QLabel()
        self.FoVDegLabel.setText("FoV Angle (degrees): ")
        self.FoVDegLabel.setMinimumWidth(200)
        self.FoVDegTextBox = QLineEdit()
        self.FoVDegTextBox.setPlaceholderText("Insert FoV angle here...")
        FoVDegLayout.addWidget(self.FoVDegLabel)
        FoVDegLayout.addWidget(self.FoVDegTextBox)
        InputsVLayout.addLayout(FoVDegLayout)

        # Result - FoV in mm
        FoVResultLayout = QHBoxLayout()
        self.FoVResultLabel = QLabel()
        self.FoVResultLabel.setMinimumWidth(200)
        self.FoVResultValue = QLabel()
        self.FoVResultLabel.setText("FoV (mm): ")
        FoVResultLayout.addWidget(self.FoVResultLabel)
        FoVResultLayout.addWidget(self.FoVResultValue)
        InputsVLayout.addLayout(FoVResultLayout)

        widget = QWidget()
        
        self.CalcButton = QPushButton()
        self.CalcButton.setText("Calculate")
        self.CalcButton.clicked.connect(self.calculateFoV)

        MainVLayout.addLayout(InputsVLayout)
        MainVLayout.addWidget(self.CalcButton)
        MainVLayout.addStretch()
        widget.setLayout(MainVLayout)
        self.setCentralWidget(widget)

    def calculateFoV(self):
        # get values from text boxes
        WD = float(self.WDTextBox.text())
        FoVDeg = float(self.FoVDegTextBox.text())
        
        # Convert degrees to radians
        FoVRad = math.radians(FoVDeg)
        
        # Calculate FoV in mm
        FoVmm = 2*math.tan(FoVRad/2) * WD
        
        self.FoVResultValue.setText(f"{FoVmm:.2f}")


# You need one (and only one) QApplication instance per application.
app = QApplication([])

# Create the main window
window = MainWindow()
window.show()

# Create the FoV Calculator window
fovWindow = FoVCalculatorWindow()
fovWindow.show()

# Start the event loop.
app.exec()
