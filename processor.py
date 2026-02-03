import cv2
import numpy as np
import config

class ImageProcessor:
    def __init__(self):
        self.lower_lane = np.array([config.LANE_H_MIN, config.LANE_S_MIN, config.LANE_V_MIN])
        self.upper_lane = np.array([config.LANE_H_MAX, config.LANE_S_MAX, config.LANE_V_MAX])

    def process_frame(self, frame):
        """
        Process the frame to detect lanes and calculate steering direction.
        Returns: Processed frame (for display) and a steering angle/offset.
        """
        if frame is None:
            return None, 0

        # Region of Interest (ROI) - Focus on the bottom half
        height, width = frame.shape[:2]
        roi_start_h = int(height * 0.5)
        roi = frame[roi_start_h:height, 0:width]

        # Convert to HSV
        hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)

        # Threshold (Masking)
        mask = cv2.inRange(hsv, self.lower_lane, self.upper_lane)

        # Find Contours (Simple blobs)
        contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

        steering_offset = 0
        
        if contours:
            # Find biggest contour (assumed to be the lane)
            largest_contour = max(contours, key=cv2.contourArea)
            
            # Find center of mass
            M = cv2.moments(largest_contour)
            if M["m00"] != 0:
                cx = int(M["m10"] / M["m00"])
                cy = int(M["m01"] / M["m00"])
                
                # Draw on the original frame (adjusting for ROI)
                cv2.circle(frame, (cx, cy + roi_start_h), 10, (0, 255, 0), -1)
                
                # Calculate simple error (deviation from center)
                frame_center = width // 2
                steering_offset = cx - frame_center
                
                # Draw steering line
                cv2.line(frame, (frame_center, height), (cx, cy + roi_start_h), (0, 0, 255), 3)

        return frame, steering_offset
