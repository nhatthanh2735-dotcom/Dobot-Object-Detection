import threading
import cv2
import numpy as np
import re
from pathlib import Path
from time import sleep, time
from dobot_api import DobotApiDashboard, DobotApi, DobotApiMove, MyType, alarmAlarmJsonFile
from read import load_calibration, load_homography

# ==========================================
# CẤU HÌNH ĐƯỜNG DẪN & ĐỌC FILE CALIB CAMERA
# ==========================================
_SCRIPT_DIR = Path(__file__).resolve().parent
CALIB_FILE = _SCRIPT_DIR / "calibration_params.yml"
HOMOGRAPHY_FILE = _SCRIPT_DIR / "homography.yml"

mtx, dist = load_calibration(str(CALIB_FILE))
H = load_homography(str(HOMOGRAPHY_FILE))


# --- Thêm các biến này vào ĐẦU file all.py ---
system_running = False  # Biến kiểm tra trạng thái chạy của hệ thống
latest_frame = None     # Biến lưu trữ khung hình camera hiện tại (OpenCV frame)
Vi_tri = 0              # Biến lưu vị trí/số lượng phôi trong khay

def run_system():
    """
    Hàm này dùng để chạy luồng chính của bạn (vòng lặp camera, xử lý ảnh, TCP/IP...)
    Bạn cần đưa logic vòng lặp xử lý chính của file all.py vào trong hàm này.
    """
    global system_running, latest_frame, Vi_tri
    system_running = True

# ====== CẤU HÌNH ĐẦU VÀO/RA IO ROBOT ======
SENSOR_DI_01 = 1  
VACUUM_DO_01 = 1   
CONVEYOR_DO_02 = 2 
# ====== THÔNG SỐ PHÔI CẦN LỌC ======
Chieu_dai = 51  # mm
Chieu_rong = 22   # mm
TOL = 4             # mm

# ====== CẤU HÌNH BỘ LỌC CHỐNG NHẢY TỌA ĐỘ (DEADBAND) ======
DEADBAND_DIST = 1.5  
DEADBAND_ANG = 2.0  
last_printed_coords = {}

# ====== TẬP HỢP CÁC Ô THẢ PHÔI (PALLET) ======
Tray = [
    [358.49, 15.69, 0.0],   # Ô số 0 (Điểm D)
    [358.49, 40.69, 0.0],   # Ô số 1 (Điểm E)
    [358.49, 65.69, 0.0],  # Ô số 2 (Điểm F)
    [358.49, 90.69, 0.0],   # Ô số 3 (Điểm G)
    [358.49, 115.69, 0.0]
]
vitri = 0  

# ==========================================
# BIẾN TOÀN CỤC & LUỒNG DOBOT MG400
# ==========================================
current_actual = None
algorithm_queue = None
enableStatus_robot = None
robotErrorState = False
globalLockValue = threading.Lock()

current_di_state = [0] * 32  
toa_do = None  
job_lock = threading.Lock()
robot_dang_ban = False 

def ConnectRobot():
    try:
        ip = "192.168.1.6"
        dashboardPort = 29999
        movePort = 30003
        feedPort = 30004
        print("Connecting...")
        dashboard = DobotApiDashboard(ip, dashboardPort)
        move = DobotApiMove(ip, movePort)
        feed = DobotApi(ip, feedPort)
        print(">.<Connection successful>!<")
        return dashboard, move, feed
    except Exception as e:
        print(": (Connection failed:(")
        raise e

def RunPoint(move: DobotApiMove, point_list: list):
    move.MovL(point_list[0], point_list[1], point_list[2], point_list[3])

def RunPointJoint(move: DobotApiMove, point_list: list):
    move.MovJ(point_list[0], point_list[1], point_list[2], point_list[3])

