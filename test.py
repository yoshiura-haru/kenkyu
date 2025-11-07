import RPi.GPIO as GPIO
import time

#GPIOmode setting
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

#motor pin def
LEFT_IN1 = 6
LEFT_IN2 = 13
LEFT_EN = 12

RIGHT_IN1 = 19
RIGHT_IN2 = 26
RIGHT_EN = 16

#pin setting
motor_pins = [LEFT_IN1,LEFT_IN2,LEFT_EN,RIGHT_IN1,RIGHT_IN2,RIGHT_EN]
for pin in motor_pins:
    GPIO.setup(pin,GPIO.OUT)
    
#PWM setting
left_pwm = GPIO.PWM(LEFT_EN,1000)
right_pwm = GPIO.PWM(RIGHT_EN,1000)
left_pwm.start(0)
right_pwm.start(0)

#motor fanc
def forward(speed = 80):
    GPIO.output(LEFT_IN1,GPIO.HIGH)
    GPIO.output(LEFT_IN2,GPIO.LOW)
    GPIO.output(RIGHT_IN1,GPIO.HIGH)
    GPIO.output(RIGHT_IN2,GPIO.LOW)
    left_pwm.ChangeDutyCycle(speed)
    right_pwm.ChangeDutyCycle(speed)
    
def backward(speed = 80):
    GPIO.output(LEFT_IN1,GPIO.LOW)
    GPIO.output(LEFT_IN2,GPIO.HIGH)
    GPIO.output(RIGHT_IN1,GPIO.LOW)
    GPIO.output(RIGHT_IN2,GPIO.HIGH)
    left_pwm.ChangeDutyCycle(speed)
    right_pwm.ChangeDutyCycle(speed)
    
def stop():
    GPIO.output(LEFT_IN1,GPIO.LOW)
    GPIO.output(LEFT_IN2,GPIO.LOW)
    GPIO.output(RIGHT_IN1,GPIO.LOW)
    GPIO.output(RIGHT_IN2,GPIO.LOW)
    left_pwm.ChangeDutyCycle(0)
    right_pwm.ChangeDutyCycle(0)
    
#ex
try:
    print("forward")
    forward(80)
    time.sleep(2)
    
    print("stop")
    stop()
    time.sleep(1)
    
    print("back")
    backward(80)
    time.sleep(2)
    
    print("stop")
    stop()
    
finally:
    GPIO.cleanup()