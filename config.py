# Config.py - System Configuration

# Camera Settings
FRONT_CAM_ID = 0
SIDE_CAM_ID = 1

FRAME_WIDTH = 640
FRAME_HEIGHT = 480
FRAMERATE = 30
FLIP_METHOD = 0  # 0=None, 2=180 degree rotation

# Image Processing Settings (HSV)
# Adjust these range based on lighting conditions (currently set for White lines)
LANE_H_MIN = 0
LANE_S_MIN = 0
LANE_V_MIN = 200
LANE_H_MAX = 180
LANE_S_MAX = 50
LANE_V_MAX = 255

# Debug Mode
SHOW_PROCESS_WINDOW = True
