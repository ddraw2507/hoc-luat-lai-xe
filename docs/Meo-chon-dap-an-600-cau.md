# Mẹo chọn nhanh đáp án — bộ 600 câu sát hạch lái xe (Cục CSGT, 2025)

Phân tích từ file `00. Input/Bo 600 cau hoi Sat hach lai xe co gioi duong bo.pdf`: cùng một file đã tách cho app, đáp án được đối chiếu độc lập và khớp 600/600. Mọi con số dưới đây đo trên chính 600 câu. Đề thi hạng B lấy ngẫu nhiên từ đúng bộ này, nên tỉ lệ dưới đây cũng là tỉ lệ bạn gặp khi thi.
Script tính lại các con số: `python -E -P tools/analysis/meo_thong_ke.py`.

---

## Kết luận nhanh

1. **Mẹo không đủ để đỗ.** Nếu chỉ chọn theo mẹo (không học), máy chấm được trung bình **13,7/30 câu** và **0 % đỗ** trên 20.000 đề mô phỏng. Đỗ cần ≥ 27/30 và không sai câu điểm liệt.
2. **Mẹo có ích ở chương 1–4** (luật, văn hoá, kỹ thuật, cấu tạo): đúng 54–71 %, so với ~33 % khi đoán bừa. **Gần như vô dụng ở biển báo (38 %) và sa hình (42 %)**. Hai phần này chiếm **18/30 câu** của đề, và phải học bằng hình.
3. Vì vậy, dùng mẹo theo hai cách:
   - **loại nhanh** các ý gần như chắc chắn sai;
   - **neo trí nhớ** cho những câu đã học (nhớ "câu kiểu này đáp án có chữ gì").

---

## 1. Vị trí đáp án — không có quy luật đáng tin

| Số ý | Số câu | Ý 1 | Ý 2 | Ý 3 | Ý 4 | Đoán bừa |
|---|---|---|---|---|---|---|
| 2 ý | 108 | 52 % | 48 % | | | 50 % |
| 3 ý | 326 | 33 % | 33 % | 34 % | | 33 % |
| 4 ý | 166 | 22 % | 16 % | 25 % | **37 %** | 25 % |

Ý 4 hay đúng ở câu 4 ý chủ yếu vì ý 4 thường là "Cả ba ý trên" (xem phần **Kiểu phương án**). **Đừng chọn theo vị trí.**

## 2. Kiểu phương án — chọn hay loại

| Gặp phương án… | Số câu có | Phương án đó đúng | Đoán bừa | Làm gì |
|---|---|---|---|---|
| "Ý 1 và ý 2" / "Ý 2 và ý 3" | 11 | **82 %** | 26 % | Ưu tiên chọn |
| "Cả hai ý trên" / "Cả ba ý trên" | 91 | **65 %** | 31 % | Ưu tiên chọn, nhưng 1/3 vẫn sai (vd câu 5, 6, 19, 26), nên đọc các ý trước |
| "Cả hai biển" / "Cả ba biển" | 51 | **18 %** | 29 % | **Nghiêng về loại** |
| "Cả ba hướng" / "Cả hai hướng" | 9 | **11 %** | 31 % | **Loại** |
| "Không … nào" (không ý/biển/xe nào) | 14 | **7 %** | 29 % | **Loại** |
| Ý dài nhất (câu không có ý "Cả…/Ý…") | 312 | 51 % | 36 % | Mẹo yếu, chỉ dùng khi bí |
| Câu Có/Không, Được/Không được, Đúng/Sai | 20 | phủ định đúng 60 % | 50 % | Rất yếu, gần như đoán |

## 3. Từ khoá trong phương án (chương 1–4)

**Đọc chiều câu hỏi trước**, vì đây là bẫy lớn nhất:

