# Hamilton | Experiments

I am developing Hamilton in stages, testing individual components
before bringing them together in a working wildlife camera.

These small programmes record my early experiments with Python,
the Raspberry Pi, the camera and the movement sensor. I have retained
them as a record of my learning and as a resource for troubleshooting.

## 01 | Camera import test

Checks that the Picamera2 library is installed and accessible
from Python.

## 02 | Motion-triggered photograph

Combines the passive infrared (PIR) sensor with the camera.
After a 60-second settling period, Hamilton waits for movement,
takes a single photograph and closes the programme.

The photograph is saved as `hamilton_motion.jpeg`. Running the
programme again in the same directory will overwrite it.

## 03 | System time

Reads the Raspberry Pi's system clock and displays the date and
time in two formats.

This experiment preceded the installation of the replacement
real-time clock (RTC).

## Equipment

- Raspberry Pi 1 Model A+
- Raspberry Pi camera (OV5647)
- PIR sensor connected to GPIO27 (physical pin 13)
- Python 3
- Picamera2
- GPIO Zero
