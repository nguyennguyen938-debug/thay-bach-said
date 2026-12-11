# Hai prompt gốc đã dùng để fix 4 bài hội nghị

Hai prompt này được viết từ góp ý qua tin nhắn kèm ảnh chụp trang của thầy Bách, rồi dán cho 4 agent sửa 4 bài. Prompt 2 là bản cuối, đã sửa mục 6 theo yêu cầu bắt buộc về câu khai báo LLM.

Dùng file này khi người dùng cần một prompt để dán cho agent khác (một repo khác, một lane khác) thay vì nhờ chạy skill: ghép hai prompt thành một, giữ nguyên các mục, đổi tên hội nghị và giới hạn trang nếu cần.

## Prompt 1 (03/12/2026): năm luật bố cục

```markdown
Bạn sửa phần trình bày của bài MobiSys trong repo này theo góp ý của thầy Bách (góp ý qua tin nhắn, kèm ảnh chụp các trang). Chỉ sửa trình bày: vị trí hình và bảng, bố cục bảng, nội dung hình, cách viết intro. Không đổi số liệu, kết quả, claim hay thí nghiệm.

## Góp ý của thầy (áp dụng cho mọi bài)

1. **Không để "lỗ" trên trang.** Trong 12 trang chính không được có khoảng trắng lớn trong cột, ví dụ một hình nằm ở đầu cột rồi bỏ trống nửa cột bên dưới trước khi chữ chạy tiếp. Lấp bằng cách dời hình, đổi kích thước hình hoặc để chữ chảy vào chỗ trống.
2. **Hình và phần giải thích nó phải nằm cùng một trang.** Tuyệt đối tránh câu trỏ tới một hình hay bảng nằm ở trang khác. Figure 1 đặt ở trang 1, ngay sau đoạn đầu tiên nhắc tới nó. Với mọi hình và bảng, lần nhắc đầu tiên và đoạn giải thích chính phải cùng trang với nó.
3. **Bảng: mỗi mục một dòng.** Không ô nào được ngắt chữ giữa chừng hay rớt chữ xuống dòng mới (kiểu "posi-tion", hay "Admission" một dòng, "rule" dòng dưới). Nếu không vừa thì rút gọn chữ trong ô (viết tắt và giải nghĩa trong chú thích), bỏ cột ít giá trị, hoặc cho bảng trải hai cột (`table*`). Áp dụng cho mọi bảng, kể cả bảng so sánh ở phần related work.
4. **Hình là hình ảnh để giải thích: hình nhiều, chữ ít.** Không dùng hình toàn hộp chữ hay câu dài; mỗi nhãn trong hình chỉ vài chữ; phần giải thích đưa vào chữ của bài, ngay cạnh hình. Chú thích hình ngắn.
5. **Intro phải đọc hiểu được** với người không làm đúng lĩnh vực hẹp của bài. Mở bằng một ví dụ cụ thể; dùng chữ thường ngày; giải nghĩa mỗi thuật ngữ ở lần dùng đầu, hoặc tránh nó; mỗi đoạn một ý; theo thứ tự: vấn đề, vì sao cách hiện có chưa đủ, ý chính của bài, vài kết quả chính, đóng góp. Đưa các danh sách dài về cohort, biến thể, host ra khỏi intro, để cho phần đánh giá.

## Ràng buộc khi sửa

- Không đổi con số, kết quả, claim hay trích dẫn; không thêm thí nghiệm hay số liệu mới.
- Thân bài vẫn trong giới hạn 12 trang của MobiSys, theo đúng quy ước đang dùng trong repo. Không thu chữ dưới 10 pt (yêu cầu của MobiSys). Không sửa `\documentclass`, lề hay khoảng cách dòng để lách giới hạn trang.
- Không dùng dấu gạch ngang dài hay vừa (em dash, en dash); trong LaTeX không dùng `--` và `---`.
- Làm trên một nhánh git mới. Không commit hay push khi chưa được bảo.

## Cách kiểm

1. Build lại. Yêu cầu: 0 lỗi, 0 tham chiếu treo, 0 overfull box, không còn `??`, thân bài vẫn hết ở trang 12.
2. Xuất 12 trang đầu ra ảnh (ví dụ `pdftoppm -r 80 -f 1 -l 12 -png main.pdf p`) rồi xem từng trang: có lỗ trắng không; mỗi hình và bảng có cùng trang với lần nhắc đầu và đoạn giải thích không; ô bảng nào còn ngắt dòng không; hình nào còn nhiều chữ không.
3. Đọc lại intro như một người ngoài lĩnh vực: sau hai đoạn đầu, đã hiểu bài giải quyết vấn đề gì và ý chính là gì chưa.

## Báo lại

- Bảng các thay đổi: góp ý số mấy, sửa ở đâu (trang, hình, bảng), sửa thế nào.
- Những chỗ chưa sửa được và lý do.
- Kết quả các bước kiểm ở trên, kèm đường dẫn file PDF mới.
```

