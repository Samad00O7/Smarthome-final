# config.py

# Calibration values
MIN_MOISTURE = 17512
MAX_MOISTURE = 29885

# Pin definitions
SOIL_PIN = 26
PIR_PIN = 22


# --- PIR SENSOR CONTROL ---
# Set to True to use a working PIR sensor.
# Set to False to use a timer (for when the sensor is broken).
USE_PIR_SENSOR = True  # <-- EASY SWITCH! Change this to True when you get a new sensor.


# Timing
READ_DELAY = 0.5
MOTION_ACTIVE_DURATION = 30

# Moisture thresholds
TOO_DRY_THRESHOLD = 21
TOO_WET_THRESHOLD = 80

# OLED display settings
WIDTH = 128
HEIGHT = 64
I2C_FREQ = 200000

# --- Servo Configuration ---
SERVO_PIN = 28
SERVO_FREQ = 50
# Standard duty cycle values for SG90 at 50Hz
SERVO_0_DEG = 2500   # Points to 0 degrees (e.g., "Too Dry")
SERVO_90_DEG = 5000  # Points to 90 degrees (e.g., "Good")
SERVO_180_DEG = 7500 # Points to 180 degrees (e.g., "Too Wet")
