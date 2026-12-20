"""works 直下の作品を一覧に反映する。実行例: python update_works.py"""

from html import escape
from pathlib import Path
from textwrap import indent
from urllib.parse import quote


HERE = Path(__file__).resolve().parent
WORKS = HERE / "works"
PAGE = HERE / "student_works.html"
START = "<!-- works:start -->"
END = "<!-- works:end -->"


def render_list(files):
    if not files:
        return "<p>作品は準備中です。</p>"

    lines = [f"<h3>ゲーム一覧（{len(files)}作品）</h3>", "<ul>"]
    for path in files:
        url = "works/" + quote(path.name)
        lines.append(
            f'    <li><a href="{url}" target="_blank" rel="noopener">'
            f'{escape(path.stem)}</a></li>'
        )
    lines.append("</ul>")
    return "\n".join(lines)


def main():
    page = PAGE.read_text(encoding="utf-8")
    if page.count(START) != 1 or page.count(END) != 1 or page.index(START) > page.index(END):
        raise SystemExit("一覧の開始・終了コメントを確認してください。HTMLは変更していません。")

    WORKS.mkdir(exist_ok=True)
    files = sorted(
        (p for p in WORKS.iterdir()
         if not p.name.startswith(".") and p.suffix.lower() in {".html", ".htm"}
         and not p.is_symlink() and p.is_file()),
        key=lambda p: (p.name.casefold(), p.name),
    )
    before, _, rest = page.partition(START)
    after = rest.partition(END)[2]
    padding = before.rsplit("\n", 1)[-1]
    if padding.strip():
        padding = ""
    content = indent(render_list(files), padding)
    updated = f"{before}{START}\n{content}\n{padding}{END}{after}"
    if updated != page:
        PAGE.write_text(updated, encoding="utf-8")
        print(f"{PAGE.name} を更新しました（{len(files)}作品）。")
    else:
        print(f"作品一覧に変更はありません（{len(files)}作品）。")


if __name__ == "__main__":
    main()
