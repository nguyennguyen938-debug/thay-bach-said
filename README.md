# thay-bach-said

Skill cho [Claude Code](https://claude.com/claude-code) để sửa phần trình bày và cách viết của một bài báo LaTeX (ACM sigconf, MobiSys và hội nghị tương tự) theo 12 luật trình bày của thầy Bách. Kèm một script chỉ đọc, kiểm tự động phần lớn các luật trên cả nguồn LaTeX lẫn PDF.

Skill chỉ sửa trình bày: không đổi con số, kết quả, claim hay trích dẫn, không thêm thí nghiệm.

## 12 luật

Bố cục:

1. Không lỗ trắng lớn trong cột ở các trang thân bài.
2. Hình, bảng nằm cùng trang với lần nhắc đầu. Không câu nào trỏ tới float ở trang khác. Mọi float phải được nhắc.
3. Mỗi ô bảng một dòng.
4. Hình là hình ảnh: nhãn vài chữ, chú thích ngắn.
5. Intro đọc được với người ngoài lĩnh vực hẹp.

Cách viết:

6. Đóng góp là danh sách đánh số, mỗi mục có tiêu đề in đậm và mục tham chiếu.
7. Chỉ liệt kê đóng góp thật.
8. Section có subsection phải có câu dẫn.
9. Tiêu đề section và subsection nằm trên một dòng.
10. Không dấu chấm phẩy trong văn bản.
11. Khai báo LLM đúng một câu, nguyên văn, trong Acknowledgments:
    "We used large language models (LLMs) for code assistance and manuscript polishing."
12. Kết quả ở abstract và intro viết thành câu, mỗi câu tối đa một con số.

Thêm một luật chung: không dùng gạch ngang dài hay vừa (em dash, en dash), kể cả `--` và `---` trong LaTeX.

## Cài đặt

```bash
git clone https://github.com/nguyennguyen938-debug/thay-bach-said ~/.claude/skills/thay-bach-said
```

Cần Python 3.10 trở lên và `pdftotext` (Poppler hoặc xpdf) trong PATH.

## Cách dùng

Trong Claude Code, gõ `/thay-bach-said`, hoặc nói "sửa trình bày bài này", "soát PDF trước khi nộp lại".

Chạy riêng script kiểm:

```bash
python ~/.claude/skills/thay-bach-said/scripts/paper_qa.py --tex <thư mục nguồn> --pdf <file pdf> \
  [--before <bản chụp nguồn trước khi sửa>] [--macro "<regex macro số liệu>"] [--body-pages 12]
```

Script in PASS, FAIL hoặc REVIEW cho từng phép kiểm và trả mã thoát 1 nếu có FAIL. Lỗ trắng, ô bảng ngắt dòng và độ dễ đọc của intro vẫn phải xem bằng mắt.

## Thêm luật mới

Làm theo mục "Cập nhật skill" trong `SKILL.md`. Tóm tắt: ý mới trùng luật cũ thì không thêm, ý mở rộng thì sửa trong luật cũ, chỉ ý thật sự mới mới thành luật mới và đánh số tiếp. Luật chỉ áp dụng cho một loại bài thì ghi rõ "Chỉ áp dụng cho: ..." ngay dưới tiêu đề luật.

## Cấu trúc

- `SKILL.md`: ràng buộc, 12 luật, quy trình sửa, ngoại lệ, khuôn báo cáo.
- `scripts/paper_qa.py`: script kiểm tự động.
- `references/loi-chung.md`: các lỗi đã gặp ở bốn bài thật (đã ẩn tên), cách sửa và các bẫy khi sửa.
- `references/prompts-goc.md`: hai prompt gốc, dùng khi cần dán cho một agent không có skill này.
