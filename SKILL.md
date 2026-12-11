---
name: thay-bach-said
description: Sửa phần trình bày và cách viết của một bài báo LaTeX (ACM sigconf, MobiSys và hội nghị tương tự) theo 12 luật trình bày của thầy Bách, kèm script kiểm tự động. Các luật gồm không lỗ trắng, hình và bảng cùng trang với chỗ nhắc, ô bảng một dòng, hình nhiều hình ít chữ, intro dễ đọc, đóng góp đánh số, câu dẫn cho section, tiêu đề một dòng, không dấu chấm phẩy, không gạch ngang, khai báo LLM đúng một câu trong Acknowledgments, kết quả ở abstract và intro mỗi câu một số. Dùng skill này khi người dùng nói sửa trình bày, fix trình bày bài, làm đẹp paper trước khi nộp, kiểm bố cục paper, soát PDF trước khi nộp lại, soạn prompt fix paper cho agent khác, hoặc gửi ảnh chụp trang bài kèm góp ý, kể cả khi họ không nhắc tên skill. Cũng dùng khi người dùng muốn thêm luật, góp ý mới hay lỗi mới vào skill này. Không dùng để sửa số liệu, chạy thí nghiệm hay mock review nội dung khoa học.
---

# Sửa trình bày paper

Skill này gom hai đợt góp ý của thầy Bách (03/12 và 04/12/2026) cho bốn bài hội nghị thành một quy trình dùng lại được. Đợt 1 là năm luật bố cục, đợt 2 là bảy luật cách viết. Cả bốn bài đều mắc gần như đủ 12 lỗi, nên coi đây là danh sách kiểm mặc định cho mọi bài trước khi nộp.

Kết quả cần có: một PDF mới trên nhánh git riêng, qua hết các phép kiểm, cùng một báo cáo theo khuôn ở cuối file này. Chi tiết từng lỗi đã gặp và cách sửa nằm trong `references/loi-chung.md`.

## Ràng buộc cứng

Đây là đợt sửa trình bày cho một bài sắp nộp, nên mọi thay đổi phải an toàn với nội dung khoa học:

- **Không đổi con số, kết quả, claim hay trích dẫn. Không thêm thí nghiệm hay số liệu.** Các con số khớp với artifact, lệch một số khi "chỉ sửa câu chữ" là lỗi liêm chính. Khi viết lại câu, giữ nguyên các chữ rào đón ("seeded", "in our tests", "on the tested phones"), vì bỏ chúng làm claim rộng hơn sự thật.
- **Thân bài trong giới hạn trang** theo quy ước của repo (MobiSys: 12 trang, thường hiểu là References bắt đầu không muộn hơn trang 12). Không thu chữ nhỏ hơn hiện có, không sửa `\documentclass`, lề hay khoảng cách dòng để lách giới hạn. CFP cấm việc này và reviewer nhận ra.
- **Không gạch ngang dài hay vừa** trong chữ viết ra, kể cả `--` và `---` trong LaTeX. Người dùng coi đó là dấu hiệu văn AI.
- **Bài nào cũng phải có đúng câu khai báo LLM này, đúng một lần, trong Acknowledgments:**

  > We used large language models (LLMs) for code assistance and manuscript polishing.

  Chép nguyên văn từng chữ, giữ hoa thường và dấu câu. Không đổi lời, không thêm bớt mục (kể cả khi bài dùng LLM cho việc khác), không tách thành hai câu, không dịch, không gói vào macro. Bài chưa có Acknowledgments thì tạo mới (acmart: `\begin{acks} ... \end{acks}`) với câu này. Đây là yêu cầu của thầy cho mọi bài, không phải gợi ý để chỉnh theo từng bài.
- **Làm trên một nhánh git mới. Không commit hay push khi chưa được bảo.**

## Mười hai luật

