import RPi.GPIO as GPIO
import time

SERVO_PIN = 17
TRIG_PIN = 23
ECHO_PIN = 24

GPIO.setmode(GPIO.BCM)
GPIO.setup(SERVO_PIN, GPIO.OUT)
GPIO.setup(TRIG_PIN, GPIO.OUT)
GPIO.setup(ECHO_PIN, GPIO.IN)

pwm = GPIO.PWM(SERVO_PIN, 50)  # 50Hz for servos
pwm.start(0)

def set_angle(angle):
    duty = 2.5 + (angle / 180.0) * 10
    pwm.ChangeDutyCycle(duty)
    time.sleep(0.5)

def get_distance():
    GPIO.output(TRIG_PIN, False)
    time.sleep(0.05)

    GPIO.output(TRIG_PIN, True)
    time.sleep(0.00001)
    GPIO.output(TRIG_PIN, False)

    while GPIO.input(ECHO_PIN) == 0:
        pulse_start = time.time()
    while GPIO.input(ECHO_PIN) == 1:
        pulse_end = time.time()

    pulse_duration = pulse_end - pulse_start
    distance = pulse_duration * 17150  # cm
    return round(distance, 2)

try:
    prev_distance = get_distance()
    tripped = False
    set_angle(0)

    while not tripped:
        curr_distance = get_distance()
        if abs(curr_distance - prev_distance) > 1:
            print(f"Distance changed: {prev_distance:.2f} -> {curr_distance:.2f} cm")
            set_angle(60)
            time.sleep(1)
            set_angle(0)
            tripped = True
        prev_distance = curr_distance
        time.sleep(0.5)

except KeyboardInterrupt:
    print("Exiting program.")

finally:
    pwm.stop()
    GPIO.cleanup()

