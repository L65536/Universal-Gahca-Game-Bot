# Requirements:
# pip install adbutils av loguru

# Usage:
# QT_SCALE_FACTOR=0.5 python xxx.py # Adjust for desktop scaling
# Screen needs to be turned on manually. => to fix
# ESC or middle click to exit

# Todo:
# adb command power on
# adb send click/touch
# scrcpy send click/touch

import cv2
import time
from adbutils import adb
from mysc_core.video import VideoAdapter, VideoKwargs

device = adb.device_list()[0]
va = VideoAdapter(VideoKwargs(video_codec=VideoKwargs.EnumVideoCodec.H264,max_fps=6, max_size=1280))
#video_source=VideoKwargs.EnumVideoSource.DISPLAY # default
#video_source=VideoKwargs.EnumVideoSource.CAMERA
#_camera_kwargs=CameraKwargs(camera_id=0)
va.connect(device)

running = 1
def mouse(event, x, y, flags, param):
    global running
    if event == cv2.EVENT_LBUTTONDOWN: print(f"Left Click at: {x}, {y}")
    if event == cv2.EVENT_MBUTTONDOWN: running = 0    
cv2.namedWindow("Monitor")    
cv2.setMouseCallback("Monitor", mouse)

while running:           
    nd = va.get_ndarray(frame_format='bgr24')
    if nd is not None:
        cv2.imshow("Monitor", nd)
        if cv2.waitKey(30) == 27: break # ESC        
    else:
        print("Screen needs to be turned on manually.")    
        time.sleep(1)
        
va.disconnect()