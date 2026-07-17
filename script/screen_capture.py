import cv2
import numpy as np
import mss

class ScreenCapture:
    def __init__(self):
        self.sct = mss.MSS()

    def get_screen_size(self,monitor_index:int = 0) -> tuple[int,int]:
        monitor = self.sct.monitors[monitor_index]
        return monitor['width'], monitor['height']

    def capture_roi(self) -> np.ndarray:

        screenshot = self.sct.grab((0,0,640,480))
        img = np.array(screenshot)
        return cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)

    def close(self):
        self.sct.close()
    def __enter__(self):
        return self
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()
if "__main__" == __name__:
    with ScreenCapture() as capture:
        img = capture.capture_roi()
        cv2.imshow("img", img)
        cv2.waitKey(0)
        cv2.destroyAllWindows()