Cả 12 luật áp dụng cho mọi bài. Luật thêm sau chỉ áp dụng cho một loại bài thì có dòng "Chỉ áp dụng cho" ngay dưới tiêu đề (xem mục Cập nhật skill).

### Bố cục (đợt 1)

1. **Không lỗ trắng trong cột ở các trang thân bài.** Lỗ là khoảng trống lớn, ví dụ nửa cột trống dưới một hình. Sửa bằng cách dời chỗ định nghĩa float, đặt `[!b]`, rút vài câu, gộp đoạn ngắn, xoá đoạn rỗng. Khoảng 1 đến 3 dòng do LaTeX dàn cột không tính là lỗ.
2. **Hình, bảng nằm cùng trang với lần nhắc đầu và đoạn giải thích chính. Không câu nào trỏ tới float ở trang khác.** Figure 1 ở trang 1, ngay sau đoạn đầu nhắc tới nó. Câu trong thân bài trỏ vào bảng phụ lục thì đổi thành trỏ vào mục ("Appendix D"). Mọi float phải được nhắc ít nhất một lần.
3. **Mỗi ô bảng một dòng.** Không ngắt chữ, không rớt dòng, kể cả tiêu đề cột và bảng phụ lục. Dùng cột `l`, `c`, `r` thay cho `p{}`, `X`, `\shortstack`. Viết tắt rồi giải nghĩa trong chú thích, đưa đơn vị lên caption, bỏ cột toàn số 0 (ghi rõ), hoặc cho bảng trải hai cột.
4. **Hình là hình ảnh: nhãn vài chữ, chú thích ngắn.** Hình toàn hộp chữ thì vẽ lại bằng icon và nhãn 1 đến 3 chữ. Phần giải thích đưa vào chữ ngay cạnh hình. Caption 1 đến 2 dòng.
5. **Intro đọc được với người ngoài lĩnh vực hẹp.** Mở bằng một ví dụ cụ thể, dùng chữ thường ngày, giải nghĩa thuật ngữ ở lần dùng đầu, mỗi đoạn một ý, theo thứ tự: vấn đề, vì sao cách hiện có chưa đủ, ý chính, vài kết quả, đóng góp. Danh sách host, cohort, biến thể dời về phần đánh giá.

### Cách viết (đợt 2)

6. **Đóng góp là danh sách đánh số.** Mẫu: "Contributions. We make N contributions:" rồi `enumerate`. Mỗi mục mở bằng tiêu đề ngắn in đậm, kèm mục tham chiếu trong ngoặc như (§3 to §5), rồi 1 đến 3 câu nói đã làm gì, đo gì, cho thấy gì. Nhãn (1), (i), (a) còn liệt kê trong câu ở chỗ khác thì in đậm ở chỗ định nghĩa.
7. **Chỉ liệt kê đóng góp thật.** Đề xuất chưa hiện thực hay chưa đo thì bỏ khỏi danh sách. Nội dung giữ ở phụ lục hay Discussion nhưng không gọi là đóng góp.
8. **Section có subsection phải có câu dẫn.** Một đến hai câu ngay dưới tiêu đề section, trước subsection đầu, nói section gồm những phần nào và để làm gì. Áp dụng cả phụ lục. Câu dẫn không thêm claim.
9. **Tiêu đề section và subsection nằm trên một dòng** trong PDF, kể cả phụ lục. Rút ngắn mà giữ nghĩa.
10. **Không dấu chấm phẩy trong văn bản**: thân bài, phụ lục, caption, ô bảng, file bảng sinh tự động. Tách câu hoặc dùng dấu phẩy, dấu hai chấm. Chỉ giữ ";" trong công thức, mã, URL.
11. **Khai báo LLM đúng một câu, đặt trong Acknowledgments,** chép nguyên văn câu ở mục Ràng buộc cứng. Bỏ mọi câu khai báo khác về việc dùng LLM để viết hay code. Câu mô tả AI là đối tượng nghiên cứu (agent LLM được thử nghiệm) là phương pháp, giữ nguyên. Câu nói AI đã làm một phần việc nghiên cứu (thiết kế, chạy, chấm thí nghiệm) thì liệt kê ra và hỏi người dùng giữ hay xoá.
12. **Kết quả ở abstract và intro viết thành câu, mỗi câu tối đa một con số.** Tránh chuỗi ngoặc số kiểu "(12/12 on each of the three models: ...)" hay "(0/100 trials; §3.2)". Một tỷ lệ "3 of 10", một khoảng "5 to 60 s" tính là một số. Mẫu số và tham chiếu mục chuyển về phần đánh giá. Con số nào rời abstract mà không còn ở đâu khác trong bài thì phải đưa vào phần đánh giá, để tập số không đổi.

