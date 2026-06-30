import tkinter as tk
from tkinter import ttk
import cv2
from PIL import Image, ImageTk
import threading
import sys

# Vì đã ở chung một thư mục nên gọi nhau cực kỳ đơn giản và chuẩn xác:
import a3_final 

class ScadaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("HUST SCADA - Giao Dien Dieu Khien Trung Tam")
        self.root.geometry("1150x620")
        self.root.configure(bg="#F4F6F7")
        self.root.resizable(False, False)

        # Thiết lập style tổng thể giống hình mẫu
        self.style = ttk.Style()
        self.style.theme_use('clam')

        # Thiết kế giao diện chia làm 2 cột chính (Trái: Camera & Control | Phải: Giám sát khay)
        self.create_widgets()

        # Khởi động luồng quét cập nhật giao diện (Mỗi 30ms)
        self.update_gui_loop()

    def create_widgets(self):
        # ----------------------------------------------------
        # CỘT TRÁI: KHU VỰC CAMERA VÀ NÚT NHẤN KHỞI ĐỘNG HỆ THỐNG
        # ----------------------------------------------------
        left_frame = tk.Frame(self.root, bg="#F4F6F7")
        left_frame.place(x=20, y=20, width=540, height=580)

        # Khung chứa Camera (Màn hình đen lúc chưa chạy)
        self.video_label = tk.Label(
            left_frame,
            text="CAMERA CHƯA KHỞI ĐỘNG\n(Ấn START để bắt đầu)",
            font=("Helvetica", 14, "bold"),
            fg="white",
            bg="#1E1E1E",
            justify="center"
        )
        self.video_label.place(x=0, y=0, width=540, height=440)

        # Nút START SYSTEM (Màu xanh lá)
        self.btn_start = tk.Button(
            left_frame,
            text="START SYSTEM",
            font=("Helvetica", 12, "bold"),
            bg="#2ECC71",
            fg="white",
            activebackground="#27AE60",
            activeforeground="white",
            bd=0,
            command=self.start_system
        )
        self.btn_start.place(x=0, y=460, width=260, height=55)

        # Nút STOP SYSTEM (Màu đỏ)
        self.btn_stop = tk.Button(
            left_frame,
            text="STOP SYSTEM",
            font=("Helvetica", 12, "bold"),
            bg="#E74C3C",
            fg="white",
            activebackground="#C0392B",
            activeforeground="white",
            bd=0,
            command=self.stop_system
        )
        self.btn_stop.place(x=280, y=460, width=260, height=55)

        # ----------------------------------------------------
        # CỘT PHẢI: KHU VỰC GIÁM SÁT KHAY CHỨA SẢN PHẨM
        # ----------------------------------------------------
        right_frame = tk.Frame(self.root, bg="white", bd=1, relief="solid")
        right_frame.place(x=580, y=20, width=540, height=580)

        # Tiêu đề Giám sát khay chứa
        lbl_title = tk.Label(
            right_frame,
            text="GIÁM SÁT KHAY CHỨA SẢN PHẨM",
            font=("Helvetica", 16, "bold"),
            bg="white",
            fg="#1B3A4B"
        )
        lbl_title.place(x=20, y=30, width=500, height=40)

        # Banner Chế độ vận hành
        lbl_mode = tk.Label(
            right_frame,
            text="CHẾ ĐỘ VẬN HÀNH: TỰ ĐỘNG",
            font=("Helvetica", 12, "bold"),
            bg="#2980B9",
            fg="white"
        )
        lbl_mode.place(x=20, y=90, width=500, height=45)

        # Hiển thị số lượng phôi trong khay
        self.lbl_counter = tk.Label(
            right_frame,
            text="Số lượng trong khay: 0 / 4 phôi",
            font=("Helvetica", 13),
            bg="white",
            fg="#555555"
        )
        self.lbl_counter.place(x=20, y=170, width=500, height=30)

        # Tạo 4 ô hiển thị vị trí phôi (Vị trí 1 -> 4) hình chữ nhật đứt nét/viền xám
        self.slot_widgets = []
        slot_width = 110
        slot_height = 140
        start_x = 20
        gap_x = 20

        for i in range(4):
            # Khung bao bọc mỗi ô vị trí
            slot_box = tk.Frame(right_frame, bg="#F8F9F9", bd=1, relief="solid")
            slot_box.place(x=start_x + i * (slot_width + gap_x), y=230, width=slot_width, height=slot_height)

            # Nội dung text bên trong ô
            lbl_slot = tk.Label(
                slot_box,
                text=f"Vị trí {i + 1}\n\n[ TRỐNG ]",
                font=("Helvetica", 11, "bold"),
                bg="#F8F9F9",
                fg="#7F8C8D",
                justify="center"
            )
            lbl_slot.pack(expand=True, fill="both")
            self.slot_widgets.append(lbl_slot)

        # Nút RESET KHAY CHỨA (Màu xanh đen ở dưới cùng)
        btn_reset = tk.Button(
            right_frame,
            text="RESET KHAY CHỨA",
            font=("Helvetica", 12, "bold"),
            bg="#34495E",
            fg="white",
            activebackground="#2C3E50",
            activeforeground="white",
            bd=0,
            command=self.reset_tray
        )
        btn_reset.place(x=20, y=410, width=500, height=45)

    def start_system(self):
        """Bật hệ thống, chạy ngầm file a3_final.py"""
        if not a3_final.system_running:
            print("Đang khởi động hệ thống camera & robot...")
            self.video_label.configure(text="Đang kết nối Robot và Camera...")

            # Khởi chạy luồng core xử lý của bạn
            self.backend_thread = threading.Thread(target=a3_final.run_system)
            self.backend_thread.daemon = True
            self.backend_thread.start()

    def stop_system(self):
        """Dừng hệ thống camera và đưa màn hình về trạng thái chờ"""
        a3_final.system_running = False
        self.video_label.configure(
            image="",
            text="CAMERA CHƯA KHỞI ĐỘNG\n(Ấn START để bắt đầu)",
            bg="#1E1E1E"
        )
        print("Đã dừng hệ thống.")

    def reset_tray(self):
        """Reset chỉ số đếm khôi về 0"""
        a3_final.Vi_tri = 0
        print("Đã reset khay chứa sản phẩm về ô số 0.")

    def update_gui_loop(self):
        """Hàm cập nhật giao diện liên tục từ dữ liệu luồng ngầm"""
        # 1. Cập nhật hình ảnh từ Camera lên màn hình giao diện SCADA
        if a3_final.system_running and a3_final.latest_frame is not None:
            try:
                # Chuyển đổi định dạng ảnh từ OpenCV sang định dạng tương thích Tkinter
                cv_img = cv2.cvtColor(a3_final.latest_frame, cv2.COLOR_BGR2RGB)
                pil_img = Image.fromarray(cv_img)
                # Resize ảnh cho vừa khít khung hiển thị (540x440)
                pil_img = pil_img.resize((540, 440), Image.Resampling.LANCZOS)

                img_tk = ImageTk.PhotoImage(image=pil_img)
                self.video_label.img_tk = img_tk
                self.video_label.configure(image=img_tk)
            except Exception as e:
                print(f"Lỗi render camera: {e}")

        # 2. Cập nhật số lượng phôi và các trạng thái ô chứa 1, 2, 3, 4
        if a3_final.system_running:
            vi_tri_hien_tai = a3_final.Vi_tri

            # Logic: vi_tri_hien_tai cho biết ô tiếp theo robot sẽ thả phôi vào.
            # Ví dụ: Vi_tri = 2 tức là đã thả đầy ô 1 và ô 2 (Tổng số lượng = 2 phôi trong khay)
            self.lbl_counter.configure(text=f"Số lượng trong khay: {vi_tri_hien_tai} / 4 phôi")

            for idx in range(4):
                if idx < vi_tri_hien_tai:
                    # Nếu ô này đã được xếp phôi vào: đổi màu nền sang xanh sáng, chữ ĐẦY
                    self.slot_widgets[idx].master.configure(bg="#D4EFDF")  # Nền xanh lục nhạt
                    self.slot_widgets[idx].configure(
                        text=f"Vị trí {idx + 1}\n\n[ ĐẦY ]",
                        bg="#D4EFDF",
                        fg="#27AE60"
                    )
                else:
                    # Nếu ô chưa có phôi: giữ màu xám mặc định TRỐNG
                    self.slot_widgets[idx].master.configure(bg="#F8F9F9")
                    self.slot_widgets[idx].configure(
                        text=f"Vị trí {idx + 1}\n\n[ TRỐNG ]",
                        bg="#F8F9F9",
                        fg="#7F8C8D"
                    )
        else:
            # Trạng thái ban đầu khi chưa nhấn Start System
            self.lbl_counter.configure(text="Số lượng trong khay: 0 / 4 phôi")
            for idx in range(4):
                self.slot_widgets[idx].master.configure(bg="#F8F9F9")
                self.slot_widgets[idx].configure(text=f"Vị trí {idx + 1}\n\n[ TRỐNG ]", bg="#F8F9F9", fg="#7F8C8D")

        # Đệ quy gọi lại chính nó sau mỗi 30ms (Tương đương tốc độ quét SCADA thông thường)
        self.root.after(30, self.update_gui_loop)


if __name__ == "__main__":
    root = tk.Tk()
    app = ScadaApp(root)


    # Đảm bảo tắt hẳn các tiến trình ngầm của robot/camera khi bấm nút đóng cửa sổ X
    def on_closing():
        a3_final.system_running = False
        root.destroy()
        sys.exit()


    root.protocol("WM_DELETE_WINDOW", on_closing)
    root.mainloop()