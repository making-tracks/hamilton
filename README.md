# Hamilton
Restoring and modernising a Naturebytes Wildlife Camera using Raspberry Pi and Python. An exploration of wildlife, movement and time, documenting hardware, replacement software, troubleshooting and field experiments.

## An exploration of wildlife, movement and time

I wonder how often I’ve looked out of the kitchen window and missed a visitor to the garden by a matter of seconds.

I bought a Naturebytes Wildlife Cam Kit to find out what goes on in the garden when I’m otherwise occupied. I rather liked the idea of building the camera myself.

The first surprise was that the microSD card appeared to be blank. The second was how much pleasure I got from working out what to do about it.

Hamilton has now taken her first photograph in response to movement. I was delighted. Then I looked at the time she’d recorded.

It was wrong.

If you’ve arrived here with a little green camera, a Raspberry Pi and no idea where the software has gone, you’re in good company. You’ll find the [Naturebytes camera programme](https://github.com/naturebytes/Naturebytes-RaspPi-Dev/blob/master/Pixel/Scripts/nbcamera.py) and the [assembly guides and operating system images](https://naturebytes.org/2020/09/03/wildlife-cam-kit-resources/) on the original developers’ sites. I’m writing my own replacement software and recording what I discover along the way.

## Learning log

I am keeping a chronological record of the development of Hamilton,
including the practical challenges, technical decisions, experiments
and skills acquired along the way.

[Read my learning log](Hamilton_Learning_Log.md)

## Why Hamilton?

I name my projects after women whose work in science and technology I admire. This camera is named after [Margaret Hamilton](https://en.wikipedia.org/wiki/Margaret_Hamilton_(software_engineer)), who led the team at MIT that developed the onboard flight software for the Apollo missions.

I’m learning to write software for a camera that I hope to leave unattended in the garden. The more I think about all the things that might happen while I’m out of earshot, the greater my admiration for Margaret Hamilton.

## The equipment I’m using

| Equipment | What I use it for |
| --- | --- |
| Naturebytes Wildlife Cam Kit | The weatherproof case and the fittings that hold everything in place |
| Raspberry Pi 1 Model A+ | The little computer that runs the camera programme |
| Raspberry Pi camera with an OV5647 sensor | Taking photographs |
| Passive infrared (PIR) sensor | Detecting changes in infrared radiation as a warm body moves across its field of view |
| 32 GB microSD card | Storing Raspberry Pi OS, my programmes and the first photographs |
| Adafruit DS3231 real-time clock, CR1220 battery and STEMMA QT cable | My next experiment in keeping time while the Pi is switched off |
| UNI-T UT139C multimeter | Measuring voltage and investigating faults |

I’m using **Python 3**, **Thonny** and **Picamera2**.

## Which Naturebytes kit have I got?

This was one of the first questions I needed to answer. A search for the Naturebytes Wildlife Cam Kit turns up several sets of instructions. The date on the assembly guide, the version of the software and the model of Raspberry Pi each tell you something different.

Here are the landmarks I found in the [Naturebytes archive](https://naturebytes.org/2020/09/03/wildlife-cam-kit-resources/).

| Date | What Naturebytes published |
| --- | --- |
| May 2016 | Kickstarter assembly guide and version 1.03 of the operating system image |
| December 2016 | Assembly guide v2 |
| February 2017 | [Software update](https://naturebytes.org/2017/02/25/cam-kit-software-update/) describing improvements to saving photographs and changes to image stamping |
| December 2018 | Assembly guide v3 and an operating system image for the Pi 1 A+ and Pi Zero models |
| September 2020 | An operating system image for the Pi 3, Pi 3 A+ and Pi 4 |
| September 2023 | Assembly guide v4.5 |

The most useful starting point for me was the model printed on the Raspberry Pi itself. Hamilton has a **Pi 1 Model A+**. The December 2018 software listing mentions her board by name. I’ve yet to establish exactly which edition of the kit I have.

## Writing a replacement camera programme

Finding [the Naturebytes GitHub repository](https://github.com/naturebytes/Naturebytes-RaspPi-Dev) meant I could read how the developers had tackled the problem. Their [PIXEL-era script](https://github.com/naturebytes/Naturebytes-RaspPi-Dev/blob/master/Pixel/Scripts/nbcamera.py) calls a programme called `raspistill` to take a photograph. I’m using [Picamera2](https://www.raspberrypi.com/documentation/accessories/camera-software.html) to control the camera directly from Python.

I’ve found it helpful to ask Hamilton to do one thing at a time.

| Question | Progress |
| --- | --- |
| Can I take a photograph from Python? | Yes. My first test image was 640 × 480 pixels. |
| Can I tell when the PIR sensor detects movement? | Yes. |
| Can I use that signal to take a photograph? | Yes. This was the moment it all came together. |
| Will Hamilton keep the correct time without power or Wi-Fi? | My next experiment. |
| Can she wait for the next visitor and save each photograph under a different name? | To develop and test. |
| Can she start work on her own when I switch her on? | To develop and test. |

I plan to share the small test programmes alongside the complete camera programme. If you’re trying to work out why your camera won’t take a photograph, being able to test the camera and the movement sensor separately might save you quite a bit of time.

## Troubleshooting

### One pin, two numbers

The Naturebytes programme uses `GPIO.BOARD`, which numbers the physical pins on the Raspberry Pi. The original Naturebytes script expects the PIR signal on **physical pin 13**. In the Broadcom numbering system, that same pin is **GPIO27**.

It’s worth checking which numbering system a programme uses before moving a wire.

### A clock, a battery and a multimeter

The first clock I bought was The Pi Hut’s [Mini RTC Module for Raspberry Pi](https://thepihut.com/products/mini-rtc-module-for-raspberry-pi). It uses a DS3231 chip and has a tiny CR927 lithium battery. The clock itself was inexpensive. The postage, thanks to the shipping restrictions on that little battery, was quite another matter.

Hamilton repeatedly restarted with the module fitted. When I removed it, she started normally again.

I was still getting acquainted with my multimeter, so I tried it on a fresh AA battery first. That gave me a reading of about 1.5 V. I then measured the clock’s backup battery and got about 0.5 V.

That gave me some confidence in the meter and very little in the battery. I still don’t know what caused the repeated restarts.

The replacement clock has a battery I can change. My plan is to set the clock, disconnect Hamilton from her power supply for five minutes, then start her up without Wi-Fi and read the clock directly. I want to know whether she can account for those missing five minutes all by herself.

## What I’d like to learn

My background is in social psychology. I’m used to thinking about the relationship between what I’m interested in and what I can actually measure. I hadn’t expected to find myself pondering precisely the same problem with a wildlife camera.

Suppose I wake up one morning to find twelve photographs of a hedgehog. How many times did a hedgehog visit the garden?

One leisurely visit might account for all twelve photographs. How long I ask Hamilton to wait between photographs will influence how much of that visit I see. So will the position of the camera and the sensitivity of the detector.

And on a morning when there are no photographs at all, I’d quite like to know whether Hamilton was awake.

## A work in progress

Hamilton is part of the Meadow Institute, my growing collection of projects through which I’m learning about electronics, programming and the natural world.

In [Hertha](https://github.com/making-tracks/hertha), I used mathematics and light to recreate something of the movement of fireflies. With Hamilton, I’m hoping to sit down with my morning coffee and discover who came calling at first light.