## Prompt 2 (04/12/2026, bản cuối): bảy luật cách viết

```markdown
Bạn sửa phần trình bày của bài MobiSys trong repo này theo đợt góp ý mới của thầy Bách (tin nhắn kèm ảnh chụp trang). Chỉ sửa trình bày và cách viết: không đổi số liệu, kết quả, claim, trích dẫn hay thí nghiệm.

## Yêu cầu đợt trước (giữ nguyên, sửa xong không được làm hỏng)

1. Không có lỗ trắng lớn trong cột ở 12 trang chính.
2. Mỗi hình, bảng nằm cùng trang với lần nhắc đầu và đoạn giải thích chính; không có câu trỏ tới hình hay bảng ở trang khác (trỏ vào phụ lục thì trỏ vào mục, không trỏ vào bảng).
3. Ô bảng chỉ một dòng, không ngắt chữ, không rớt dòng.
4. Hình là hình ảnh: nhãn vài chữ, chú thích ngắn.
5. Intro đọc được với người ngoài lĩnh vực hẹp: ví dụ cụ thể trước, chữ thường ngày, giải nghĩa thuật ngữ ở lần dùng đầu, mỗi đoạn một ý.

## Góp ý mới

1. **Đóng góp viết thành danh sách đánh số.** Thay đoạn đóng góp ở intro bằng: "Contributions. We make N contributions:" rồi một danh sách đánh số (`enumerate`). Mỗi mục có: tiêu đề ngắn in đậm, ngay sau là mục tham chiếu trong ngoặc như (§3 to §5) hay (§6.1), rồi 1 đến 3 câu bằng chữ thường ngày nói đã làm gì, đo gì, cho thấy gì. Thường 3 hoặc 4 mục. Không viết đóng góp thành một câu dài nối bằng (1), (2), (3). Nếu chỗ nào khác trong bài vẫn liệt kê kiểu (1), (2), (3) trong câu thì in đậm các nhãn đó.
   Mẫu thầy đưa:
   1. **A measurement method and system (§3 to §5).** We build X to follow state through restart and repeated recovery. ...
   2. **Two mechanisms of retained state (§6.1).** We trace sessions that outlive their owners ...
2. **Chỉ liệt kê đóng góp thật.** Bỏ khỏi danh sách đóng góp mọi mục là đề xuất chưa hiện thực hoặc chưa đo, ví dụ "an unimplemented, uncosted proposal for a new interface". Nội dung đó, nếu giữ, chỉ còn ở phụ lục hoặc phần thảo luận và không gọi là đóng góp. Bài không có mục như vậy thì bỏ qua ý này.
3. **Section có subsection phải có câu dẫn.** Ngay dưới tiêu đề mỗi section có subsection (kể cả phụ lục), trước subsection đầu tiên, viết 1 đến 2 câu nói section này gồm những phần gì và để làm gì. Không để tiêu đề section đứng liền tiêu đề subsection (kiểu "2 Background and Motivation" rồi ngay "2.1 ..."). Câu dẫn chỉ giới thiệu, không thêm claim mới.
4. **Tiêu đề section và subsection chỉ một dòng.** Tiêu đề nào xuống dòng trong PDF thì rút ngắn cho vừa một dòng, giữ nghĩa.
5. **Không dùng dấu chấm phẩy ";" trong văn bản.** Thầy đã yêu cầu bỏ mà bài vẫn còn nhiều. Tách thành hai câu hoặc dùng dấu phẩy. Áp dụng cho thân bài, phụ lục, chú thích hình và bảng, kể cả file bảng sinh tự động. Chỉ giữ ";" trong công thức, mã nguồn, URL.
6. **Khai báo dùng LLM: bắt buộc đúng một câu, đặt trong Acknowledgments.** Câu bắt buộc, dùng nguyên văn:
   "We used large language models (LLMs) for code assistance and manuscript polishing."
   Thay mọi câu khai báo dùng LLM cho việc viết hay code hiện có (ví dụ "An LLM assisted in drafting and editing the manuscript..." hay đoạn "AI assistance" trong Discussion) bằng câu trên, đặt trong Acknowledgments, và chỉ để lại một chỗ khai báo duy nhất. Không đụng tới phần mô tả AI là một phần của nghiên cứu (LLM agent được thử nghiệm, pipeline chấm có AI hỗ trợ...): đó là phương pháp, giữ nguyên.
7. **Kết quả trong abstract và intro viết thành câu, không thành chuỗi số.** Tránh đoạn liệt kê nhiều kết quả mà mỗi câu kèm một ngoặc số và tham chiếu (kiểu "(12/12 on each of the three models: ...)", "(0/100 trials)", "(20/20 phones; §3.2)"). Mỗi kết quả chính một câu, nhiều nhất một con số. Mẫu số, chi tiết và tham chiếu mục chuyển về phần đánh giá.

## Ràng buộc

- Không đổi con số, kết quả, claim hay trích dẫn; không thêm thí nghiệm hay số liệu mới.
- Thân bài vẫn trong 12 trang theo quy ước đang dùng trong repo. Không thu chữ dưới 10 pt, không sửa `\documentclass`, lề hay khoảng cách dòng để lách giới hạn trang.
- Không dùng dấu gạch ngang dài hay vừa (em dash, en dash); trong LaTeX không dùng `--` và `---` trong văn bản (khoảng mục viết "§3 to §5").
- Làm trên một nhánh git mới. Không commit hay push khi chưa được bảo.

## Cách kiểm

1. Build lại: 0 lỗi, 0 tham chiếu treo, 0 overfull box, không còn `??`, thân bài vẫn hết ở trang 12.
2. Đếm ";" trong văn bản (bỏ comment, công thức, mã, URL), cả thân bài lẫn phụ lục: phải bằng 0. Báo số trước và sau.
3. Liệt kê mọi section có subsection và xác nhận mỗi cái có câu dẫn trước subsection đầu.
4. Xuất các trang ra ảnh (ví dụ `pdftoppm -r 80 -png main.pdf p`) và xem: tiêu đề nào còn hai dòng (cả phụ lục), danh sách đóng góp đúng mẫu, Acknowledgments chứa đúng câu bắt buộc, và năm yêu cầu đợt trước không bị hỏng (lỗ trắng, hình và bảng cùng trang với lần nhắc đầu, ô bảng một dòng).
5. So số liệu: tập con số và macro số liệu dùng trong bài trước và sau phải như nhau.

## Báo lại

- Bảng thay đổi: góp ý số mấy, sửa ở đâu (trang, mục), sửa thế nào.
- Danh sách đóng góp mới, dán nguyên văn.
- Khai báo LLM: các câu cũ đã bỏ (vị trí) và xác nhận Acknowledgments chỉ còn đúng câu bắt buộc.
- Những chỗ chưa sửa được và lý do; kết quả các bước kiểm; đường dẫn PDF mới.
```