def GetFeed(feed: DobotApi):
    global current_actual, algorithm_queue, enableStatus_robot, robotErrorState, current_di_state
    hasRead = 0
    while True:
        try:
            data = bytes()
            while hasRead < 1440:
                temp = feed.socket_dobot.recv(1440 - hasRead)
                if len(temp) > 0:
                    hasRead += len(temp)
                    data += temp
            hasRead = 0
            feedInfo = np.frombuffer(data, dtype=MyType)
            if hex((feedInfo['test_value'][0])) == '0x123456789abcdef':
                globalLockValue.acquire()
                current_actual = feedInfo["tool_vector_actual"][0]
                algorithm_queue = feedInfo['isRunQueuedCmd'][0]
                enableStatus_robot = feedInfo['EnableStatus'][0]
                robotErrorState = feedInfo['ErrorStatus'][0]
                
                di_inputs = feedInfo['digital_input_bits'][0]
                for i in range(32):
                    current_di_state[i] = (di_inputs >> i) & 1
                    
                globalLockValue.release()
        except Exception:
            pass
        sleep(0.001)

def WaitArrive(point_list):
    while True:
        is_arrive = True
        globalLockValue.acquire()
        if current_actual is not None:
            for index in range(4):
                if (abs(current_actual[index] - point_list[index]) > 1):
                    is_arrive = False
            if is_arrive:
                globalLockValue.release()
                return
        globalLockValue.release()  
        sleep(0.001)

def ClearRobotError(dashboard: DobotApiDashboard):
    global robotErrorState
    dataController, dataServo = alarmAlarmJsonFile()
    while True:
        globalLockValue.acquire()
        if robotErrorState:
            numbers = re.findall(r'-?\d+', dashboard.GetErrorID())
            numbers = [int(num) for num in numbers]
            if (numbers[0] == 0):
                if (len(numbers) > 1):
                    for i in numbers[1:]:
                        alarmState = False
                        if i == -2:
                            print("Robot alarm: collision ", i)
                            alarmState = True
                        if alarmState: continue                
                        for item in dataController:
                            if i == item["id"]:
                                print("Robot alarm Controller errorid", i, item["en"]["description"])
                                alarmState = True
                                break 
                        if alarmState: continue
                        for item in dataServo:
                            if i == item["id"]:
                                print("Robot alarm Servo errorid", i, item["en"]["description"])
                                break  
                    choose = input("Enter 1 to clear the error and continue running: ")     
                    if int(choose) == 1:
                        dashboard.ClearError()
                        sleep(0.01)
                        dashboard.Continue()
        else:  
            if enableStatus_robot is not None and algorithm_queue is not None:
                if int(enableStatus_robot[0]) == 1 and int(algorithm_queue[0]) == 0:
                    dashboard.Continue()
        globalLockValue.release()
        sleep(10)

def SetVacuum(dashboard: DobotApiDashboard, on: bool):
    val = 1 if on else 0
    dashboard.DO(VACUUM_DO_01, val)

def SetConveyor(dashboard: DobotApiDashboard, on: bool):
    val = 1 if on else 0
    dashboard.DO(CONVEYOR_DO_02, val)