- **Câu hỏi "phải làm gì / xử lý thế nào / để bảo đảm an toàn"** → chọn hướng **an toàn, thận trọng**. Chỉ còn đúng 1 ý không chứa từ nguy hiểm thì ý đó đúng **89 %** (24/27 câu).
- **Câu hỏi "hành vi nào bị nghiêm cấm / không được"** → đáp án lại là **hành vi nguy hiểm** (lạng lách, đánh võng, cầm điện thoại, dàn hàng ngang…). Ở loại câu này, **đừng** chọn ý "an toàn".

| Phương án có chữ… | Đúng (số lần đúng / số lần xuất hiện) |
|---|---|
| "về số thấp" | **80 %** (8/10) |
| "đèn chiếu gần" | 67 % (6/9) |
| "không được" | 59 % (13/22) |
| "giảm tốc độ" | 54 % (26/48) |
| "dừng xe" | 52 % (11/21) |
| — | — |
| "tăng tốc / tăng tốc độ" | **4 %** (1/28) → loại |
| "kể cả" | **0 %** (0/8) → loại |
| "nhanh chóng" | 9 % (2/22) → loại |
| "chiếu xa" | 11 % (1/9) → loại |
| "vượt qua" | 14 % (3/21) → loại |

> ⚠ Ngoại lệ phải nhớ. **Câu 260 (điểm liệt)**: tay ga xe mô tô → **"Tăng ga từ từ, giảm ga thật nhanh"**. Đáp án có cả "tăng" lẫn "nhanh".

## 4. Học thuộc các con số (những câu này 100 % nhớ được)

**Tốc độ tối đa** (câu 144–157):

| | Đường đôi / 1 chiều ≥ 2 làn | Đường 2 chiều / 1 chiều 1 làn |
|---|---|---|
| **Trong khu đông dân cư** (mọi xe cơ giới) | **60** km/h | **50** km/h |
| **Ngoài khu đông dân cư** — ô tô chở người ≤ 28 chỗ (trừ buýt), tải ≤ 3,5 t | **90** | **80** |
| — ô tô chở người > 28 chỗ (trừ buýt), tải > 3,5 t (trừ xi téc) | **80** | **70** |
| — xe buýt, đầu kéo sơ mi rơ moóc, **xe mô tô**, ô tô chuyên dùng | **70** | **60** |
| — ô tô kéo rơ moóc / kéo xe khác, trộn bê tông, **xi téc** | **60** | **50** |
| Xe gắn máy, xe máy chuyên dùng (trừ cao tốc) | 40 | 40 |

Mẹo nhớ: **ngoài khu dân cư, đường đôi 90–80–70–60, đường hai chiều trừ đi 10**. Trong khu dân cư chỉ có **60 / 50**.

**Khoảng cách an toàn** khi không có biển (câu 158–161): **60 km/h → 35 m · > 60–80 → 55 m · > 80–100 → 70 m · > 100–120 → 100 m**.

**Các số khác:**

| Nội dung | Đáp án | Câu |
|---|---|---|
| Tuổi được cấp GPLX hạng B (ô tô ≤ 8 chỗ, mô tô ≤ 125 cm³) | **18** | 119 |
| Hạng C1 (tải 3,5–7,5 t) | 18 | 118 |
| Lái xe khách 16–29 chỗ / trên 29 chỗ | **24** / **27** tuổi | 122 / 120 |
| Tuổi tối đa lái xe khách > 29 chỗ | nam **57**, nữ **55** | 121 |
| Lái xe liên tục (kinh doanh vận tải) | không quá **4 giờ** | 171 |
| Thời gian làm việc / ngày | không quá **10 giờ** | 172 |
| Được dùng còi trong khu đông dân cư | **05 giờ – 22 giờ** | 49 |
| Đỗ xe: bánh xe cách lề tối đa | **0,25 m** | 60 |
| Phố hẹp: cách xe đỗ ngược chiều tối thiểu | **20 m** | 61 |
| Điểm GPLX | **12 điểm**; không bị trừ trong **12 tháng** → phục hồi đủ; bị trừ hết → sau **06 tháng** được kiểm tra lại | 140, 141 |
| Niên hạn xe tải / xe chở người > 8 chỗ | **25** / **20** năm | 277, 278 |
| Kéo rơ moóc (hạng BE/CE/DE) | rơ moóc **trên 750 kg** | 133–135 |

