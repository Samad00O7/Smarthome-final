# main.py
import utime
import json
from config import *
from hardware import SoilMoistureSensor, PIRMotionSensor, ServoIndicator, OledDisplay

# --- Initialize Hardware ---
soil_sensor = SoilMoistureSensor(SOIL_PIN)

# Only initialize the PIR sensor if the flag is True
if USE_PIR_SENSOR:
    pir_sensor = PIRMotionSensor(PIR_PIN)
    print("PIR sensor enabled. System will activate on motion.")
else:
    print("PIR sensor disabled. System is ALWAYS ACTIVE.")

servo = ServoIndicator(SERVO_PIN, SERVO_FREQ, SERVO_0_DEG, SERVO_90_DEG, SERVO_180_DEG)
oled = OledDisplay(WIDTH, HEIGHT, I2C_FREQ)

# --- State Variables ---
is_active = False
active_until_time = 0
screen_should_update = False # <-- NEW: Flag to control continuous updates

# --- Main Program Loop ---
while True:
    current_time = utime.time()

    # --- 1. Handle Motion/Mode Logic ---
    if USE_PIR_SENSOR:
        # --- LOGIC FOR A WORKING PIR SENSOR ---
        if not is_active and pir_sensor.motion_detected():
            print("Motion detected! Activating peripherals.")
            is_active = True
            screen_should_update = True # <-- Start updating the screen
            active_until_time = current_time + MOTION_ACTIVE_DURATION

        # Check if the active period has expired
        if is_active and current_time >= active_until_time:
            print("Active period expired. Deactivating peripherals.")
            is_active = False
            screen_should_update = False # <-- STOP updating the screen
            servo.set_ok()
            oled.clear()
    else:
        # --- ALWAYS ACTIVE MODE ---
        # The system is never deactivated in this mode.
        pass

    # --- 2. Read Soil Sensor Data (Always happens) ---
    raw_adc = soil_sensor.read_raw()
    moisture = (MAX_MOISTURE - raw_adc) * 100 / (MAX_MOISTURE - MIN_MOISTURE)
    
    if moisture < TOO_DRY_THRESHOLD:
        status_message = "Water nodig"
        target_servo_pos = "dry"
    elif moisture > TOO_WET_THRESHOLD:
        status_message = "Te nat"
        target_servo_pos = "wet"
    else:
        status_message = "Goed"
        target_servo_pos = "ok"
        
    # --- 3. Update Peripherals ---
    if is_active:
        # Update servo position
        if target_servo_pos == "dry":
            servo.set_dry()
        elif target_servo_pos == "wet":
            servo.set_wet()
        else:
            servo.set_ok()
            
        # --- Update OLED display continuously while active ---
        if screen_should_update:
            oled.show(moisture, status_message)
    
    # --- 4. Send Data to Laptop/Server (Always happens) ---
    data_to_send = {
        "moisture_percent": moisture,
        "status": status_message,
        "adc_raw": raw_adc,
        "device_active": is_active
    }
    print(json.dumps(data_to_send))

    # --- 5. Wait ---
    utime.sleep(READ_DELAY)