import cv2
import time
import config
from camera import Camera
from processor import ImageProcessor

def main():
    print("Initializing System...")
    
    # Init Cameras
    try:
        print(f"Opening Front Camera (ID: {config.FRONT_CAM_ID})...")
        cam_front = Camera(config.FRONT_CAM_ID) 
        
        print(f"Opening Side Camera (ID: {config.SIDE_CAM_ID})...")
        cam_side = Camera(config.SIDE_CAM_ID)
        
        print("Cameras Initialized.")
    except Exception as e:
        print(f"Camera Init Error: {e}")
        return

    # Init Processor
    processor = ImageProcessor()

    print("Starting Main Loop. Press 'q' to quit.")
    
    try:
        while True:
            # Read Frames
            frame_front = cam_front.read()
            frame_side = cam_side.read()
            
            if frame_front is None:
                print("Warning: Empty Front Frame")
            
            if frame_side is None:
                # Side camera might be optional or fail, just log nicely
                # print("Warning: Empty Side Frame") 
                pass

            # Process Front Frame (Lane Tracking)
            if frame_front is not None:
                processed_frame, steering = processor.process_frame(frame_front)
                
                # Display Front
                if config.SHOW_PROCESS_WINDOW:
                    cv2.imshow("Front Camera - Processed", processed_frame)
            
            # Display Side Frame (Raw)
            if frame_side is not None and config.SHOW_PROCESS_WINDOW:
                cv2.imshow("Side Camera - Raw", frame_side)
            
            # Quit Logic
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
                
    except KeyboardInterrupt:
        print("Stopped by User.")
    finally:
        if 'cam_front' in locals(): cam_front.release()
        if 'cam_side' in locals(): cam_side.release()
        cv2.destroyAllWindows()
        print("System Cleaned Up.")

if __name__ == "__main__":
    main()
