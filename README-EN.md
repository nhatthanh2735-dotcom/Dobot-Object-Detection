# Dobot Camera Calibration & Object Detection System

Dự án phát triển hệ thống tự động hóa tích hợp: Tính toán tọa độ mẫu calib camera, cấu hình ma trận chuyển đổi không gian (Matrix H), thuật toán xử lý ảnh nhận diện phôi và giao diện đồ họa điều khiển trực quan (GUI) dành cho robot Dobot MG400.

---

## 📌 Lời Tri Ân & Cảm Ơn (Acknowledgments)

Trước hết, tôi xin gửi lời cảm ơn chân thành và sâu sắc nhất đến đội ngũ kỹ sư, các nhà phát triển tại **Dobot** đã nghiên cứu, xây dựng và cung cấp bộ thư viện **Dobot TCP-IP 4Axis Python SDK** vô cùng mạnh mẽ và hoàn thiện. Sự hỗ trợ từ bộ SDK chính hãng này không chỉ đơn thuần là các dòng lệnh kết nối, mà còn cung cấp cơ chế giao tiếp socket mạng ổn định, giúp việc truyền nhận dữ liệu trạng thái, điều khiển các trục motor và servo của dòng robot Dobot MG400 trở nên mượt mà, chính xác và an toàn hơn rất nhiều. Nhờ có nền tảng vững chắc đó, dự án nghiên cứu tích hợp thị giác máy tính này mới có thể triển khai thực tế một cách thuận lợi.

