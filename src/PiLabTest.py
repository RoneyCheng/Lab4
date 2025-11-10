from hal import hal_led as led
import RPi.GPIO as GPIO
import time

def init():
    GPIO.setmode(GPIO.BCM)           # Use BCM numbering
    GPIO.setwarnings(False)
    GPIO.setup(22, GPIO.IN)          # GPIO 22 as input (e.g., switch)
    GPIO.setup(24, GPIO.OUT)         # GPIO 24 as output (LED)

def blink_led():

    if GPIO.input(22):
        start_time = time.time()
        while time.time() - start_time < 5:
            GPIO.output(24, GPIO.HIGH)  
            time.sleep(0.05)
            GPIO.output(24, GPIO.LOW)   
            time.sleep(0.05)
    else:
        GPIO.output(24, GPIO.LOW)

def main():
    init()
    blink_led()

# Main entry point
if __name__ == "__main__":
    main()