## 5. Sa hình (115 câu) — phải nhìn hình, nhưng có thứ tự cố định

**"Nhất chớm – nhì ưu – tam đường – tứ hướng":**

1. **Chớm**: xe **đã vào** giao lộ trước thì đi trước. Ví dụ câu 493: xe con (A) đi trước cả xe cứu thương.
2. **Ưu**: xe ưu tiên, theo **thứ tự luật định** (Điều 27, Luật 36/2024):
   **xe chữa cháy → xe quân sự, công an, kiểm sát làm nhiệm vụ khẩn cấp, đoàn xe có CSGT dẫn đường → xe cứu thương → xe hộ đê, cứu nạn, thiên tai → đoàn xe tang**.
3. **Đường**: xe trên **đường ưu tiên / đường chính** đi trước xe từ đường nhánh, **từ bất kỳ hướng nào** (Điều 22 khoản 1).
4. **Hướng** (giao lộ cùng cấp):
   - **không có vòng xuyến → nhường xe bên PHẢI**;
   - **có vòng xuyến → nhường xe bên TRÁI** (Điều 22, câu 92 và 93 đều là điểm liệt).
   - Bên phải trống thì thứ tự hay gặp: **rẽ phải → đi thẳng → rẽ trái**.

Ngoài ra:
- Khoảng một nửa câu sa hình (53/115 theo cách phân loại câu hỏi) là dạng "đúng hay sai / có được không". Xe ưu tiên **đang phát tín hiệu** thì **không được vượt** (câu 98). Xe CSGT **không phát tín hiệu** thì **được vượt khi an toàn** (câu 97).
- Câu có ý "Cả ba hướng" thì ý đó gần như luôn sai (1/9).

## 6. Biển báo (185 câu) — nhận theo hình dạng và màu (QCVN 41:2024)

| Nhóm | Hình dạng, màu | Ý nghĩa |
|---|---|---|
| Biển **cấm** | Tròn, **viền đỏ**, nền trắng, hình vẽ đen | Cấm làm gì đó |
| Biển **hiệu lệnh** | Tròn, **nền xanh**, hình trắng | Bắt buộc làm (đi hướng, tốc độ tối thiểu…) |
| Biển **nguy hiểm, cảnh báo** | **Tam giác**, viền đỏ, nền vàng | Báo trước nguy hiểm |
| Biển **chỉ dẫn** | Vuông / chữ nhật, nền xanh | Thông tin, chỉ đường |
| Biển **phụ** | Vuông / chữ nhật, nền trắng | Bổ sung cho biển chính (khoảng cách, phạm vi…) |

- Số trên **biển tròn viền đỏ** là **tốc độ tối đa**. Số trên **biển tròn nền xanh** là **tốc độ tối thiểu** (câu 364, 366).
- Câu "Biển nào…" có ý "Cả hai/ba biển" thì ý đó chỉ đúng 18 %. Hãy so từng biển với tên gọi trong câu hỏi.
- Trong app, trò **🚸 Ghép biển báo** dùng 21 cặp biển – ý nghĩa lấy từ bộ đề. Chơi để nhớ hình.

## 7. 60 câu điểm liệt — nhớ theo chủ đề

