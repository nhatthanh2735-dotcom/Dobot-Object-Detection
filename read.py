import yaml
import numpy as np
from pathlib import Path

def load_calibration(path):
    # Đọc trực tiếp từ đường dẫn tuyệt đối do file main truyền sang
    with open(path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)

    mtx = np.array(data["camera_matrix"], dtype=np.float32)
    dist = np.array(data["dist_coeff"], dtype=np.float32)

    return mtx, dist

def load_homography(path1):
    # Đọc trực tiếp từ đường dẫn tuyệt đối do file main truyền sang
    with open(path1, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)

    H = np.array(data["H"], dtype=np.float32)

    return H