**Cách viết thay gạch ngang:** ô trống trong bảng viết "n/a" hoặc "none", khoảng số viết "5 to 60 s" hay "[1.2, 3.4]", khoảng mục viết "§3 to §5".

## Quy trình

### 1. Chuẩn bị

- Đọc README hay CLAUDE.md của repo để biết lệnh build, file chính, quy ước giới hạn trang, và file nào do script sinh ra (thường trong `generated/`) cùng script sinh nó.
- Xác định loại bài (có phụ lục không, có định lý không, nộp hội nghị nào, single hay double-blind) để biết luật nào có dòng "Chỉ áp dụng cho" cần làm. Luật bỏ qua vì bài ngoài phạm vi thì ghi vào báo cáo.
- Tạo nhánh mới. Chép thư mục nguồn sang scratchpad làm bản "trước", giữ một bản PDF cũ ngoài thư mục build.
- Build rồi chạy script kiểm để có số liệu "trước":

```bash
python ~/.claude/skills/thay-bach-said/scripts/paper_qa.py --tex <thư mục nguồn> --pdf <pdf> \
  --before <bản chụp thư mục nguồn> --macro "<regex macro số liệu>"
```

`--macro` là regex bắt các macro chứa số liệu, ví dụ `"\\Gx\{([^}]+)\}"` hay `"\\(Rv\w+)"`. Bỏ qua nếu bài gõ số trực tiếp. Thêm `--all-pages` để liệt kê chỗ nhắc sai trang trong phụ lục, `--body-pages` nếu giới hạn khác 12, `--main` nếu script không tự tìm được file chính.

### 2. Sửa chữ trước, bố cục sau

Sửa chữ làm float dịch trang, nên làm các luật cách viết trước: abstract và intro (luật 5, 6, 7, 12), câu dẫn (8), tiêu đề (9), dấu chấm phẩy (10), khai báo LLM (11), gạch ngang. Sau đó mới xếp float, lấp lỗ, sửa bảng và hình (luật 1 đến 4).

Với file sinh tự động, sửa chuỗi trong script sinh rồi chạy lại, sau đó kiểm `git status` để chắc chỉ các file định sửa thay đổi. Phải sửa tay thì ghi rõ trong báo cáo, vì lần sinh lại sẽ ghi đè.

