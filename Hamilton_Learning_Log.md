# Hamilton | Learning log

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
