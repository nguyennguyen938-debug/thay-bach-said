# Các lỗi chung đã gặp ở 4 bài hội nghị

Tổng hợp từ hai đợt sửa ngày 03/12 và 04/12/2026 trên bốn bài, gọi là Bài A, B, C, D. Mỗi lỗi ghi lại: bài nào mắc, dấu hiệu nhận ra, và cách đã sửa được. Đọc file này khi gặp một lỗi chưa biết cách xử lý, hoặc khi cần ví dụ để thuyết phục rằng một cách sửa là ổn.

## Mục lục

1. Lỗi bố cục (đợt 1)
2. Lỗi cách viết (đợt 2)
3. Lỗi chung cho cả bài
4. Bẫy khi sửa
5. Những thứ thường còn lại sau khi sửa

## 1. Lỗi bố cục (đợt 1)

| Lỗi | Gặp ở | Dấu hiệu | Cách đã sửa |
|---|---|---|---|
| Lỗ trắng trong cột | Cả 4 bài | Hình ở đầu cột rồi trống nửa cột, hoặc 4 đến 6 dòng trống dưới bảng | Dời chỗ định nghĩa float trong nguồn, đặt `[!b]` cho bảng cuối mục, rút vài câu, gộp đoạn ngắn, xoá đoạn rỗng `\noindent`. Bài C dùng thêm `\looseness=-1`, Bài B dùng `\parskip 0pt plus 1pt` (chỉ cho giãn, không đổi khoảng cách tự nhiên) |
| Câu nhắc hình hay bảng nằm khác trang | Cả 4 bài. Bài C có 79 chỗ | Bảng in ở trang sau câu nhắc đầu tiên. Câu "see Table 35" trong thân bài trỏ vào bảng phụ lục | Khai báo float sớm hơn, đảo câu để câu nhắc rơi vào trang của float, đổi thứ tự đoạn. Bài A phải đổi chỗ Related Work lên trước Discussion. Câu trỏ vào bảng phụ lục đổi thành trỏ vào mục ("Appendix D") |
| Figure 1 không ở trang 1 hoặc không được nhắc lần nào | Bài C (chưa từng nhắc Hình 1), Bài A (hình comic quá cao) | Hình 1 rơi sang trang 2, hoặc không có câu nào gọi "Figure 1" | Viết một câu giải thích hình ở đoạn 1 hoặc 2 của intro, đặt hình ngay sau đoạn đó. Hình quá cao thì tách làm hai hình. Footnote bị đẩy lên trên hình thì dùng `\usepackage{stfloats}\fnbelowfloat` |
| Ô bảng ngắt dòng | Cả 4 bài, nặng nhất ở bảng phụ lục | Cột `p{}`, `X`, `\shortstack`, tiêu đề cột hai tầng ("Event- only"), chữ "posi-tion" | Đổi cột sang `l`, `c`, `r`. Viết tắt và giải nghĩa trong chú thích. Đưa đơn vị (ms), (s) lên caption. Bỏ cột toàn số 0 và ghi rõ trong chú thích. Bảng ma trận 7 cột với ô là câu (Bài B) được tách thành nhiều bảng theo nhóm cột, mỗi mục một dòng phụ |
| `table*` hẹp, hở hai bên | Bài A (Bảng 2, 4, 6) | Bảng hai cột nhưng chỉ rộng nửa trang | Chuyển sang bảng một cột |
| Caption dài | Bài C (Bảng 4 có caption 11 dòng), Bài A | Caption chứa định nghĩa và giải thích | Caption còn 1 đến 2 dòng, định nghĩa chuyển vào chữ ngay cạnh bảng |
| Hình toàn hộp chữ | Bài A, Bài B, Bài C, Bài D | Nhãn là câu dài, hình như một đoạn văn đóng khung | Vẽ lại bằng TikZ: icon cộng nhãn 1 đến 3 chữ. Ghi công icon (ví dụ Twemoji CC-BY 4.0) trong Acknowledgments. Hình không có file nguồn (comic của Bài A) thì chỉ sửa được caption, phải báo lại |
| Intro khó đọc | Cả 4 bài | Mở bằng thuật ngữ, 9 đến 19 thuật ngữ chưa giải nghĩa, danh sách host và cohort dài | Mở bằng một ví dụ đời thường (một người dùng bấm gửi, rồi app khởi động lại). Giải nghĩa thuật ngữ ở lần dùng đầu. Mỗi đoạn một ý. Đưa danh sách đợt chạy về phần đánh giá. Nhờ một người đọc ngoài lĩnh vực (agy) nói lại vấn đề và ý chính sau hai đoạn đầu |
| Chữ trong bảng nhỏ hơn 10 pt | Bài C (8 pt, vài bảng 7 pt, có từ trước) | `\footnotesize`, `\scriptsize` trong bảng | Không tự nâng cỡ chữ vì sẽ vượt 12 trang và không tự thu thêm. Báo người dùng để họ quyết |

