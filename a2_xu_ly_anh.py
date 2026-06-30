import cv2
import numpy as np
from pathlib import Path    
from read import load_calibration, load_homography

_SCRIPT_DIR = Path(__file__).resolve().parent
CALIB_FILE = _SCRIPT_DIR / "calibration_params.yml"
HOMOGRAPHY_FILE = _SCRIPT_DIR / "homography.yml"

video = cv2.VideoCapture(1, cv2.CAP_DSHOW)

# ====== ĐỌC THÔNG SỐ CALIB VÀ HOMOGRAPHY ======
mtx, dist = load_calibration(str(CALIB_FILE))
H = load_homography(str(HOMOGRAPHY_FILE))

# ====== WINDOW ======
cv2.namedWindow("Image")

clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
kernel_small = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
kernel_large = cv2.getStructuringElement(cv2.MORPH_RECT, (7, 7))

# ====== THÔNG SỐ PHÔI CẦN LỌC ======
chieu_dai = 51  # mm
chieu_rong = 20   # mm
TOL = 3         # ±5 mm

# ====== CẤU HÌNH BỘ LỌC CHỐNG NHẢY TỌA ĐỘ (DEADBAND) ======
# Ngưỡng mm: Nếu vật thể dịch chuyển <= ngưỡng này so với frame trước, giữ nguyên tọa độ
saiso_mm = 1.5  
# Ngưỡng góc: Nếu góc quay thay đổi <= ngưỡng này, giữ nguyên góc cũ
saiso_do = 2.0   

# Từ điển lưu trữ tọa độ ổn định của frame trước đó
# Cấu trúc: { id_vat_the: [last_x, last_y, last_angle] }
chong_nhieu = {}

# ====== LOOP ======
while True:
    ret, frame = video.read()
    if not ret:
        print("k hien thi video")
        break

    # ====== XỬ LÝ ẢNH ======
    undistorted = cv2.undistort(frame, mtx, dist)
    undistorted = cv2.resize(undistorted, (800, 600))
    display = undistorted.copy()

    gray = cv2.cvtColor(undistorted, cv2.COLOR_BGR2GRAY)
    gray_enhanced = clahe.apply(gray)
    v_blur = cv2.GaussianBlur(gray_enhanced, (5, 5), 0)

    _, thresh = cv2.threshold(v_blur, 145, 255, cv2.THRESH_BINARY)

    thresh = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel_small, iterations=1)
    thresh = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel_large, iterations=1)

    # ROI
    mask_roi = np.zeros_like(thresh)
    mask_roi[40:560, 20:780] = 255
    thresh = cv2.bitwise_and(thresh, mask_roi)

    cv2.imshow("Debug Thresh", thresh)

    contours, _ = cv2.findContours(
        thresh,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    detected_count = 0
    # Tạo một từ điển tạm thời để lưu tọa độ của frame hiện tại sau khi lọc nhiễu
    current_frame_coords = {}

    for cnt in contours:
        area_pixel = cv2.contourArea(cnt)
        if area_pixel < 5:
            continue

        rect = cv2.minAreaRect(cnt)
        (cx, cy), (rw, rh), angle = rect

        if min(rw, rh) == 0:
            continue

        # ====== TÍNH KÍCH THƯỚC THỰC ======
        box_pixels = cv2.boxPoints(rect)

        length_mm = 0
        width_mm = 0

        if H is not None:
            box_pixels_reshaped = np.array(
                [box_pixels],
                dtype=np.float32
            )

            box_mm = cv2.perspectiveTransform(
                box_pixels_reshaped,
                H
            )[0]

            side1_mm = np.linalg.norm(
                box_mm[0] - box_mm[1]
            )

            side2_mm = np.linalg.norm(
                box_mm[1] - box_mm[2]
            )

            length_mm = max(side1_mm, side2_mm)
            width_mm = min(side1_mm, side2_mm)

        # ====== LỌC PHÔI 55x20 ±5 mm ======
        if not (
            abs(length_mm - chieu_dai) <= TOL
            and
            abs(width_mm - chieu_rong) <= TOL
        ):
            continue

        # ====== CHUẨN HÓA GÓC ======
        if rw < rh:
            corrected_angle = angle + 90.0
        else:
            corrected_angle = angle

        if corrected_angle > 90.0:
            corrected_angle -= 180.0
        elif corrected_angle < -90.0:
            corrected_angle += 180.0

        curr_angle = round(corrected_angle)

        # ====== TỌA ĐỘ THỰC THÔ (CHƯA LỌC NHIỄU) ======
        curr_x = 0
        curr_y = 0

        if H is not None:
            pt_center = np.array(
                [[[cx, cy]]],
                dtype=np.float32
            )

            real_center = cv2.perspectiveTransform(
                pt_center,
                H
            )[0][0]

            curr_x = round(real_center[0])
            curr_y = round(real_center[1])

        detected_count += 1
        # Gán ID tạm thời dựa trên thứ tự tìm thấy vật thể trong frame
        obj_id = detected_count 

        # ====== THUẬT TOÁN ĐÈN NỀN CHẾT (DEADBAND) ĐỂ ỔN ĐỊNH TỌA ĐỘ ======
        if obj_id in chong_nhieu:
            prev_x, prev_y, prev_angle = chong_nhieu[obj_id]
            
            # Tính khoảng cách Euclidean dịch chuyển giữa 2 frame
            spatial_distance = np.sqrt((curr_x - prev_x)**2 + (curr_y - prev_y)**2)
            
            # Nếu khoảng cách nhỏ hơn ngưỡng cấu hình (ví dụ 1.5mm), giữ nguyên tọa độ cũ
            if spatial_distance <= saiso_mm:
                curr_x = prev_x
                curr_y = prev_y
                
            # Kiểm tra và làm mượt góc quay
            if abs(curr_angle - prev_angle) <= saiso_do:
                curr_angle = prev_angle

        # Lưu lại tọa độ (đã làm mượt hoặc giữ nguyên) vào bộ nhớ tạm frame này
        current_frame_coords[obj_id] = [curr_x, curr_y, curr_angle]

        # ====== IN THÔNG TIN RA CONSOLE ======
        print(
            f"[Vật thể {detected_count}] "
            f"X={curr_x} mm | "
            f"Y={curr_y} mm | "
            f"R={curr_angle}° | "
            
        )

        # ====== HIỂN THỊ LÊN MÀN HÌNH ======
        box_draw = np.int32(box_pixels)

        cv2.drawContours(
            display,
            [box_draw],
            0,
            (0, 255, 0),
            2
        )

        cv2.circle(
            display,
            (int(cx), int(cy)),
            4,
            (255, 0, 255),
            -1
        )

        cv2.putText(
            display,
            f"X:{curr_x} Y:{curr_y} R:{curr_angle}",
            (int(cx) - 75, int(cy) - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.45,
            (0, 0, 255),
            2
        )

    # Cập nhật trạng thái bộ nhớ từ frame tạm thời sang bộ nhớ chính
    chong_nhieu = current_frame_coords

    if detected_count > 0:
        print(
            "--------------------------------------------------------------"
        )

    cv2.imshow("Image", display)

    if cv2.waitKey(1) & 0xFF == 27:
        break

video.release()
cv2.destroyAllWindows()