# =======================================================
# LUỒNG XỬ LÝ DI CHUYỂN ROBOT (TÍCH HỢP ĐỔI KHAY TỰ ĐỘNG)
# =======================================================
def RobotMoveLoop(move: DobotApiMove, dashboard: DobotApiDashboard):
    global toa_do, robot_dang_ban, vitri
    point_s1 = [90.05, 373.23, 50.0, 0.0]
    point_s2 = [90.05, 373.23, -140.62, 0.0]
    point_s3 = [358.49, 65.69, 0, 0.0]        
    point_s4 = [358.49, 65.69, 50.0, 0.0] 
    print("ĐANG CHUẨN BỊ CẤP KHAY BAN ĐẦU")
    RunPoint(move, point_s1)
    WaitArrive(point_s1)
    RunPoint(move, point_s2)
    WaitArrive(point_s2)
    SetVacuum(dashboard,on = True)
    sleep(0.5)
    RunPoint(move, point_s1)
    WaitArrive(point_s1)
    RunPoint(move, point_s4)
    WaitArrive(point_s4)
    RunPoint(move, point_s3)
    WaitArrive(point_s3)
    SetVacuum(dashboard,on = False)
    sleep(0.5)
    RunPoint(move, point_s4)
    WaitArrive(point_s4)
    print("HỆ THỐNG CHUẨN BỊ ĐÃ SẴN SÀNG")
    while True:
        job_coords = None
        
        job_lock.acquire()
        if toa_do is not None:
            job_coords = toa_do
            toa_do = None  
            robot_dang_ban = True     
        job_lock.release()

        if job_coords is not None:
            tx, ty, tr = job_coords  
            
            drop_x = Tray[vitri][0]
            drop_y = Tray[vitri][1]
            drop_z = Tray[vitri][2]
            
            point_a  = [tx, ty, 20.0, 0.0]        
            point_c  = [tx, ty, -59.47, 0.0]       
            point_a1 = [tx, ty, 20.0, 0.0]        
            
            point_b_fixed = [drop_x, drop_y, drop_z + 20.0, 0.0]  
            point_b_rotate = [drop_x, drop_y, drop_z + 20.0, float(tr)] 
            point_d  = [drop_x, drop_y, drop_z, float(tr)]        
            
            print(f"\n--- BẮT ĐẦU CHU KỲ PHÔI MỚI (Xếp vào Ô số {vitri}) ---")
            
            RunPoint(move, point_a); WaitArrive(point_a)
            RunPoint(move, point_c); WaitArrive(point_c)
            
            print("[IO_CONTROL] -> BẬT giác hút gắp phôi.")
            SetVacuum(dashboard, on=True); sleep(0.5) 
            
            RunPoint(move, point_a1); WaitArrive(point_a1)
            
            RunPoint(move, point_b_fixed); WaitArrive(point_b_fixed)
            RunPoint(move, point_b_rotate); WaitArrive(point_b_rotate)
            RunPoint(move, point_d); WaitArrive(point_d)
            
            print("[IO_CONTROL] -> TẮT giác hút thả phôi.")
            SetVacuum(dashboard, on=False); sleep(0.5) 
            
            RunPoint(move, point_b_fixed); WaitArrive(point_b_fixed)
            print(f"--- HOÀN THÀNH CHU KỲ PHÔI Ô SỐ {vitri} ---")
            
            # Chuyển chỉ số sang ô tiếp theo (0 -> 1 -> 2 -> 3 -> 0)
            vitri = (vitri + 1) % 5  

            # =======================================================
            # KIỂM TRA ĐẦY KHAY (5 Ô) -> KÍCH HOẠT CHU TRÌNH ĐỔI KHAY
            # =======================================================
            if vitri == 0:
                print("\n=======================================================")
                print("-> [HỆ THỐNG] Khay đầy phôi! Khởi động quy trình dọn khay và đổi khay mới...")
                print("=======================================================")
                
                # Định nghĩa các tọa độ khay
                M = [90.05, 373.23, -165, 0.0]           # Vị trí đống khay mới chờ gắp
                N_M = [90.05, 373.23, 50.0, 0.0]      # Cao độ an toàn trên đống khay mới
                P = [358.49, 65.69, 0, 0.0]        # Vị trí làm việc (bàn thả khay)
                N_P = [358.49, 65.69, 50.0, 0.0]     # Cao độ an toàn trên bàn thả khay

                # Bước 1: Rút cánh tay robot về vùng an toàn trước để tránh va quệt với khay khi di chuyển hành trình dài
                print(f"-> [ROBOT KHAY] 1. Di chuyển tay robot về vùng an toàn N_M: {N_M}")
                RunPointJoint(move, N_M); WaitArrive(N_M); sleep(0.2)

                # Bước 2: BẬT BĂNG TẢI DO_02 ĐỂ ĐẨY KHAY ĐẦY ĐI
                print("-> [HỆ THỐNG] 2. BẬT băng tải (DO_02) để vận chuyển khay đầy đi nơi khác...")
                SetConveyor(dashboard, on=True)
                sleep(6.5)  # Thời gian bật băng tải để đẩy khay đi khuất (Bạn có thể sửa thành 3.0s, 4.0s... tùy tốc độ thực tế)
                
                # Tắt băng tải sau khi đã đẩy đi xong
                SetConveyor(dashboard, on=False)
                print("-> [HỆ THỐNG] Đã dọn xong khay cũ. TẮT băng tải (DO_02).")
                sleep(0.5)

                # Bước 3: Tiến hành chu trình gắp khay mới như bình thường
                print(f"-> [ROBOT KHAY] 3. Hạ xuống điểm M tiếp cận khay mới: {M}")
                RunPoint(move, M); WaitArrive(M)
                
                print("-> [IO_CONTROL] 4. BẬT giác hút gắp giữ khay mới...")
                SetVacuum(dashboard, on=True); sleep(0.8)
                
                print(f"-> [ROBOT KHAY] 5. Nhấc khay lên điểm an toàn N_M: {N_M}")
                RunPoint(move, N_M); WaitArrive(N_M)
                
                print(f"-> [ROBOT KHAY] 6. Di chuyển ngang khay sang điểm an toàn bàn thả N_P: {N_P}")
                RunPointJoint(move, N_P); WaitArrive(N_P)
                
                print(f"-> [ROBOT KHAY] 7. Hạ thẳng đứng đặt khay xuống vị trí P: {P}")
                RunPoint(move, P); WaitArrive(P)
                
                print("-> [IO_CONTROL] 8. TẮT giác hút thả khay.")
                SetVacuum(dashboard, on=False); sleep(0.5)
                
                print(f"-> [ROBOT KHAY] 9. Rút tay robot lên cao độ an toàn N_P: {N_P}")
                RunPoint(move, N_P); WaitArrive(N_P)
                
                print("=======================================================")
                print("-> [HỆ THỐNG] Thay đổi khay thành công! Hệ thống sẵn sàng cho mẻ tiếp theo.")
                print("=======================================================\n")
                sleep(0.5)

            job_lock.acquire()
            robot_dang_ban = False
            job_lock.release()
            
        sleep(0.01)

