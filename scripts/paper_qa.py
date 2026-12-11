"""Kiểm trình bày một paper LaTeX sau khi build. Chỉ đọc, không sửa file nào.

Cách chạy (cần pdftotext và pdfinfo của xpdf hoặc poppler trong PATH):
  python paper_qa.py --tex <thư mục manuscript> --pdf <file pdf>
                     [--main main.tex] [--log <file .log>] [--body-pages 12]
                     [--before <bản chụp thư mục manuscript trước khi sửa>]
                     [--macro "\\\\Gx\\{([^}]+)\\}"] [--all-pages]

Chỉ quét các file .tex mà file chính thật sự \\input tới. Mỗi mục in PASS, FAIL hoặc
REVIEW. FAIL là vi phạm luật, cần sửa. REVIEW là chỗ người phải đọc lại. Mã thoát 1 nếu
có FAIL.
"""
import argparse
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
LLM_SENTENCE = 'We used large language models (LLMs) for code assistance and manuscript polishing.'
DASH = '\u2013\u2014'
fails = 0


def say(status, msg):
    global fails
    fails += status == 'FAIL'
    print(f'[{status}] {msg}')


def flat(s):
    return re.sub(r'\s+', ' ', s).strip()


def key(s):
    return re.sub(r'[^a-z0-9]', '', s.lower())


# ---------- nguồn LaTeX ----------

def strip_comments(t):
    return '\n'.join(re.sub(r'(?<!\\)%.*', '', l) for l in t.splitlines())


def find_main(root, pdf, main):
    if main:
        return Path(root) / main
    cands = [p for p in Path(root).rglob('*.tex') if '\\documentclass' in strip_comments(p.read_text(encoding='utf-8', errors='replace'))]
    same = [p for p in cands if p.stem == Path(pdf).stem]
    if same or len(cands) == 1:
        return (same or cands)[0]
    sys.exit(f'Không đoán được file chính trong {cands}, hãy truyền --main')


def tex_files(root, main_rel):
    """File chính và mọi file nó \\input, \\include hay \\...input tới (đệ quy)."""
    root = Path(root)
    seen, todo = [], [root / main_rel]
    while todo:
        f = todo.pop(0)
        if not f.suffix:
            f = f.with_suffix('.tex')
        if f in seen or not f.exists():
            continue
        seen.append(f)
        t = strip_comments(f.read_text(encoding='utf-8', errors='replace'))
        for a, b in re.findall(r'\\\w*input\*?\{([^}#]+)\}|\\include\{([^}#]+)\}', t):
            todo.append(root / (a or b).strip())
    return seen


def body_of(path):
    t = strip_comments(path.read_text(encoding='utf-8', errors='replace'))
    i = t.find('\\begin{document}')
    return t[i:] if i >= 0 else t


def prose(t):
    """Bỏ phần không phải văn bản: hình TikZ, công thức, URL, màu, lệnh độ dài, tham chiếu."""
    t = re.sub(r'\\begin\{(tikzpicture|axis|groupplot|lstlisting|verbatim|minted)\}.*?\\end\{\1\}', ' ', t, flags=re.S)
    t = re.sub(r'\\begin\{(equation|align|gather|multline)\*?\}.*?\\end\{\1\*?\}', ' ', t, flags=re.S)
    t = re.sub(r'\\\[.*?\\\]|\$[^$]*\$', ' ', t, flags=re.S)
    t = re.sub(r'\\(url|href|doi|path)\{[^}]*\}', ' ', t)
    t = re.sub(r'\\(definecolor|setlength|addtolength|hspace|vspace|includegraphics|\w*input|include)\*?(\[[^\]]*\])?\{[^}]*\}(\{[^}]*\})?(\{[^}]*\})?', ' ', t)
    t = re.sub(r'\\(begin|end)\{(tabular\*?|tabularx|array)\}(\{[^}]*\})?(\{[^{}]*(\{[^}]*\}[^{}]*)*\})?', ' ', t)
    t = re.sub(r'\\(label|ref|cref|Cref|autoref|eqref|cite|citep|citet|cmidrule)(\([^)]*\))?\{[^}]*\}', ' ', t)
    return t


