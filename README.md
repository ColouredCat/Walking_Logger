## Walking Logger

A handy pocket-sized device for use outdoors, tracking position and climate conditions without the need for an unreliable mobile phone - very handy for cheating on your DofE expeditions!

Funded By [Hack Club](https://hackclub.com/).

### Features

- Gives accurate OSBG grid references
- Displays real time climate data - temperature, pressure and humidity
- 8 hour battery life, rechargable with micro USB
- Pocket sized 118x67mm form factor

### Components

- Rasperry Pi Pico microcontroller with micropython
- Ublox NEO-6M GPS
- BME280 Tempertaure, pressure and humidity sensor
- 2x SSD1306 OLED Display
- Ansman 16340 Li-ion battery

See PCB/material.csv for more details.

### Electrical Design

Components are all through hole, and are assembled on a PCB. The PCB and Schematic were designed using KiCad. Both the KiCad project files and the completed gerber job files are available in PCB/walking_logger.

PCB:

![PCB](https://raw.githubusercontent.com/ColouredCat/Walking_Logger/refs/heads/main/images/p5.png)

Schematic:

![Schematic](https://raw.githubusercontent.com/ColouredCat/Walking_Logger/refs/heads/main/images/p4.png)

Assembled PCB:

![Assembled PCB](https://raw.githubusercontent.com/ColouredCat/Walking_Logger/refs/heads/main/images/p6.jpg)

### Mechanical design

The 3D printed case was designed in OnShape. STLs of both the body and cover - designed to be bolted together - are in the CAD folder.

Side view:

![Side view](https://raw.githubusercontent.com/ColouredCat/Walking_Logger/refs/heads/main/images/p1.png)

Top view of cover:

![Top view of cover](https://raw.githubusercontent.com/ColouredCat/Walking_Logger/refs/heads/main/images/p2.png)

Top view of body:

![Top view of body](https://raw.githubusercontent.com/ColouredCat/Walking_Logger/refs/heads/main/images/p3.png)