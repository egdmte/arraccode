from picamera2 import Picamera2
import config
import time
import cv2

class Camera:
    def __init__(self, camera_id):
        self.camera_id = camera_id

        self.picam = Picamera2(camera_num=camera_id)

        config_cam = self.picam.create_video_configuration(
            main={
                "size": (config.FRAME_WIDTH, config.FRAME_HEIGHT),
                "format": "BGR888"
            },
            controls={
                "FrameRate": config.FRAMERATE
            }
        )

        self.picam.configure(config_cam)
        self.picam.start()

        # iki kamera aynı anda açılırken şart
        time.sleep(0.2)

        print(f"Picamera2 camera {camera_id} started")

    def read(self):
        frame = self.picam.capture_array()
        if frame is None:
            return None

        # RGB → BGR (OpenCV seviyor)
        frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
        return frame

    def release(self):
        if self.picam:
            self.picam.stop()
