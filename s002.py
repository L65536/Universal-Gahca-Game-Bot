# Requirements:
# pip install adbutils av loguru

# Usage:
# QT_SCALE_FACTOR=0.5 python xxx.py # Adjust for desktop scaling
# ESC or middle click to exit
# Cannot recover from minimized window state in Cosmic-DE/Wayland.

# Todo:
# adb command power on
# adb send click/touch
# scrcpy send click/touch

import cv2
import time
print()

from adbutils import adb
from mysc_core.video import VideoAdapter, VideoKwargs

device = adb.device_list()[0]
#va = VideoAdapter(VideoKwargs(video_codec=VideoKwargs.EnumVideoCodec.H264,max_fps=6, max_size=1280))
va = VideoAdapter(VideoKwargs(video_codec=VideoKwargs.EnumVideoCodec.H264,max_fps=12))
#video_source=VideoKwargs.EnumVideoSource.DISPLAY # default
#video_source=VideoKwargs.EnumVideoSource.CAMERA
#_camera_kwargs=CameraKwargs(camera_id=0)
va.connect(device)
start_time = time.time()
last_time = start_time

running = 1
def mouse(event, x, y, flags, param):
    global running, start_time, last_time
    now = time.time()
    elapsed_ms = int((now - start_time) * 1000)
    wait_time = now - last_time
    if wait_time < 0.100: wait_time = 0.100
    last_time = now
        
    if event == cv2.EVENT_LBUTTONDOWN: 
        # Readable
        # print(f"Time passed: {elapsed_ms} (ms). Left click at: {x}, {y}") # format:
        # print(f"Time passed: {wait_time:.3f}. Left click at: {x}, {y}") # format:.3f
        
        # Macro to shell script
        print(f"sleep {wait_time:.3f}")
        print(f"~/scrcpy/adb -s 1C251FDEE0053W shell input tap {x} {y}")
        
        # Pass tap to device, fix display ratio if necessary
        device.shell(f"input tap {x} {y}")
                
    if event == cv2.EVENT_MBUTTONDOWN: running = 0    
cv2.namedWindow("Monitor")    
cv2.setMouseCallback("Monitor", mouse)

while running:           
    nd = va.get_ndarray(frame_format='bgr24')
    if nd is not None:
        cv2.imshow("Monitor", nd)
        if cv2.waitKey(30) == 27: break # ESC        
    else:
        # print("Screen needs to be turned on manually.")
        print("Waking up the screen...")
        device.shell("input keyevent 224") # KEYCODE_WAKEUP is 224, KEYCODE_POWER is 26)
        time.sleep(1)
        
va.disconnect()