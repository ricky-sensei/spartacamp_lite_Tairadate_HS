"""コースのタイル・見本のコース・見本BGMを、最初の状態に作り直すツール。

コースをいじりすぎて元に戻したくなったときなどに使う。
自分で描いたキャラ（イメージバンク0）はそのまま残る。

使い方（VSCodeで student フォルダを開いて、ターミナルで実行する）

    python tools/build_resources.py

作り直すもの
- character.pyxres
  - イメージバンク1：コースのタイル（空白・地面・トゲ・ジャンプ台・コイン、各16x16）
  - タイルマップ0〜2：見本のコース（3枚を横につなげて1本のコースにする）
  - 作り直す前の character.pyxres は、character_backup.pyxres として残す
- bgm/sample_bgm.ogg：見本BGM（PyxelのMMLで作った曲。約45秒）
  - ffmpeg というソフトが入っているパソコンだけ。入っていなければ作らずに飛ばす
"""
import os
import shutil
import subprocess
import sys

import pyxel

HERE = os.path.dirname(os.path.abspath(__file__))
STUDENT = os.path.dirname(HERE)  # student フォルダ
PYXRES = os.path.join(STUDENT, "character.pyxres")
BACKUP = os.path.join(STUDENT, "character_backup.pyxres")

TILE_IMG = 1  # コースのタイルを置くイメージバンク
COURSE_TILEMAPS = [0, 1, 2]  # コースに使うタイルマップ
TILEMAP_PX = 256 * 8  # タイルマップ1枚の横幅（ピクセル）
ROWS = 9  # 画面の縦のマス数（16x16のマス）

# 部品の番号（イメージバンク1の、左から何番目の16x16か）
EMPTY, GROUND, SPIKE, PAD, COIN = 0, 1, 2, 3, 4


def draw_tiles():
    img = pyxel.images[TILE_IMG]
    img.cls(0)

    # 地面（16,0）：緑の上面と茶色のブロック
    img.rect(16, 0, 16, 16, 4)
    img.rect(16, 0, 16, 3, 11)
    img.rectb(16, 0, 16, 16, 2)

    # トゲ（32,0）：白い三角形
    img.tri(32, 15, 47, 15, 39.5, 1, 7)
    img.trib(32, 15, 47, 15, 39.5, 1, 13)

    # ジャンプ台（48,0）：下の方にある黄色い台
    img.rect(48, 11, 16, 5, 10)
    img.rect(50, 9, 12, 2, 9)

    # コイン（64,0）：黄色い丸
    img.circ(71.5, 7.5, 6, 10)
    img.circb(71.5, 7.5, 6, 9)
    img.rect(71, 4, 2, 8, 9)