def simple_macros(files):
    """Macro chữ đơn giản như \\newcommand{\\sys}{MySystem\\xspace}."""
    m = {}
    for f in files:
        for name, val in re.findall(r'\\(?:re)?newcommand\{?\\(\w+)\}?\{([A-Za-z][\w .-]*?)(?:\\xspace)?\}', f.read_text(encoding='utf-8', errors='replace')):
            m[name] = val
    return m


TITLE = re.compile(r'\\(section|subsection)\*?(?:\[[^\]]*\])?\{((?:[^{}]|\{[^{}]*\})*)\}')


def titles(files, macros):
    """(kiểu, tiêu đề gốc, các mảnh chữ đã biết) cho mỗi \\section và \\subsection."""
    out = []
    for f in files:
        for kind, title in TITLE.findall(body_of(f)):
            t = re.sub(r'\\(ref|cref|Cref|autoref|eqref|cite\w*|label)\{[^}]*\}', '\x00', title)
            t = re.sub(r'\\(\w+)', lambda m: macros.get(m.group(1), '\x00'), t)
            frags = [key(x) for x in re.sub(r'[{}~]', ' ', t).split('\x00')]
            frags = [x for x in frags if x]
            if frags:
                out.append((kind, title, frags, f.name))
    return out


# ---------- PDF ----------

def pdf_lines(pdf, known_titles):
    """Dòng chữ của PDF (chế độ -raw) kèm trang và vùng: body, refs, appendix. Bỏ đầu trang."""
    out = subprocess.run(['pdftotext', '-enc', 'UTF-8', '-raw', str(pdf), '-'], capture_output=True).stdout.decode('utf-8', 'replace')
    pages = out.split('\f')
    if pages and not pages[-1].strip():
        pages.pop()
    per = [[flat(l) for l in p.splitlines() if l.strip()] for p in pages]
    cnt = Counter(l for p in per for l in set(p))
    header = {l for l, c in cnt.items() if c >= 3} if len(per) >= 3 else set()
    res, region = [], 'body'
    for i, p in enumerate(per, 1):
        for l in p:
            if l in header or re.fullmatch(r'\d{1,4}', l):
                continue
            if region == 'body' and re.fullmatch(r'REFERENCES|References', l):
                region = 'refs'
            elif region == 'refs':
                m = re.match(r'^[A-Z](?:\.\d+)?\s+(.+)$', l)
                if m and key(m.group(1)) in known_titles:
                    region = 'appendix'
            res.append((i, l, region))
    return res, len(per)


def joined(lines):
    """Ghép dòng thành đoạn, nối chữ bị ngắt bằng gạch nối cuối dòng."""
    t = '\n'.join(lines)
    return flat(re.sub(r'(?<=[a-z])-\n(?=[a-z])', '', t))


# ---------- các phép kiểm ----------

def check_build(log, lines, npages, body_pages):
    print('\n== Build')
    if log and Path(log).exists():
        L = Path(log).read_text(encoding='utf-8', errors='replace')
        errs = len(re.findall(r'^! ', L, flags=re.M))
        undef = len(re.findall(r'(Reference|Citation) `[^\']*\' on page \d+ undefined', L))
        over = len(re.findall(r'^Overfull \\hbox', L, flags=re.M))
        say('PASS' if errs == 0 else 'FAIL', f'lỗi LaTeX: {errs}')
        say('PASS' if undef == 0 else 'FAIL', f'tham chiếu hoặc trích dẫn treo: {undef}')
        say('PASS' if over == 0 else 'FAIL', f'overfull hbox: {over}')
    else:
        say('REVIEW', f'không thấy file log {log}, bỏ qua đếm lỗi build')
    q = sum(l.count('??') for _, l, _ in lines)
    say('PASS' if q == 0 else 'FAIL', f'"??" trong PDF: {q}')
    ref = next((i for i, _, r in lines if r == 'refs'), None)
    if ref is None:
        say('REVIEW', 'không tìm thấy tiêu đề References')
        return body_pages
    body_on_ref_page = any(i == ref and r == 'body' for i, _, r in lines)
    ok = ref <= body_pages or (ref == body_pages + 1 and not body_on_ref_page)
    say('PASS' if ok else 'FAIL', f'References bắt đầu ở trang {ref}' + (', đầu trang' if not body_on_ref_page else '') +
        f' (thân bài tối đa {body_pages} trang), PDF {npages} trang')
    return ref


