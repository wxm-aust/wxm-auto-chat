import cv2
import numpy as np
import mss
import json

class ScreenCapture:
    def __init__(self):
        config_path = "../config/config.json"
        self.sct = mss.MSS()
        self.roi1 = self._load_config(config_path,'roi1') if config_path else None
        self.roi2 = self._load_config(config_path, 'roi2') if config_path else None

    def _load_config(self, config_path: str, para: str) -> dict:
        """加载配置文件"""
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
        return config.get(para, {})

    def capture_roi(self,para: int) -> np.ndarray:
        """截取ROI的画面"""
        if para == 1:
            roi = {
                "left" : self.roi1.get('x',0),
                "top" : self.roi1.get('y', 0),
                "width" : self.roi1.get('width', 0),
                "height" : self.roi1.get('height', 0)
            }
        if para == 2:
            roi = {
                "left": self.roi2.get('x', 0),
                "top": self.roi2.get('y', 0),
                "width": self.roi2.get('width', 0),
                "height": self.roi2.get('height', 0)
            }
        screenshot = self.sct.grab(roi)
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
        img = capture.capture_roi(2)
        cv2.imshow("img", img)
        cv2.waitKey(0)
        cv2.destroyAllWindows()