Viết script sửa LaTeX ra file hoặc dùng công cụ Edit. Python trong heredoc làm hỏng dấu `\`.

### 3. Vòng kiểm sau mỗi lần sửa

Sau mỗi lần sửa chữ: build, chạy `paper_qa.py`, sửa tiếp. Float dịch dây chuyền là lỗi gặp ở cả bốn bài, nên đừng đợi tới cuối mới kiểm.

Script không thấy được lỗ trắng, ô bảng ngắt dòng, hình nhiều chữ và độ dễ đọc của intro. Những thứ này phải xem bằng mắt: xuất trang ra ảnh (`pdftoppm -r 70 -png main.pdf p`) và xem mọi trang thân bài, cộng các trang phụ lục có bảng vừa sửa.

Hai việc nên nhờ người đọc độc lập, ví dụ một agent khác như Gemini:
- đọc hai đoạn đầu intro như người ngoài ngành rồi nói lại vấn đề và ý chính;
- so câu cũ và câu mới ở abstract, intro, danh sách đóng góp để tìm chỗ lệch nghĩa hay mất chữ rào đón.

Kết quả của người đọc độc lập là đầu vào cần kiểm. Góp ý nào ngược luật 2 (đòi khôi phục câu trỏ sang trang khác) thì không nhận và ghi lý do.

### 4. Đóng gói và báo cáo

- Abstract đổi thì xuất abstract dạng chữ thuần ra file (lấy từ nguồn, thay macro bằng số đã render) và nhắc người dùng dán lại trên HotCRP.
- Người dùng dùng Overleaf thì gói các file đã đổi thành zip giữ nguyên đường dẫn, và nhắc soát lại 12 trang sau khi Overleaf build, vì bản TeX khác có thể lệch chỗ ngắt trang.
- Báo cáo theo khuôn dưới đây.

## Ngoại lệ được giữ

Các mục sau không tính là vi phạm, script đã tự xếp riêng. Vẫn nêu trong báo cáo để người dùng biết:

- dấu ";" ở dòng CCS Concepts do acmart sinh;
- dấu ";" và dấu gạch trong danh mục tài liệu tham khảo (khoảng trang, tên bài được trích, URL);
- dấu gạch trong dãy trích dẫn gộp do mẫu ACM sinh khi ba trích dẫn liền số;
- `--` là cú pháp vẽ đường của TikZ;
- kết quả vốn là một khoảng, tính là một số;
- chữ nằm trong ảnh không có file nguồn;
- cỡ chữ bảng nhỏ hơn 10 pt có từ trước (không tự nâng vì vượt trang, không tự thu thêm, hỏi người dùng).

## Khi người dùng chỉ cần prompt

Nếu người dùng muốn một prompt để dán cho agent khác (repo khác, lane khác) thay vì nhờ sửa trực tiếp, dùng hai prompt gốc trong `references/prompts-goc.md`. Ghép thành một, giữ nguyên các mục, đổi tên hội nghị và giới hạn trang nếu cần, và thêm các bẫy trong `references/loi-chung.md` mục 4 nếu agent kia không có skill này.

## Khuôn báo cáo

```markdown
Đã sửa theo 12 luật trình bày trên nhánh `<nhánh>`, chưa commit. <một câu về trạng thái build và giới hạn trang>

**PDF mới:** <đường dẫn đầy đủ>

### Bảng thay đổi
| Luật | Ở đâu (trang, mục, hình, bảng) | Sửa thế nào |

### Danh sách đóng góp mới (nguyên văn)

### Khai báo LLM
- Đã bỏ: <câu cũ, vị trí>
- Acknowledgments chỉ còn câu bắt buộc
- Câu nhắc AI còn lại và lý do giữ (hoặc câu đang chờ người dùng quyết)

### Luật bỏ qua vì bài ngoài phạm vi (nếu có)

### Chưa sửa được và lý do

### Kết quả kiểm
<số trước và sau từ paper_qa.py: lỗi build, References ở trang mấy, chỗ nhắc sai trang, tiêu đề hai dòng, câu dẫn, dấu ";" nguồn và PDF, gạch ngang, macro và trích dẫn, cỡ chữ>

