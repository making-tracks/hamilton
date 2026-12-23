# Hamilton | Learning log

I started keeping a learning log because my memory has been rather unreliable since a head injury some years ago. Writing things down, particularly explaining why something works, has become an important part of how I learn.

I’ve decided to share it because, as a beginner, I’m often more interested in how someone arrived at a solution than in the solution itself. Perhaps there are others who feel much the same.

## 22 December 2026 | Timekeeping and retrieving photographs

I’d expected fitting the replacement clock to be the more difficult of today’s two jobs. In the event, it took me considerably longer to retrieve a photograph.

### Fitting the clock

With the screwdrivers and new mounts to hand, I took Hamilton apart and fitted the Adafruit DS3231. The clock restricted access to the Raspberry Pi, so I used a single mounting post. I can now swing the clock out of the way.

I checked the time, disconnected the power supply and checked again when I switched Hamilton back on. The backup battery had kept the clock running.

### Retrieving a photograph

With the USB Wi-Fi dongle fitted, I used `ping` to check that Hamilton could reach Amazing Grace, my Raspberry Pi server. I then logged in to the server from Hamilton using SSH.

I reassembled Hamilton and, working from my MacBook, ran the camera programme. At 2.01 pm the movement sensor triggered a photograph of my office ceiling. I used `scp` to copy it to Amazing Grace, then retrieved a copy from the server and opened it on my MacBook.

### Learning to use Terminal

I’m a complete novice with Terminal and Bash. I’d followed instructions to log in to both Raspberry Pis before, with very little understanding of what I was doing.

My main difficulty was keeping track of which computer I was working on. The Terminal window on my MacBook looked much the same throughout. Once I’d logged in to Hamilton, though, it was Bash on Hamilton that was reading my commands. I began to pay attention to the computer name at the start of each line.

I also lost track of which Python file did what. Reading the files again, I discovered that `hamilton_test.py` only tested whether I could import the camera software. I needed `Pir&camera_test.py`.

I’d expected to find the photograph alongside the programme. I’d given it a filename but no path, so Hamilton saved it in the folder I ran the programme from.

Tomorrow I’ll repeat the exercise from a different folder. I’d like to be able to say, at each stage, where I’ll find the original and each of the copies.

---

## 23 December 2026 | Working in Terminal and photographing in daylight

Yesterday I doubted I could repeat the exercise of retrieving a photograph. This morning I did it with the workbook beside me. I printed out the exchanges in Terminal and stuck them into my notebook alongside my own explanations, mistakes included.

### Finding my way around

I used `hostname` to check which computer I was working on, `pwd` to find out which directory I was in and `ls` to see what was there. Having tried to give Bash a Python instruction, I now pay rather more attention to the difference between `$` and `>>>`.

I created a practice directory on Hamilton and ran the camera programme from there. This time I knew where to look for the photograph. I copied it to Amazing Grace using `scp`, logged in separately to check it had arrived in the right directory, then retrieved a copy on my MacBook.

### Experiments 04 and 05 | Repeated photographs

The same photograph was listed on Hamilton at 12.06 pm and on Amazing Grace at 1.29 pm. If I’m interested in when a hedgehog visited the garden, the time I copied the file is of very little use to me.

I combined my two earlier Python experiments so that Hamilton now records the time of detection in the filename. I used `cp` to preserve each working version before editing the next in Nano.

I’d studied infinite loops on Mimo this morning. By this afternoon I’d used `while True` to take three photographs at 33-second intervals. I put the 60-second warm-up outside the loop and a 30-second pause inside it. When I pressed Control + C, the instructions in `finally` closed the camera and sensor.

### Experiment 06 | Would Hamilton stop taking photographs at sunset?

Hamilton’s movement sensor works in the dark. Without additional lighting, though, I’m unlikely to be able to identify what triggered it. I wanted Hamilton to stop taking photographs at sunset and start again at sunrise, without my having to adjust a timer as the days lengthen and shorten.

I chose sunset as a first approximation. There’s still some light at sunset, of course. How late in the day I can distinguish one animal from another is a separate question.

I installed the Python library Astral and gave it the coordinates for Norwich, the date and our time zone. My function, `is_daylight()`, returns `True` from sunrise until sunset and `False` otherwise. I added a ten-second limit to the wait for movement so that, even on a quiet afternoon, Hamilton would regularly check the time.

Astral put sunset at 15:42:30. We had a few minutes to spare.

I opened two SSH sessions with Hamilton so I could check the calculation and the camera’s response separately. In one Terminal window I printed the time and the result of the daylight calculation every ten seconds. In the other I ran the camera programme. Once the first window showed `False`, I expected to see `Hamilton is resting` in the second, as soon as the programme next checked the time.

The first window duly changed to `False`. Hamilton took four more photographs, the last at 15:44:36.

When I pressed Control + C, Python told me I’d interrupted the programme on line 37. I used `cat -n` to display the code with line numbers. I’d left the original infinite loop in place. My new loop began on line 38. Hamilton was never going to get there.

I removed the first loop and restarted the programme. This time I got `Hamilton is resting`. By then the sun had set, so I’d established what happens when the corrected programme starts after sunset. I still want to see it make the change for itself.

The camera remained powered throughout. I’ll return to battery consumption once I’ve tested the revised programme in daylight and taken Hamilton into the garden.