def put(course, col, row, part):
    """16x16のマス（col, row）に部品を置く。コースは複数のタイルマップにまたがる。"""
    px = col * 16
    tm = COURSE_TILEMAPS[px // TILEMAP_PX]
    tx = (px % TILEMAP_PX) // 8
    ty = row * 2
    for dy in range(2):
        for dx in range(2):
            pyxel.tilemaps[tm].pset(tx + dx, ty + dy, (part * 2 + dx, dy))
    course[col] = course.get(col, {})
    course[col][row] = part


def build_course():
    for tm in COURSE_TILEMAPS:
        pyxel.tilemaps[tm].imgsrc = TILE_IMG
        pyxel.tilemaps[tm].cls((0, 0))

    total_cols = len(COURSE_TILEMAPS) * TILEMAP_PX // 16
    course = {}
    ground_row = ROWS - 1

    # 地面を一番下の段に敷く
    for col in range(total_cols):
        put(course, col, ground_row, GROUND)

    # 障害物のパターン（左からの位置は、前のパターンからの間隔）
    # "s"=トゲ、"g"=地面ブロック（上に乗れる）、"p"=ジャンプ台、"c"=コイン
    # 文字列の各行が下から1段目、2段目…を表す
    patterns = [
        ["s"],
        ["s"],
        ["ss"],
        ["s", "", "c"],  # トゲの上（2段上）にコイン
        ["ss"],
        ["g", "", "c"],  # ブロックに乗って、その上のコインを取る
        ["s    s"],
        ["p ss", "", "", "", "", "   c"],  # ジャンプ台で大ジャンプしてトゲを越え、空中のコインを取る
        ["gg", "", "", "c"],
        ["s   s"],
        ["ss", "", "", "c"],
        ["g   g"],
        ["p ss", "", "", "", "", "   c"],
        ["ss"],
        ["gg gg"],
        ["s    s    s"],
        ["c c c"],
        ["ss", "", "", "c"],
    ]
    col = 16  # 最初の16マス（1画面分）は何も置かない
    gap = 9
    i = 0
    while col < total_cols - 20:
        pattern = patterns[i % len(patterns)]
        width = max(len(line) for line in pattern)
        for level, line in enumerate(pattern):
            row = ground_row - 1 - level
            for k, ch in enumerate(line):
                part = {"s": SPIKE, "g": GROUND, "p": PAD, "c": COIN}.get(ch)
                if part is not None:
                    put(course, col + k, row, part)
        col += width + gap
        i += 1
        if i % len(patterns) == 0:
            gap = max(6, gap - 1)  # 一周するごとに少しずつ間隔をつめて難しくする


def build_bgm():
    melody = (
        "T150 Q85 @1 V70 O4 L8 "
        "[ C E G >C< G E C E  D F A >D< A F D F  E G B >E< B G E G  F A >C F C< A F A ]6"
    )
    bass = (
        "T150 Q70 @0 V100 O2 L4 "
        "[ C C G G  D D A A  E E B B  F F >C C< ]6"
    )
    drum = "T150 Q30 @3 V40 O6 L8 [ CRCR CRCR CRCR CRCR ]24"

    if shutil.which("ffmpeg") is None:
        print("ffmpeg が見つからないので、BGMは作り直さずにそのままにするよ。")
        return
    os.makedirs(os.path.join(STUDENT, "bgm"), exist_ok=True)
    tmp = os.path.join(HERE, "_tmp")
    os.makedirs(tmp, exist_ok=True)
    wavs = []
    for i, code in enumerate([melody, bass, drum]):
        pyxel.sounds[i].mml(code)
        path = os.path.join(tmp, f"part{i}.wav")
        pyxel.sounds[i].save(path, 45)
        wavs.append(path)

    out = os.path.join(STUDENT, "bgm", "sample_bgm.ogg")
    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for w in wavs:
        cmd += ["-i", w]
    cmd += [
        "-filter_complex", f"amix=inputs={len(wavs)}:normalize=0,volume=2.5",
        # ffmpeg内蔵のVorbisエンコーダはステレオのみ対応のため2chで書き出す
        "-t", "45", "-ac", "2", "-ar", "22050", "-c:a", "vorbis", "-strict", "-2", out,
    ]
    subprocess.run(cmd, check=True)
    shutil.rmtree(tmp)
    print("BGM:", out)


def main():
    print("コースのタイルと見本のコースを、最初の状態に作り直すよ。")
    print("タイルマップエディタで改造したコースは、元に戻ってしまう（キャラの絵はそのまま残る）。")
    if input("作り直していい？ (y/n): ").strip().lower() != "y":
        print("やめたよ。何も変えていないので安心してね。")
        return

    pyxel.init(256, 144, title="build resources")
    if os.path.isfile(PYXRES):
        shutil.copy(PYXRES, BACKUP)
        print("作り直す前のファイルを残したよ:", BACKUP)
        pyxel.load(PYXRES)  # 自分のキャラ（イメージバンク0）を読み込んでおく
    draw_tiles()
    build_course()
    pyxel.save(PYXRES)
    print("pyxres:", PYXRES)
    build_bgm()
    print("できた！")
    sys.stdout.flush()  # pyxel.quit() で終わる前に、表示を出しきる
    pyxel.quit()


main()