### Abstract mới (nếu đổi)
<chữ thuần, nhắc cập nhật HotCRP>
```

## Cập nhật skill

Dùng mục này khi người dùng muốn thêm góp ý mới, luật mới hay lỗi mới gặp vào skill. Đọc hết `SKILL.md` và hai file trong `references/` trước khi sửa.

### Không trùng bản cũ

Đối chiếu từng ý mới với ràng buộc cứng, các luật, mục ngoại lệ và `references/loi-chung.md`, rồi xếp vào một trong bốn trường hợp:

| Trường hợp | Làm gì |
|---|---|
| Đã có, cùng nghĩa (kể cả khác lời) | Không thêm. Báo người dùng ý đó đã nằm ở luật hay mục nào |
| Mở rộng hay làm rõ một luật cũ | Sửa ngay trong luật cũ, không tạo luật mới |
| Ngược với luật cũ | Không tự chọn. Hỏi người dùng, sửa luật cũ theo câu trả lời và ghi ngày đổi |
| Thật sự mới | Thêm thành luật mới, đánh số tiếp theo |

Không đánh số lại luật cũ, vì báo cáo, prompt và ghi chú cũ trỏ tới luật theo số. Lỗi mới gặp thì thêm một dòng vào đúng bảng trong `references/loi-chung.md`. Lỗi đã có thì chỉ bổ sung bài vào cột "Gặp ở", hoặc cách sửa mới vào cột cuối.

### Ghi rõ phạm vi áp dụng

Mười hai luật hiện có áp dụng cho mọi bài. Luật mới chỉ áp dụng cho một loại bài nhất định thì ghi ngay sau tiêu đề in đậm của luật:

> **Chỉ áp dụng cho:** <loại bài và dấu hiệu nhận ra>

Ví dụ loại bài: bài có phụ lục, bài có định lý và chứng minh, bài nộp một hội nghị cụ thể, bài double-blind. Mô tả bằng dấu hiệu kiểm được, như có `\appendix`, có môi trường `theorem`, tên hội nghị trong CFP, không mô tả mơ hồ. Người dùng chưa nói rõ phạm vi thì hỏi, không tự coi là áp dụng cho mọi bài.

### Ghi nguồn

Mỗi luật mới ghi đợt góp ý, ngày và người góp ý. Thêm đợt mới vào đoạn giới thiệu ở đầu file, đặt luật mới dưới một tiêu đề đợt mới (ví dụ "### Trích dẫn (đợt 3)"). Prompt gốc của đợt mới chép nguyên văn vào `references/prompts-goc.md`.

### Sửa đồng bộ

- Số luật ở mọi chỗ nhắc tới: `description`, đoạn giới thiệu, tiêu đề mục luật, khuôn báo cáo, README nếu có.
- `description`: thêm tên luật mới vào danh sách luật, giữ dưới 1024 ký tự.
- Luật kiểm tự động được thì thêm phép kiểm vào `scripts/paper_qa.py` và thử với một ca đúng, một ca sai. Không kiểm tự động được thì thêm vào đoạn liệt kê những thứ phải xem bằng mắt ở bước 3 của quy trình.
- Luật có phạm vi thì script chỉ chạy phép kiểm đó khi bài thuộc phạm vi, và in rõ là đã bỏ qua khi bài ngoài phạm vi.

### Kiểm sau khi sửa

Chạy `paper_qa.py` trên một bài thật để chắc script không hỏng. Tìm dấu gạch ngang dài hay vừa trong mọi file đã sửa. Nếu skill có bản công khai, ẩn tên bài và chi tiết chưa công bố trước khi đẩy lên, không chép thẳng bản trên máy.

## Tài nguyên

- `scripts/paper_qa.py`: chỉ đọc, không sửa file. Kiểm build log, `??`, trang bắt đầu References, chỗ nhắc float khác trang, float không được nhắc, tiêu đề hai dòng, câu dẫn section, dấu ";" và gạch ngang ở cả nguồn lẫn PDF, câu khai báo LLM, câu có nhiều số ở abstract và intro, khuôn danh sách đóng góp. Với `--before`: khoá trích dẫn, macro số liệu, con số gõ tay, lệnh thu cỡ chữ và các dòng đụng tới class, lề, giãn dòng. Cần `pdftotext` trong PATH.
- `references/loi-chung.md`: danh mục lỗi đã gặp ở bốn bài, cách sửa đã dùng, bẫy khi sửa và những thứ thường còn lại.
- `references/prompts-goc.md`: nguyên văn hai prompt đã dùng.