def check_floats(lines, npages, body_pages, all_pages):
    print('\n== Hình và bảng cùng trang với chỗ nhắc')
    text = {i: joined([l for p, l, r in lines if p == i and r != 'refs']) for i in range(1, npages + 1)}
    where = {}
    for i, t in text.items():
        for kind, n in re.findall(r'\b(Figure|Table|Algorithm)\s+(\d+)\s*:', t):
            where.setdefault((kind, n), i)
    norm = {'Figures': 'Figure', 'Fig.': 'Figure', 'Tables': 'Table', 'Algorithms': 'Algorithm'}
    mentioned, bad, later = set(), [], []
    for i, t in text.items():
        for m in re.finditer(r'\b(Figures?|Fig\.|Tables?|Algorithms?)\s+(\d+)((?:\s*(?:,|and|to|or)\s*\d+)*)(?![\d:])', t):
            kind = norm.get(m.group(1), m.group(1))
            nums = [int(x) for x in re.findall(r'\d+', m.group(2) + m.group(3))]
            if ' to ' in m.group(3) and len(nums) == 2:
                nums = list(range(nums[0], nums[1] + 1))
            for n in nums:
                k = (kind, str(n))
                if (m.end() < len(t) and t[m.end():m.end() + 1] == ':') or k not in where:
                    continue
                mentioned.add(k)
                if where[k] != i:
                    msg = f'  tr.{i}: "{m.group(0)}" nhưng {kind} {n} nằm ở tr.{where[k]}'
                    (bad if i <= body_pages else later).append(msg)
    say('PASS' if not bad else 'FAIL', f'chỗ nhắc trong {body_pages} trang đầu trỏ sang trang khác: {len(bad)}')
    print('\n'.join(bad)) if bad else None
    if later:
        say('REVIEW', f'phụ lục có {len(later)} chỗ nhắc trỏ sang trang khác' + ('' if all_pages else ' (thêm --all-pages để liệt kê)'))
        print('\n'.join(later)) if all_pages else None
    never = sorted((k for k in where if k not in mentioned), key=lambda k: (k[0], int(k[1])))
    say('PASS' if not never else 'FAIL', 'float không được nhắc trong chữ: ' + (', '.join(f'{k} {n}' for k, n in never) or '0'))
    if where.get(('Figure', '1'), 1) != 1:
        say('REVIEW', f'Figure 1 nằm ở trang {where[("Figure", "1")]}, góp ý muốn ở trang 1')


def check_titles(tl, pdf):
    print('\n== Tiêu đề một dòng')
    out = subprocess.run(['pdftotext', '-enc', 'UTF-8', '-raw', str(pdf), '-'], capture_output=True).stdout.decode('utf-8', 'replace')
    keys = [key(l) for l in out.splitlines()]
    bad = [f'  {kind} "{title}" ({fn})' for kind, title, frags, fn in tl
           if not any(re.search('.*'.join(map(re.escape, frags)), k) for k in keys)]
    say('PASS' if not bad else 'FAIL', f'{len(tl)} tiêu đề, {len(bad)} không nằm gọn trên một dòng')
    print('\n'.join(bad)) if bad else None


def check_intros(files):
    print('\n== Câu dẫn dưới section có subsection')
    bad, n = [], 0
    for f in files:
        t = body_of(f)
        for m in re.finditer(r'\\section\*?\{((?:[^{}]|\{[^{}]*\})*)\}', t):
            nsec, nsub = t.find('\\section', m.end()), t.find('\\subsection', m.end())
            if nsub == -1 or (nsec != -1 and nsec < nsub):
                continue
            n += 1
            mid = re.sub(r'\\begin\{(table|figure)\*?\}.*?\\end\{\1\*?\}', ' ', t[m.end():nsub], flags=re.S)
            mid = re.sub(r'\\(label|providecommand|newcommand|renewcommand|\w*input)[^\n]*', ' ', mid)
            if len(flat(mid)) < 40:
                bad.append(f'  "{m.group(1)}" ({f.name})')
    say('PASS' if not bad else 'FAIL', f'{n} section có subsection, {len(bad)} thiếu câu dẫn')
    print('\n'.join(bad)) if bad else None