## 2. Lỗi cách viết (đợt 2)

| Lỗi | Gặp ở | Dấu hiệu | Cách đã sửa |
|---|---|---|---|
| Đóng góp viết thành một câu dài | Cả 4 bài | "Our contributions are (1) ..., (2) ..., and (3) ..." | "Contributions. We make N contributions:" rồi `enumerate`, mỗi mục: tiêu đề in đậm kèm (§x), 1 đến 3 câu |
| Đóng góp không có thật | Bài C (mục 4 là đề xuất chưa hiện thực) | Mục đóng góp là "proposal", "we sketch", "we outline", chưa đo | Bỏ khỏi danh sách, nội dung giữ ở phụ lục hoặc Discussion và không gọi là đóng góp |
| Nhãn (1)(2)(3) trong câu không in đậm | Bài A (phụ lục B, C), Bài B (phụ lục J, §5), Bài C | Liệt kê (i) đến (vi), (a) đến (c) ngay trong câu | In đậm nhãn ở chỗ định nghĩa. Chỗ chỉ nhắc lại như "Theorem 3(ii)" thì giữ nguyên |
| Section thiếu câu dẫn | Cả 4 bài | Tiêu đề "2 Background" đứng liền "2.1 ..." | Thêm 1 đến 2 câu nêu các tiểu mục và mục đích, không thêm claim |
| Tiêu đề hai dòng | Cả 4 bài, Bài C có 10 cái | Tiêu đề xuống dòng trong PDF, hay gặp ở phụ lục | Rút ngắn, giữ nghĩa: "Setup, Workloads, and Metrics" thành "Setup, Workloads, Metrics" |
| Dấu chấm phẩy | Cả 4 bài: 32, 76, 257, hơn 330 dấu | Có cả trong caption, ô bảng và file bảng sinh tự động | Tách câu hoặc dùng dấu phẩy, dấu hai chấm. File sinh tự động thì sửa chuỗi trong script sinh rồi chạy lại |
| Khai báo LLM sai chỗ, sai lời | Cả 4 bài | Câu dài trong Acknowledgments kiểu "An LLM drafted the paragraphs on ...", đoạn "AI assistance" trong Discussion, câu rải rác ở Prototype | Chỉ giữ đúng câu bắt buộc trong Acknowledgments. Câu mô tả AI là đối tượng nghiên cứu (LLM agent được thử) giữ nguyên. Câu nói AI đã làm việc nghiên cứu (thiết kế, chạy, chấm thí nghiệm) thì liệt kê ra và hỏi người dùng giữ hay xoá |
| Kết quả viết thành chuỗi số | Cả 4 bài | "(12/12 on each of the three models: ...)", "(0/100 trials)", "(20/20 phones; §3.2)" | Mỗi kết quả một câu, tối đa một số. Mẫu số và tham chiếu mục về phần đánh giá. Đổi số thành chữ chỉ khi đúng nghĩa (20/20 thành "every trial") |

## 3. Lỗi chung cho cả bài

| Lỗi | Gặp ở | Dấu hiệu | Cách đã sửa |
|---|---|---|---|
| Gạch ngang hiện ra trong PDF dù nguồn "sạch" | Bài D, Bài A | `--` làm ô trống trong bảng, khoảng "5--60 s", khoảng tin cậy "1.2--3.4" | Ô trống viết "n/a" hoặc "none". Khoảng viết "5 to 60 s" hay "[1.2, 3.4]". Khoảng mục viết "§3 to §5" |
| Float không được nhắc lần nào | Cả 4 bài. Kiểm ngày 10/12: Bài D 3 bảng phụ lục, Bài A 2, Bài C 1 hình và 7 bảng (Hình 1 của Bài C đã sửa ở đợt 1) | Có caption nhưng không có `\ref` tới nhãn, thường là bảng phụ lục chỉ được trỏ qua "Appendix D" | Thêm câu nhắc ở đoạn giải thích, hoặc báo người dùng nếu bảng thừa |

## 4. Bẫy khi sửa

