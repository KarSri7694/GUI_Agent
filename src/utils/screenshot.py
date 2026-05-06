import mss
import mss.tools
from datetime import datetime
import pathlib
import os
import logging
import numpy as np
import cv2

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

BASE_DIR = pathlib.Path(__file__).resolve().parent.parent.parent
os.chdir(BASE_DIR) 
OUTPUT_DIR = BASE_DIR / "screenshots"

# if not OUTPUT_DIR.exists():
#     os.makedirs(OUTPUT_DIR, exist_ok=True)
    

class Screenshot:
    def __init__(self, resolution: tuple = (1920, 1080), output_dir: str = "screenshots"):
        """
        Initializes the Screenshot class.
        Args:
            resolution (tuple): The resolution for the screenshot. Default is (1920, 1080).
            output_dir (str): The directory to save the screenshots. Default is "screenshots".
        """
        self.mss = mss.mss()
        self.resolution = resolution
        self.output_dir = output_dir

    def take_screenshot(self):
        """
        Takes a screenshot of the current screen.
        Returns:
            bytes: The screenshot image in bytes format.
        """
        
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir, exist_ok=True)
            
        monitor = self.mss.monitors[1]
        mss_img = self.mss.grab(monitor)
        frame = np.array(mss_img)
        frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)
        frame = cv2.resize(frame, self.resolution, interpolation=cv2.INTER_AREA)
        
        file_name = f"{self.output_dir}/screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        
        cv2.imwrite(filename=file_name, img=frame)
        
        # mss.tools.to_png(mss_img.rgb, mss_img.size, output=file_name)
        return file_name  # Return the path to the saved screenshot