def source_hits(files, pattern):
    hits = []
    for f in files:
        if 'macro' in f.name.lower():
            continue
        for line in prose(body_of(f)).splitlines():
            if re.search(pattern, line):
                hits.append(f'  {f.name}: {line.strip()[:120]}')
    return hits


def check_semicolons(files, lines):
    print('\n== Dấu chấm phẩy')
    src = source_hits(files, ';')
    say('PASS' if not src else 'FAIL', f'dòng nguồn có ";" trong văn bản: {len(src)}')
    print('\n'.join(src[:40])) if src else None
    ok, bad, ccs = Counter(), [], False
    for i, l, r in lines:
        if i == 1 and l.startswith('CCS Concepts'):
            ccs = True
        if i == 1 and l.startswith(('Keywords', 'ACM Reference')):
            ccs = False
        for _ in range(l.count(';')):
            if r == 'refs':
                ok['tài liệu tham khảo'] += 1
            elif ccs:
                ok['dòng CCS Concepts do acmart sinh'] += 1
            else:
                bad.append(f'  tr.{i}: {l[:120]}')
    say('PASS' if not bad else 'FAIL', f'";" hiện trong PDF ngoài ngoại lệ: {len(bad)}' + (f' (ngoại lệ: {dict(ok)})' if ok else ''))
    print('\n'.join(bad[:40])) if bad else None


def in_citation(line, pos):
    """Dấu ở vị trí pos nằm trong ngoặc trích dẫn chỉ gồm số, dấu phẩy và dấu gạch (dấu ] có thể rơi sang dòng sau)."""
    lb = line.rfind('[', 0, pos)
    if lb < 0:
        return False
    rb = line.find(']', pos)
    seg = line[lb + 1:rb if rb >= 0 else len(line)]
    return re.fullmatch(r'[\d,\s' + DASH + ']+', seg) is not None


def check_dashes(files, lines):
    print('\n== Gạch ngang dài và vừa')
    src = source_hits(files, f'[{DASH}]|(?<![-<|])--(?![->|])')
    say('PASS' if not src else 'FAIL', f'dòng nguồn có --, --- hoặc dấu gạch unicode: {len(src)}')
    print('\n'.join(src[:40])) if src else None
    ok, bad = Counter(), []
    for i, l, r in lines:
        for m in re.finditer(f'[{DASH}]', l):
            if r == 'refs':
                ok['tài liệu tham khảo (khoảng trang, tên bài)'] += 1
            elif in_citation(l, m.start()):
                ok['dãy trích dẫn gộp do mẫu ACM sinh'] += 1
            else:
                bad.append(f'  tr.{i}: {l[:120]}')
    say('PASS' if not bad else 'FAIL', f'dấu gạch hiện trong PDF ngoài ngoại lệ: {len(bad)}' + (f' (ngoại lệ: {dict(ok)})' if ok else ''))
    print('\n'.join(bad[:40])) if bad else None


def check_llm(files, lines):
    print('\n== Khai báo dùng LLM')
    # Nguồn: đúng từng chữ, hoa thường và dấu câu, chỉ bỏ qua khoảng trắng.
    src = flat(' '.join(strip_comments(f.read_text(encoding='utf-8', errors='replace')) for f in files))
    acks = re.search(r'\\begin\{acks\}(.*?)\\end\{acks\}|\\section\*?\{Acknowledg\w*\}(.*?)(?=\\section|\\bibliography|\\appendix|\\end\{document\}|$)', src, re.S)
    body = (acks.group(1) or acks.group(2)) if acks else ''
    ns, na = src.count(LLM_SENTENCE), body.count(LLM_SENTENCE)
    ok = ns == 1 and na == 1
    say('PASS' if ok else 'FAIL', f'nguồn: câu nguyên văn xuất hiện {ns} lần, {na} lần trong Acknowledgments (cần đúng 1 và nằm trong đó)'
        + ('' if acks else ', chưa có Acknowledgments'))
    text = joined([l for _, l, r in lines if r != 'refs'])
    k = key(LLM_SENTENCE)
    n = key(text).count(k)
    say('PASS' if n == 1 else 'FAIL', f'PDF: câu bắt buộc xuất hiện {n} lần (cần đúng 1)')
    hits = [s for s in re.split(r'(?<=[.!?])\s+', text)
            if re.search(r'\bLLMs?\b|language model|\bAI\b|AI-assisted|ChatGPT|\bGPT|Gemini|Claude|Copilot', s) and k not in key(s)]
    if hits:
        say('REVIEW', f'{len(hits)} câu khác nhắc tới LLM hay AI: giữ nếu AI là đối tượng nghiên cứu, hỏi người dùng nếu câu nói AI đã làm một phần việc nghiên cứu hay viết bài')
        for s in hits[:30]:
            print(f'  - {s[:200]}')


