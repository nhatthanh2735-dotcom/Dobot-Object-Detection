import cv2
import numpy as np
import yaml
from read import load_calibration

video = cv2.VideoCapture(1, cv2.CAP_DSHOW)

mtx, dist = load_calibration("calibration_params.yml")

pts_img = []


pts_real = [
    [57.10, -310.21],   # Điểm số 1 
    [27.6, -310.21],  # Điểm số 2 
    [-1.9, -310.21], # Điểm số 3 
    [-31.4, -310.21], # Điểm số 4
    [-60.9, -310.21],  # Điểm số 5
    [57.10, -251.21], # Điểm số 6
    [27.6, -251.21],   # Điểm số 7
    [-1.9, -251.21],  # Điểm số 8 
    [-31.4, -251.21], # Điểm số 9 
    [-60.9, -251.21], # Điểm số 10
    [57.10, -192.21],  # Điểm số 11
    [27.6, -192.21], # Điểm số 12
    [-1.9, -192.21],   # Điểm số 13
    [-31.4, -192.21],  # Điểm số 14
    [-60.9, -192.21], # Điểm số 15
    [57.10, -280.71], # Điểm số 16
    [27.6, -280.71],  # Điểm số 17
    [-1.9, -280.71], # Điểm số 18
]

H = None
test_points = [] # Danh sách lưu các điểm click test mm sau đó

def mouse(event, x, y, flags, param):
    global pts_img, H, test_points

    if event == cv2.EVENT_LBUTTONDOWN:
        # ---- GIAI ĐOẠN 1: CHỌN 18 ĐIỂM ĐỂ TÍNH HOMOGRAPHY ----
        if len(pts_img) < 18:
            pts_img.append([x, y])
            print(f"Đã chọn điểm số {len(pts_img)} [Pixel]: ({x},{y})")

            if len(pts_img) == 18:
                pts_img_np = np.array(pts_img, dtype=np.float32)
                pts_real_np = np.array(pts_real, dtype=np.float32)

                # Tính toán ma trận đồng nhất H
                H, _ = cv2.findHomography(pts_img_np, pts_real_np)

                print("\n==========================================")
                print("ĐÃ TẠO MA TRẬN H THÀNH CÔNG:")
                print(H)
                print("==========================================\n")

                # ===== LƯU FILE =====
                data = {
                    "H": H.tolist()
                }
                with open("homography.yml", "w") as f:
                    yaml.dump(data, f)
                print("Đã lưu homography.yml thành công!")
                print("BÂY GIỜ BẠN CÓ THỂ CLICK BẤT KỲ ĐỂ XEM TỌA ĐỘ MM.\n")
                
        # ---- GIAI ĐOẠN 2: CLICK ĐỂ KIỂM TRA TỌA ĐỘ MM THỰC TẾ ----
        else:
            if H is not None:
                # Chuyển đổi điểm click chuột (Pixel) sang mm bằng ma trận H
                pt_pixel = np.array([[[x, y]]], dtype=np.float32)
                pt_real = cv2.perspectiveTransform(pt_pixel, H)[0][0]
                
                x_mm = round(pt_real[0], 1)
                y_mm = round(pt_real[1], 1)
                
                # Lưu vào danh sách để vẽ lên màn hình
                test_points.append(((x, y), (x_mm, y_mm)))
                
                # In ra terminal
                print(f"[TEST MM] Click tại Pixel ({x}, {y}) -> Tọa độ thực: X = {x_mm} mm | Y = {y_mm} mm")

cv2.namedWindow("Image")
cv2.setMouseCallback("Image", mouse)

while True:
    ret, frame = video.read()
    if not ret:
        break

    undistorted = cv2.undistort(frame, mtx, dist)
    undistorted = cv2.resize(undistorted, (800, 600))
    display = undistorted.copy()

    # 1. Vẽ 4 điểm mốc ban đầu (Màu Đỏ) và ĐÁNH SỐ TỪ 1 ĐẾN 4
    for idx, p in enumerate(pts_img):
        # Vẽ chấm tròn đỏ tại tâm điểm click
        cv2.circle(display, tuple(p), 5, (0, 0, 255), -1)
        # Ghi số thứ tự 1, 2, 3, 4 màu VÀNG chanh nét đậm cho dễ nhìn
        cv2.putText(display, 
                    str(idx + 1), 
                    (p[0] + 8, p[1] + 5), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)

    # 2. Vẽ các điểm test tọa độ sau đó (Màu Xanh Dương) kèm chữ số mm
    for idx, (pixel_pos, mm_pos) in enumerate(test_points):
        cv2.circle(display, pixel_pos, 4, (255, 0, 0), -1)
        # Ghi tọa độ mm ngay cạnh điểm click
        cv2.putText(display, 
                    f"({mm_pos[0]},{mm_pos[1]}) mm", 
                    (pixel_pos[0] + 8, pixel_pos[1] - 5), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 50, 50), 1)

    cv2.imshow("Image", display)

    if cv2.waitKey(1) & 0xFF == 27:  # Nhấn ESC để thoát
        break

cv2.destroyAllWindows()