* **Tài liệu tham khảo gốc:** Đối với những ai muốn tìm hiểu chuyên sâu về kiến trúc mạng, cấu hình địa chỉ IP tĩnh, cơ chế điều khiển robot qua các lệnh điều hướng API cơ bản hay cách đọc tọa độ dòng chảy dữ liệu thực thời, vui lòng truy cập và tham khảo kho lưu trữ chính thức của hãng tại: [Dobot TCP-IP 4Axis Python SDK Repository](https://github.com/Dobot-Arm/TCP-IP-4Axis-Python.git).

---

## 🚀 Hướng Dẫn Vận Hành Chi Tiết (Step-by-Step Deployment Guide)

Để hệ thống hoạt động chính xác từ khâu xử lý ảnh đến khâu gắp phôi thực tế của robot, vui lòng tuân thủ nghiêm ngặt và thực hiện tuần tự theo 5 bước chi tiết dưới đây:

### Bước 1: Thu Thập & Đồng Bộ Thông Số Cấu Hình Camera (Calibration)
1. **Tải công cụ hỗ trợ:** Truy cập vào kho lưu trữ phụ tại đường dẫn [Dobot-Camera-Calibration](https://github.com/nhatthanh2735-dotcom/Dobot-Camera-Calibration) để tải toàn bộ các file mã nguồn phục vụ việc tính toán sai số thấu kính.
2. **Chụp ảnh mẫu và tính toán:** Sử dụng file `chupanh.py` để chụp lại các bức ảnh bàn cờ mẫu calib từ webcam ở các góc độ khác nhau. Sau đó, chạy file tính toán dựa trên OpenCV để khử độ cong, độ méo của thấu kính. Kết quả thành công sẽ xuất ra một file dữ liệu cấu hình tên là `calibration_params.yml`.
3. **Đồng bộ mã nguồn chính:** Mở file `calibration_params.yml` vừa tạo, sao chép (copy) toàn bộ các thông số bên trong (như ma trận camera `camera_matrix` và hệ số biến dạng `dist_coeff`). Sau đó, mở dự án chính này ra và **dán đè (paste)** chính xác các giá trị đó vào phần cấu hình camera để đảm bảo hình ảnh đầu vào đã được nắn thẳng tuyệt đối.

### Bước 2: Thiết Lập Ma Trận Chuyển Đổi Không Gian (Matrix H)
*Mục đích của bước này là xây dựng ma trận đồng dạng để nội suy chính xác từ tọa độ điểm ảnh (Pixel) sang tọa độ thực tế của robot (Milimet).*
1. **Lấy điểm thực tế:** Mở file `a1_Solve_matrix_H.py`. Hãy điều khiển robot bằng tay hoặc qua phần mềm để lấy chính xác tọa độ thực tế của đúng **18 điểm mốc** phân bố đều trên khu vực làm việc (bàn phẳng) của robot. Ghi lại danh sách tọa độ $(X, Y)$ này.
2. **Khớp tọa độ ảnh:** Khởi chạy file `a1_Solve_matrix_H.py`. Một cửa sổ camera chứa hình ảnh bàn làm việc sẽ hiện lên. Bạn tiến hành dùng chuột **click lần lượt** vào đúng 18 vị trí điểm mốc trên màn hình hiển thị, đảm bảo thứ tự click phải trùng khớp hoàn toàn với thứ tự tọa độ thực tế bạn đã thu thập trước đó.
3. **Xuất ma trận:** Sau khi click đủ 18 điểm, thuật toán nội suy bình phương tối thiểu sẽ tự động tính toán và tạo ra file lưu trữ **Matrix H**. Từ lúc này, hệ thống đã có khả năng dịch chuyển bất kỳ pixel ảnh nào sang milimet thực tế.

### Bước 3: Tinh Chỉnh Thuật Toán Xử Lý Ảnh & Lọc Phôi
1. **Cấu hình thông số hình học:** Mở file `a2_xu_ly_anh.py`. Di chuyển xuống phân đoạn mã nguồn xử lý bộ lọc (Thresholding / Contour Detection).
2. **Tinh chỉnh bộ lọc:** Dựa trên kích thước hình học, diện tích (Area) và hình dáng thực tế của phôi mẫu cần gắp, bạn hãy tiến hành tinh chỉnh các thông số ngưỡng lọc cho phù hợp (Ví dụ: chiều dài, chiều rộng tối thiểu/tối đa, khoảng cách giữa các phôi). Bước này giúp camera loại bỏ hoàn toàn các vật thể nhiễu hoặc bóng đổ xung quanh khay chứa.
3. **Kiểm thử độc lập:** Chạy file `a2_xu_ly_anh.py` và quan sát màn hình hiện nét biên (Contour). Nếu hệ thống đã nhận diện, khoanh vùng và bắt đúng tâm của tất cả các phôi một cách ổn định, bạn mới có thể chuyển sang bước tiếp theo.

### Bước 4: Tích Hợp Hệ Thống Điều Khiển Robot Toàn Diện
1. **Đồng bộ thuật toán:** Mở file `a3_final.py`. Tiến hành cập nhật lại các thông số lọc phôi y hệt như những gì bạn vừa tinh chỉnh tối ưu ở Bước 3.
2. **Cấu hình hành trình an toàn:** Rà soát lại các dòng lệnh di chuyển (MoveJ/MoveL) trong mã nguồn. Thay đổi và thiết lập lại các vị trí điểm trung gian, điểm tiếp cận phôi sao cho quỹ đạo di chuyển của cánh tay robot không bị va vướng vào camera hay thành khay.
3. **⚠️ KHUYẾN CÁO AN TOÀN QUAN TRỌNG (Safety First):** Trong những lần bấm chạy thử nghiệm đầu tiên, **bắt buộc phải cấu hình cao độ trục Z của tất cả các điểm di chuyển nằm ở vị trí trên cao (cách biệt hẳn so với mặt bàn)**. Việc chạy mô phỏng hành trình ở trên không này giúp bạn kiểm tra xem robot có di chuyển đúng hướng, đúng vị trí phôi hay không, tránh xảy ra va chạm vật lý gây gãy hỏng cánh tay robot hoặc vỡ camera nếu ma trận tọa độ bị tính toán sai.

### Bước 5: Khởi Chạy Giao Diện Người Dùng & Vận Hành Thực Tế
1. **Bật giao diện:** Khi mọi công đoạn kiểm thử ở Bước 4 đã hoàn toàn trùng khớp và an toàn, bạn mở file `a4_User_interface.py`.
2. **Thao tác trực tiếp:** Chạy file để khởi động giao diện đồ họa người dùng (GUI). Giao diện này tích hợp luồng camera thời gian thực và các nút nhấn điều khiển hệ thống. Từ đây, bạn có thể giám sát trực quan, bấm lệnh kích hoạt hệ thống tự động nhận diện, tính toán tọa độ và ra lệnh cho Dobot MG400 thực hiện chu trình gắp-thả phôi thực tế một cách dễ dàng.