def numbers_in(sentence):
    s = re.sub(r'\[[\d,\s' + DASH + r'-]+\]', ' ', sentence)
    s = re.sub(r'§\s*\d+(\.\d+)*|\b(Figures?|Tables?|Algorithm|Appendix|Section|Eq\.?)\s+[A-Z]?\d*(\.\d+)*', ' ', s)
    s = re.sub(r'\b(\d{1,2}):(\d{2})\b', r'\1', s)
    s = re.sub(r'(\d[\d,.]*)\s*%?\s*(of|/|to|out of)\s*(\d[\d,.]*)', r'\1', s)
    s = re.sub(r'\[(\d[\d.]*),\s*(\d[\d.]*)\]', r'\1', s)
    return re.findall(r'(?<![A-Za-z\d])\d+(?:[.,]\d+)*', s)


def check_result_sentences(lines, known_titles):
    print('\n== Abstract và intro: mỗi câu tối đa một con số')
    first = [(i, l) for i, l, r in lines if i <= 4 and r == 'body']
    spans, cur = {'abstract': [], 'intro': []}, None
    for i, l in first:
        if re.fullmatch(r'ABSTRACT|Abstract', l):
            cur = 'abstract'
            continue
        if cur == 'abstract' and l.startswith(('CCS Concepts', 'Keywords', 'ACM Reference')):
            cur = None
        if re.fullmatch(r'1\s+(INTRODUCTION|Introduction)', l):
            cur = 'intro'
            continue
        if cur == 'intro' and re.match(r'^2\s+\S', l) and key(l[1:]) in known_titles:
            break
        if cur and not re.match(r'^(Figure|Table) \d+:', l):
            spans[cur].append(l)
    for name, ls in spans.items():
        if not ls:
            say('REVIEW', f'không tách được {name} từ PDF, kiểm bằng mắt')
            continue
        many = [s for s in re.split(r'(?<=[.!?])\s+(?=[A-Z(])', joined(ls)) if len(numbers_in(s)) > 1]
        say('PASS' if not many else 'REVIEW', f'{name}: {len(many)} câu có từ hai số trở lên ("5 to 60", "3 of 10", "[1.2, 3.4]" tính là một)')
        for s in many:
            print(f'  - {s[:220]}')


def check_contributions(files):
    print('\n== Danh sách đóng góp')
    for f in files:
        t = body_of(f)
        m = re.search(r'Contributions\.?\}?', t)
        if not m:
            continue
        after = t[m.end():m.end() + 8000]
        if not re.match(r'.{0,300}?\\begin\{enumerate\}', after, flags=re.S):
            say('FAIL', f'{f.name}: đoạn Contributions không theo sau bởi danh sách \\begin{{enumerate}}')
            return
        items = re.split(r'\\item\b', after[:after.find('\\end{enumerate}')])[1:]
        good = [x for x in items if re.match(r'\s*\\textbf\{(?:[^{}]|\{[^{}]*\})*(\\S|§|Section|Appendix)', x)]
        say('PASS' if items and len(good) == len(items) else 'FAIL',
            f'{f.name}: {len(items)} mục, {len(good)} mục mở bằng tiêu đề in đậm kèm tham chiếu mục')
        return
    say('REVIEW', 'không tìm thấy đoạn "Contributions." trong nguồn')


