# Work in progress (Early planning phase)

### Abstract
This bot will ultimately automate every daily tasks in games. 

With AI assisted script planning, play the game once and be done with it.

Design will focus on usability, performance and universal.

### Key attributes
- Programming language: Python
- Bot platforms: Linux and Windows
- Target gacha game platforms: 
  - Android via SCRCPY protocols
  - (WIP) Windows/Linux via Moonlight/Sunshine or locally.    
  - (WIP) iOS via AirPlay and emulated Bluetooth HID keyoard and mouse.
- (WIP) Custom Linux LiveCD/LiveUSB with optional local AI models.

### MCP Interfaces
- Screen capture via SCRCPY 
- Screen click via SCRCPY 
- (WIP) OCR with coordinates
- (WIP) Screen pattern matching (optionally with custom trained YOLO)

### Script planning (WIP)
- Dumb auto clicker script.
- Decision loops with OCR and pattern matching.
- GUI for annotating screenshot sequences.
- Record every click actions.
- Define tasks goals.

### Acknowledgments:
This project contains codes from the following sources:
- https://github.com/genymobile/scrcpy
- https://github.com/me2sy/MYSC-Core/tree/master