# ==========================================
# LUỒNG CHÍNH - XỬ LÝ CAMERA (MAIN THREAD)
# ==========================================
if __name__ == '__main__':
    dashboard, move, feed = ConnectRobot()
    
    print("Enabling robot...")
    dashboard.EnableRobot()
    sleep(0.5) 
    print("Robot enabled :)")
    
    # Reset tắt toàn bộ IO lúc khởi động
    dashboard.DO(VACUUM_DO_01, 0)
    dashboard.DO(CONVEYOR_DO_02, 0)
    sleep(0.5)
    
    feed_thread = threading.Thread(target=GetFeed, args=(feed,))
    feed_thread.setDaemon(True)
    feed_thread.start()
    
    feed_thread1 = threading.Thread(target=ClearRobotError, args=(dashboard,))
    feed_thread1.setDaemon(True)
    feed_thread1.start()
    
    robot_thread = threading.Thread(target=RobotMoveLoop, args=(move, dashboard))
    robot_thread.setDaemon(True)
    robot_thread.start()
    
    sleep(1.0) 
    print("-> [HỆ THỐNG] Hệ thống sẵn sàng. Đang đợi tín hiệu từ cảm biến DI_01...")
    
    video = cv2.VideoCapture(1, cv2.CAP_DSHOW)
    cv2.namedWindow("Image")

    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    kernel_small = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    kernel_large = cv2.getStructuringElement(cv2.MORPH_RECT, (7, 7))

    tin_hieu_cb = False
    thoi_gian_xu_ly = 0.0
    xu_ly_anh = False

    while True:
        ret, frame = video.read()
        if not ret:
            print("k hien thi video")
            break

        undistorted = cv2.undistort(frame, mtx, dist)
        undistorted = cv2.resize(undistorted, (800, 600))
        display = undistorted.copy()

        globalLockValue.acquire()
        di_01_active = current_di_state[SENSOR_DI_01 - 1] == 1
        globalLockValue.release()

        if not robot_dang_ban:
            if di_01_active and not tin_hieu_cb:
                print("-> [CẢM BIẾN] Đã phát hiện vật! Đang đếm ngược 1 giây (Khung hình vẫn chạy)...")
                thoi_gian_xu_ly = time() + 1.0     
                tin_hieu_cb = True

            if tin_hieu_cb:
                if time() >= thoi_gian_xu_ly:
                    for _ in range(5):
                        video.read()
                    xu_ly_anh = True
                    tin_hieu_cb = False  
                    print("-> [CAMERA] Đã qua 1 giây! Đang xử lý ảnh tại vị trí mới...")
        else:
            tin_hieu_cb = False
            xu_ly_anh = False
            cv2.putText(display, f"ROBOT IS BUSY... DROP SLOT: {vitri}", (30, 40), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 165, 255), 2)

        if xu_ly_anh:
            xu_ly_anh = False 
            
            gray = cv2.cvtColor(undistorted, cv2.COLOR_BGR2GRAY)
            gray_enhanced = clahe.apply(gray)
            v_blur = cv2.GaussianBlur(gray_enhanced, (5, 5), 0)

            _, thresh = cv2.threshold(v_blur, 145, 255, cv2.THRESH_BINARY)
            thresh = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel_small, iterations=1)
            thresh = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel_large, iterations=1)

            mask_roi = np.zeros_like(thresh)
            mask_roi[40:560, 20:780] = 255
            thresh = cv2.bitwise_and(thresh, mask_roi)

            cv2.imshow("Debug Thresh", thresh)

            contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

            detected_count = 0
            current_frame_coords = {}
            found_target = False
            target_x, target_y, target_angle = 0, 0, 0

            for cnt in contours:
                area_pixel = cv2.contourArea(cnt)
                if area_pixel < 5:
                    continue

                rect = cv2.minAreaRect(cnt)
                (cx, cy), (rw, rh), angle = rect

                if min(rw, rh) == 0:
                    continue

                box_pixels = cv2.boxPoints(rect)
                length_mm, width_mm = 0, 0

                if H is not None:
                    box_pixels_reshaped = np.array([box_pixels], dtype=np.float32)
                    box_mm = cv2.perspectiveTransform(box_pixels_reshaped, H)[0]
                    side1_mm = np.linalg.norm(box_mm[0] - box_mm[1])
                    side2_mm = np.linalg.norm(box_mm[1] - box_mm[2])
                    length_mm = max(side1_mm, side2_mm)
                    width_mm = min(side1_mm, side2_mm)

                if not (abs(length_mm - Chieu_dai) <= TOL and abs(width_mm - Chieu_rong) <= TOL):
                    continue

                if rw < rh:
                    corrected_angle = angle + 90.0
                else:
                    corrected_angle = angle

                if corrected_angle > 90.0:
                    corrected_angle -= 180.0
                elif corrected_angle < -90.0:
                    corrected_angle += 180.0

                curr_angle = round(corrected_angle)

                curr_x, curr_y = 0, 0
                if H is not None:
                    pt_center = np.array([[[cx, cy]]], dtype=np.float32)
                    real_center = cv2.perspectiveTransform(pt_center, H)[0][0]
                    curr_x = round(real_center[0])
                    curr_y = round(real_center[1])

                detected_count += 1
                obj_id = detected_count 

                if obj_id in last_printed_coords:
                    prev_x, prev_y, prev_angle = last_printed_coords[obj_id]
                    spatial_distance = np.sqrt((curr_x - prev_x)**2 + (curr_y - prev_y)**2)
                    
                    if spatial_distance <= DEADBAND_DIST:
                        curr_x = prev_x
                        curr_y = prev_y
                    if abs(curr_angle - prev_angle) <= DEADBAND_ANG:
                        curr_angle = prev_angle

                current_frame_coords[obj_id] = [curr_x, curr_y, curr_angle]

                if not found_target:
                    target_x = curr_x
                    target_y = curr_y
                    target_angle = curr_angle  
                    found_target = True

                print(f"[Vật thể {detected_count}] X={curr_x} mm | Y={curr_y} mm | R={curr_angle}°")

                box_draw = np.int32(box_pixels)
                cv2.drawContours(display, [box_draw], 0, (0, 255, 0), 2)
                cv2.circle(display, (int(cx), int(cy)), 4, (255, 0, 255), -1)
                cv2.putText(display, f"X:{curr_x} Y:{curr_y} R:{curr_angle}", 
                            (int(cx) - 75, int(cy) - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 0, 255), 2)

            last_printed_coords = current_frame_coords

            if detected_count > 0:
                print("--------------------------------------------------------------")

            if found_target:
                job_lock.acquire()
                if toa_do is None:
                    toa_do = (target_x, target_y, target_angle)
                job_lock.release()

        cv2.imshow("Image", display)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    video.release()
    cv2.destroyAllWindows()