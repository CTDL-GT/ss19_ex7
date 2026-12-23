# Phân tích bài 5

## 1. Chạy tay mã cũ

Quy ước để bảng dễ đọc, mỗi ký hiệu biểu diễn nguyên tuple:

- A = (07:05, V512), B = (07:20, V430), C = (08:00, V601).
- D = (07:05, V108), E = (07:40, V220), F = (09:10, V305).

Bảng ghi hai list và result **sau** mỗi vòng. Cột so sánh là hai phần tử đầu **trước** vòng đó. Mã vé trong result được viết tắt bằng phần số.

| Vòng | So sánh | app | counter | result |
|---|---|---|---|---|
| Ban đầu | — | [A,B,C] | [D,E,F] | [] |
| while 1 | A với D | [A,B,C] | [E,F] | [108] |
| while 2 | A với E | [B,C] | [E,F] | [108,512] |
| while 3 | B với E | [C] | [E,F] | [108,512,430] |
| while 4 | C với E | [C] | [F] | [108,512,430,220] |
| while 5 | C với F | [] | [F] | [108,512,430,220,601] |

Hai vòng for cuối duyệt cùng một list app. Trong kịch bản này cả hai đều có **0 lượt**.

| Vòng | app | counter | result |
|---|---|---|---|
| for thứ nhất | [] | [F] | [108,512,430,220,601] |
| for thứ hai | [] | [F] | [108,512,430,220,601] |

## 2. Nguyên nhân

Python so sánh tuple theo thứ tự các trường. Khi giờ bằng nhau, mã vé V512 và V108 được so theo thứ tự từ điển. V108 nhỏ hơn V512 nên quầy được chọn. Điều kiện đúng là `app[i][0] <= counter[j][0]`, chỉ so giờ và ưu tiên ứng dụng khi bằng nhau.

Vòng for thứ hai viết `for time, code in app` lần nữa. Phải duyệt phần còn lại của counter. Khi quầy hết trước, phần còn lại nằm trong app nên vòng for đầu đã lấy được các vé đó. Tuy nhiên vòng for thứ hai vẫn lặp lại chúng, gây trùng nếu app còn vé.

`pop(0)` xóa phần tử khỏi list gốc. Có 3 lần lấy từ app và 2 lần từ counter, nên độ dài cuối lần lượt là 0 và 1. Hai lần lấy ở quầy là V108 và V220, để lại V305. Các list bị thay đổi khiến số liệu đối soát sai.

Với list dài n, `pop(0)` phải dịch n−1 phần tử sang trái, tốn O(n) thời gian. Lặp lại có thể tốn O(n²) cho một list.

## 3. Các bước trộn

Đề không cung cấp định nghĩa riêng của B1–B5. Trong tài liệu này dùng cách đánh số sau để đối chiếu:

| Bước | Nội dung | Lỗi liên quan |
|---|---|---|
| B1 | Khởi tạo result, i và j bằng 0 | Mã cũ không dùng chỉ số để giữ nguyên đầu vào |
| B2 | Khi cả hai còn phần tử, so giờ tại i và j | So cả tuple khiến mã vé quyết định khi cùng giờ |
| B3 | Thêm mã đã chọn và tăng chỉ số tương ứng | Dùng pop(0) làm đổi đầu vào và dịch phần tử |
| B4 | Nối phần còn lại của cả hai nguồn | Duyệt app hai lần, bỏ phần còn lại của counter |
| B5 | Trả result | Kết quả thiếu hoặc trùng do B4; lệnh return tự nó đúng |

Hàm đã sửa dùng hai chỉ số i, j. Mỗi lượt thêm một mã rồi tăng chỉ số của nguồn được chọn. Hai đoạn còn lại được nối vào result, giữ nguyên hai list đầu vào.

## 4. Số phép so sánh và độ phức tạp

Kịch bản đã sửa có 5 phép so sánh giờ. Năm vé đầu được chọn trong vòng while, vé cuối nối trực tiếp. Với m vé ứng dụng và n vé quầy, thời gian là O(m+n), bộ nhớ cho kết quả là O(m+n). Nếu đổi quy định để quầy lên trước khi cùng giờ, xóa đúng ký tự `=` trong `<=` để thành `<`.

## 5. Bốn bộ thử

Mỗi hàng ghi dữ liệu theo dạng (giờ, mã). Kết quả thực tế được chạy với hàm đã sửa.

| Trường hợp | app | counter | Mong đợi | Thực tế |
|---|---|---|---|---|
| Một nguồn rỗng | [] | [(07:00,C1),(08:00,C2)] | [C1,C2] | [C1,C2] |
| Cùng giờ đầu | [(07:05,Z)] | [(07:05,A)] | [Z,A] | [Z,A] |
| Quầy còn nhiều vé | [(07:00,A1)] | [(08:00,C1),(09:00,C2)] | [A1,C1,C2] | [A1,C1,C2] |
| Ứng dụng còn nhiều vé | [(08:00,A1),(09:00,A2)] | [(07:00,C1)] | [C1,A1,A2] | [C1,A1,A2] |

Cả bốn lần chạy đều xác nhận hai list đầu vào không đổi.

## 6. Kiểm chứng

Thư mục ban đầu trống, nên len_xe.py được dựng từ mã trong đề và đoạn chạy thử giữ nguyên. Sáu test được tạo trong test_len_xe.py để kiểm tra ví dụ, nguồn rỗng, ưu tiên cùng giờ, phần dư và việc giữ nguyên đầu vào.

Máy có Python tại đường dẫn cài đặt riêng. Sau khi thêm thư mục Python và Scripts vào PATH của phiên chạy, đã chạy python len_xe.py và pytest -q. Kết quả pytest là 6 passed.

```text
Thứ tự lên xe: V512, V108, V430, V220, V601, V305
Số khách: 6
Vé bán qua ứng dụng: 3 | Vé bán tại quầy: 3
```
