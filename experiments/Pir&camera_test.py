from gpiozero import MotionSensor
from time import sleep
from picamera2 import Picamera2

pir = MotionSensor(27)
camera = Picamera2()
camera.start()

print("Sensor warming up")
sleep(60)

print("Hamilton is watching")
pir.wait_for_motion()

print("Movement detected!")
camera.capture_file("hamilton_motion.jpeg")
print("Photograph saved!")
camera.stop()
camera.close()
pir.close()