| Chủ đề | Câu | Đáp án theo kiểu |
|---|---|---|
| Rượu bia, ma tuý, đua xe, giao xe cho người không đủ điều kiện | 19–28, 30 | "**Bị nghiêm cấm**" / "**Cả hai (ba) ý trên**". Đua xe: chỉ khi **được cơ quan có thẩm quyền cấp phép**; đua trái phép → **xử lý hành chính hoặc hình sự tuỳ mức độ** |
| Hỏi hành vi bị cấm khi lái | 32, 52, 72 | Chọn **hành vi nguy hiểm**: lạng lách, đánh võng, rú ga; **cầm điện thoại**; đi dàn hàng ngang |
| Xe máy và người ngồi sau | 63–74 | "**Không được phép**", "**Không được sử dụng**" (ô dù), "**Buông cả hai tay…**", mũ bảo hiểm **cài quai đúng quy cách** |
| Vượt, quay đầu, lùi | 47, 48, 53, 55, 58, 85, 86 | Cầu hẹp, đường cong, chỗ khuất → **không được vượt / không được lùi** |
| Nhường đường | 87–93, 198, 253 | Xuống dốc **nhường xe lên dốc**; vòng xuyến bên **trái**, không vòng xuyến bên **phải**; đường nhánh nhường đường chính; **nhường người đi bộ** |
| Chỗ nguy hiểm | 34, 35, 90, 163, 165, 167, 215, 226, 245 | "**Quan sát, giảm tốc độ hoặc dừng lại để bảo đảm an toàn**" |
| Kỹ thuật lái | 206, 252, 254, 255, 260 | Xuống dốc **về số thấp / phanh cả trước lẫn sau**; gọi điện → **dừng xe ở nơi cho phép**; thói quen nguy hiểm = **chỉ dùng phanh trước**; tay ga **tăng từ từ, giảm thật nhanh** |

Nguồn danh sách: 30/60 câu có trong Phụ lục 1–2 bản PDF chính thức của Công văn 2262. 30 câu còn lại lấy theo hai nguồn khác nhau cho kết quả trùng khớp (chưa có bản Phụ lục III gốc). Chi tiết trong `tools/data/critical.json`.

## 8. Bẫy: câu giống nhau, đáp án khác nhau

Có **77 cặp câu** gần như trùng chữ (≥ 90 %) nhưng **khác đáp án**. Ví dụ:
- **Câu 64 và 65**: câu hỏi trùng 100 %, chỉ khác bộ phương án. Đáp án đều bắt đầu bằng "**Buông cả hai tay…**", nhưng vế sau khác nhau.
- **Câu 145–156** (tốc độ): chỉ khác "**trong / ngoài** khu đông dân cư", "**đường đôi / hai chiều**" và con số km/h.
- **Câu 131–135** (hạng GPLX D, D1, BE, CE, DE).

Học thuộc theo **nội dung đáp án**, không theo số câu hay vị trí. Đọc kỹ đúng những chữ khác nhau đó.

## 9. Cách dùng app để học (thay cho học mẹo)

1. **❤️ Sinh tồn** và **Ôn tập → 60 câu điểm liệt**: ôn đến khi đúng hết. Sai một câu điểm liệt là trượt dù đúng 29/30.
2. **🗺️ Hành trình**: chạy hết chương 5 (biển báo, 19 chặng) và chương 6 (sa hình, 12 chặng). Đây là nơi mẹo không giúp được.
3. **Chương 1 (180 câu)**: dùng phần **Từ khoá** và **Học thuộc các con số** ở trên để loại nhanh, sau đó **⚡ Chớp nhoáng** với nguồn "Câu đang sai".
4. Thi thử đến khi **đạt liên tục 5 lần** (huy hiệu "Phong độ") rồi mới đi thi.

---

### Cách đo và giới hạn

- Mỗi mẹo được kiểm trên toàn bộ 600 câu: mẹo **áp dụng** cho bao nhiêu câu, chọn **đúng** bao nhiêu, so với **đoán bừa** (1/số ý).
- Mẹo được rút ra từ chính bộ câu này, nên con số mô tả bộ đề này, không suy rộng cho bộ đề khác. Khi bộ đề đổi (dự kiến từ 01/3/2027 theo TT 108/2026), cần đo lại.
- Ngưỡng tốc độ và khoảng cách lấy từ đáp án của bộ đề (Thông tư 38/2024/TT-BGTVT). Thứ tự xe ưu tiên và quy tắc nhường đường trích Điều 22 và 27 Luật 36/2024/QH15 (bản hợp nhất 55/VBHN-VPQH). Bảng hình dạng biển là kiến thức chung theo QCVN 41:2024.