def check_before(root, main_rel, before, macro):
    print('\n== So với bản trước khi sửa')
    a, b = tex_files(before, main_rel), tex_files(root, main_rel)
    if not a:
        say('REVIEW', f'không thấy {main_rel} trong {before}')
        return
    cite = lambda fs: {k.strip() for f in fs for g in re.findall(r'\\cite[pt]?\*?(?:\[[^\]]*\])?\{([^}]*)\}', body_of(f)) for k in g.split(',')}
    ca, cb = cite(a), cite(b)
    say('PASS' if ca == cb else 'FAIL', f'khoá trích dẫn: trước {len(ca)}, sau {len(cb)}, mất {sorted(ca - cb)}, thêm {sorted(cb - ca)}')
    if macro:
        rx = re.compile(macro)
        use = lambda fs: {k for f in fs if 'macro' not in f.name.lower() for k in rx.findall(body_of(f))}
        ma, mb = use(a), use(b)
        say('PASS' if ma == mb else 'FAIL', f'macro số liệu: trước {len(ma)}, sau {len(mb)}, mất {sorted(ma - mb)[:20]}, thêm {sorted(mb - ma)[:20]}')
    unit = r'(?!\s*(pt|cm|mm|em|ex|in|bp|sp|\\(linewidth|columnwidth|textwidth|hsize)))'
    nums = lambda fs: {n for f in fs if 'macro' not in f.name.lower()
                       for n in re.findall(r'(?<![\w.\\])\d+(?:[.,]\d+)*' + unit, prose(body_of(f)))}
    na, nb = nums(a), nums(b)
    say('PASS' if na == nb else 'REVIEW', f'con số gõ tay trong văn bản: mất {sorted(na - nb)[:30]}, thêm {sorted(nb - na)[:30]}')
    size = lambda fs: sum(len(re.findall(r'\\(small|footnotesize|scriptsize|tiny|fontsize)\b', body_of(f))) for f in fs)
    sa, sb = size(a), size(b)
    say('PASS' if sb <= sa else 'FAIL', f'lệnh thu cỡ chữ (\\small, \\footnotesize...): trước {sa}, sau {sb}')
    lay = lambda fs: {l.strip() for f in fs for l in strip_comments(f.read_text(encoding='utf-8', errors='replace')).splitlines()
                      if re.search(r'\\(documentclass|geometry|linespread|baselinestretch|setstretch|parskip|fontsize|looseness|enlargethispage)\b|\\vspace\*?\{-', l)}
    la, lb = lay(a), lay(b)
    say('PASS' if la == lb else 'REVIEW', 'dòng đụng tới class, lề, giãn dòng, parskip, looseness, vspace âm: ' +
        ('không đổi' if la == lb else f'mới {sorted(lb - la)[:10]}, bỏ {sorted(la - lb)[:10]}'))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--tex', required=True, help='thư mục chứa nguồn LaTeX')
    ap.add_argument('--pdf', required=True)
    ap.add_argument('--main', help='file chính, tương đối với --tex (mặc định: file có \\documentclass trùng tên pdf)')
    ap.add_argument('--log', help='file .log của lần build (mặc định: cùng tên với pdf)')
    ap.add_argument('--body-pages', type=int, default=12)
    ap.add_argument('--before', help='bản chụp thư mục nguồn trước khi sửa')
    ap.add_argument('--macro', help='regex bắt tên macro số liệu, ví dụ "\\\\Gx\\{([^}]+)\\}"')
    ap.add_argument('--all-pages', action='store_true', help='liệt kê cả chỗ nhắc sai trang trong phụ lục')
    a = ap.parse_args()
    main_path = find_main(a.tex, a.pdf, a.main)
    main_rel = main_path.relative_to(a.tex)
    files = tex_files(a.tex, main_rel)
    tl = titles(files, simple_macros(files))
    known = {''.join(fr) for _, _, fr, _ in tl}
    lines, npages = pdf_lines(a.pdf, known)
    print(f'File chính {main_rel}, {len(files)} file .tex được dùng, PDF {npages} trang')
    check_build(a.log or str(Path(a.pdf).with_suffix('.log')), lines, npages, a.body_pages)
    check_floats(lines, npages, a.body_pages, a.all_pages)
    check_titles(tl, a.pdf)
    check_intros(files)
    check_semicolons(files, lines)
    check_dashes(files, lines)
    check_llm(files, lines)
    check_result_sentences(lines, known)
    check_contributions(files)
    if a.before:
        check_before(a.tex, main_rel, a.before, a.macro)
    print(f'\nTổng: {fails} mục FAIL')
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
