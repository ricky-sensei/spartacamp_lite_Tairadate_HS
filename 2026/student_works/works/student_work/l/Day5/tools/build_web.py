"""自分のゲームを、ブラウザで遊べるWeb版（HTMLファイル1つ）にするツール。

使い方（VSCodeで student フォルダを開いて、ターミナルで実行する）

    python tools/build_web.py                 ← day5_start.py をWeb版にする
    python tools/build_web.py my_game.py      ← 別のファイルをWeb版にしたいとき

できあがったHTMLは student/web/ フォルダに入る。ダブルクリックするとブラウザで遊べる
（Pyxelのプログラムをネットから読み込むので、インターネットにつながっている必要がある）。

やっていること
1. ゲームに必要なファイル（指定した .py・character.pyxres・bgm フォルダ）だけを、一時フォルダにコピーする
2. pyxel package で、1つのファイル（.pyxapp）にまとめる
3. pyxel app2html で、HTMLファイルにする
"""
import os
import re
import shutil
import sys
import tempfile

from pyxel.cli import create_html_from_pyxel_app, package_pyxel_app

HERE = os.path.dirname(os.path.abspath(__file__))
STUDENT = os.path.dirname(HERE)  # student フォルダ
OUT_DIR = os.path.join(STUDENT, "web")
NEEDED = ["character.pyxres", "bgm"]  # ゲームと一緒に入れるもの


def game_name(script_path):
    """GAME_TITLE から、HTMLのファイル名に使う名前を作る（英数字だけにする）"""
    with open(script_path, encoding="utf-8") as f:
        m = re.search(r'^GAME_TITLE\s*=\s*"([^"]*)"', f.read(), re.M)
    name = m.group(1) if m else ""
    name = re.sub(r"[^A-Za-z0-9]+", "_", name).strip("_").lower()
    return name or "my_game"


def main():
    script = sys.argv[1] if len(sys.argv) > 1 else "day5_start.py"
    script_path = os.path.join(STUDENT, script)
    if not os.path.isfile(script_path):
        print(f"{script} が student フォルダの中に見つからないよ。ファイル名を確かめてね。")
        sys.exit(1)

    name = game_name(script_path)
    os.makedirs(OUT_DIR, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:
        app_dir = os.path.join(tmp, name)
        os.makedirs(app_dir)
        shutil.copy(script_path, app_dir)
        for item in NEEDED:
            src = os.path.join(STUDENT, item)
            if os.path.isdir(src):
                shutil.copytree(src, os.path.join(app_dir, item))
            elif os.path.isfile(src):
                shutil.copy(src, app_dir)
            else:
                print(f"注意：{item} が見つからないので、入れずに作るよ。")

        cwd = os.getcwd()
        os.chdir(tmp)  # pyxel package と app2html は、今いるフォルダにファイルを作る
        try:
            package_pyxel_app(name, os.path.join(name, os.path.basename(script)))
            create_html_from_pyxel_app(name + ".pyxapp")
        finally:
            os.chdir(cwd)

        out = os.path.join(OUT_DIR, name + ".html")
        shutil.copy(os.path.join(tmp, name + ".html"), out)

    print()
    print("できた！ このファイルをブラウザで開くと遊べるよ：")
    print(out)


main()