- **Float dịch dây chuyền.** Sửa một câu ở trang 5 có thể đẩy bảng ở trang 9 sang trang 10. Gặp ở cả 4 bài. Sau mỗi lần sửa chữ phải build lại và chạy `paper_qa.py`, không đợi tới cuối.
- **Chỉ kiểm nguồn là chưa đủ.** `--` trong ô bảng hiện thành en dash, macro có thể sinh ra ";". Bài D đã báo nhầm "không có gạch ngang" vì chỉ kiểm nguồn. Luôn kiểm cả chữ trong PDF.
- **File sinh tự động.** Sửa tay file trong `generated/` thì lần chạy script sau sẽ ghi đè. Cách tốt là sửa trong script sinh rồi chạy lại, sau đó so từng từ để chắc chỉ dấu câu thay đổi (Bài A, Bài B). Nếu buộc phải sửa tay, ghi rõ trong báo cáo.
- **Script ghi đè file kết quả hay đổi kiểu xuống dòng.** Script render của Bài A ghi lại một file JSON chỉ khác CRLF. Python `write_text` trên Windows đổi LF thành CRLF. So `git status` sau mỗi lần chạy và khôi phục file không định sửa.
- **Python heredoc làm hỏng dấu `\` của LaTeX.** Viết script ra file hoặc dùng công cụ Edit, không viết script sửa LaTeX trong heredoc.
- **Thay `--` bằng "n/a" làm bảng rộng ra** và sinh overfull (Bài D Bảng 7 tràn 8 pt). Giảm `\tabcolsep` một chút, không thu chữ.
- **Ô "same", "ditto" trỏ lên dòng trên** sẽ sai nghĩa khi tách hay đổi thứ tự dòng (Bài B). Ghi rõ giá trị thay vì "same".
- **Viết lại câu làm lệch nghĩa.** Bỏ một chữ giới hạn như "Stock" làm claim rộng hơn sự thật, mệnh đề "which" gắn nhầm chủ ngữ. Reviewer độc lập của Bài C tìm ra 24 chỗ như vậy. Giữ nguyên mọi chữ rào đón ("seeded", "in our tests", "Android does not guarantee").
- **Abstract mất một con số thì macro của nó biến khỏi bài.** Bài A và Bài B phải đưa số đó vào phần đánh giá để tập số trước và sau vẫn bằng nhau.
- **Agent phụ chép trùng nội dung.** Gemini vừa chuyển phần giải thích của một bảng xuống ghi chú vừa chép nó thành đoạn văn mới (Bài C). Đọc diff của mọi phần agent phụ làm.
- **Góp ý của reviewer ngược luật.** Reviewer đòi khôi phục câu "Table X" trỏ sang trang khác. Luật cùng trang của thầy thắng, ghi lý do không nhận.
- **Abstract đổi thì phải nộp lại trên HotCRP.** Cả 4 bài đều đổi abstract ở đợt 2. Xuất abstract dạng chữ thuần ra file và nói rõ với người dùng.
- **Build xoá mất PDF cũ** (Bài A). Giữ bản sao PDF trước khi sửa ngoài thư mục build.
- **Overleaf compile khác máy.** Bản TeX khác có thể lệch chỗ ngắt trang. Sau khi đưa lên Overleaf phải soát lại 12 trang.

## 5. Những thứ thường còn lại sau khi sửa

Các mục này lặp lại ở nhiều bài. Báo rõ trong mục "chưa sửa" thay vì cố giấu:

- Bảng phụ lục nằm ở trang sau câu nhắc (Bài D 18 chỗ, Bài B 15, Bài A vài chỗ). Bài C xử lý bằng `\clearpage` trước mỗi mục phụ lục, làm PDF dài thêm 2 trang.
- Khoảng trống 1 đến 3 dòng quanh tiêu đề hay dưới bảng do LaTeX dàn cột. Không tính là lỗ lớn.
- Dấu ";" ở dòng CCS Concepts do acmart sinh, dấu gạch trong dãy trích dẫn gộp (ba trích dẫn liền nhau 72, 73, 74 hiện thành một khoảng) và khoảng trang trong danh mục tài liệu. Đều do mẫu hoặc dữ liệu trích dẫn, luật cấm đổi.
- Kết quả là một khoảng ("60% to 70%"): giữ dạng khoảng, tính là một số.
- Chữ nằm trong ảnh không có file nguồn.
- Cỡ chữ bảng dưới 10 pt có từ trước.
