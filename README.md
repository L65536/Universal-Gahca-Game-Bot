# Work in progress (Early planning phase)

### Abstract
- This bot will ultimately automate repetitive daily tasks in gacha games. 
- With AI assisted script planning and execution, play the game once and be done with it.
- Design will focus on usability, performance and universal.

### Key attributes
- Programming language: Python
- Bot platforms: Linux and Windows
- Target gacha game platforms: 
  - Android via SCRCPY protocols to physical or emulated devices.
  - (WIP) Windows/Linux via Moonlight/Sunshine or locally.    
  - (WIP) iOS via AirPlay and emulated Bluetooth HID keyoard and mouse.
- (WIP) Custom Linux LiveCD/LiveUSB with optional local AI models.

### MCP Interfaces
- Screen capture via SCRCPY 
- Screen click via SCRCPY 
- (WIP) OCR with coordinates
- (WIP) Screen feature/buttons/items pattern matching (optionally with custom trained YOLO)

### Script execution (WIP)
- [Phase 1] Dumb auto clicker script generator. Macro recorder and playback.[s002.py]
- [Phase 2] Decision loops with OCR and pattern matching.
    - Benchmark OCR models.
    - Annotating clicking with OCR regions or buttons or free space.
    - Annotating screenshot with scene description and distinctive features(words and numbers).
    - Define tasks goals.

### Acknowledgments
This project contains codes from the following sources:
- https://github.com/genymobile/scrcpy
- https://github.com/me2sy/MYSC-Core/tree/master
