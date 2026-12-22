# ==================================================
# day5 穴埋め版（段階2：曲・クリア・記録・回転ジャンプ）
# ==================================================
# ★穴埋め① 〜 ★穴埋め⑤ を、番号の順に1つずつ書いていこう。
# 穴が空いたままでもゲームは動く。1つ書くたびに実行して、動きがどう変わったか確かめよう。
#
#   【day1】【day2】【day3】【day4】 … その日に勉強したことを使うところ
#   【新しく出てくる】               … day4 までに出てきていない書き方。今は「こう書くんだな」でOK

import pyxel

# ==================================================
# ここを書き換えると、自分のゲームにできる
# ==================================================
BGM_FILE = "bgm/maou_bgm_8bit05.ogg" # 曲のファイル（OGG）
BGM_SEC = 45  # 曲の長さ（秒）。曲が終わったらクリア
BGM_CREDIT = "BGM: sample (made with Pyxel)"  # 曲の作者の表示
GAME_TITLE = "RICKYMAN DASH"  # ゲームの名前

# ==================================================
# ゲームの設定（数字を変えると遊び心地が変わる）
# ==================================================
SCREEN_W = 256  # 画面の横幅（16:9）
SCREEN_H = 144  # 画面の縦幅
FPS = 30  # 1秒間に何回 update と draw をするか

SPEED = 50    # キャラが1回のupdateで右に進む量
JUMP_POWER = 50  # ジャンプの強さ
GRAVITY = 1  # 1回のupdateで落ちる速さが増える量
MAX_FALL = 10  # 落ちる速さの上限
SPIN = 9  # 空中で1回のupdateに回る角度
PLAYER_SCREEN_X = 48  # キャラを表示する画面上のx座標（キャラの代わりに画面が動く）
START_Y = 112  # スタートのときのキャラのy座標（地面の上）

COURSE_TILEMAPS = [0, 1, 2]  # コースに使うタイルマップ（左から順につなげる）
TILEMAP_PX = 256 * 8  # タイルマップ1枚の横幅（ピクセル）

# 部品の番号（イメージバンク1の、左から何番目の16x16の絵か）
EMPTY = 0  # 何もない
GROUND = 1  # 地面
SPIKE = 2  # トゲ

# ==================================================
# キャラとゲームの情報
# ==================================================
# 【day1 辞書型】【day3】day3 の character_info と同じ使い方
player = {
    "x": PLAYER_SCREEN_X,  # コースの上でのx座標
    "y": START_Y,  # y座標
    "speed_y": 0,  # 縦の速さ（マイナスで上、プラスで下）
    "on_ground": True,  # 地面に乗っているか
    "angle": 0,  # 回転の角度
}

game = {
    "state": "title",  # 今の画面（title / play / gameover / clear）
    "wait": 0,  # 画面が切り替わってから何回updateしたか
    "frame": 0,  # プレイを始めてから何回updateしたか
    "progress": 0,  # 今回の進み具合（％）
    "best": 0,  # ベスト記録（％）
    "attempt": 0,  # 挑戦回数
}


# ==================================================
# 便利な関数（ここは完成済み。書き換えなくてOK）
# ==================================================
def tapped():
    """スペースキーか、画面のタップ（マウスのクリック）が押されたらTrue"""
    return pyxel.btnp(pyxel.KEY_SPACE) or pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT)


def tile_at(px, py):
    """コース上の点（px, py）にあるタイルを調べる。
    (部品の番号, タイルマップの番号, タイルのx, タイルのy) を返す"""
    if px < 0 or py < 0 or py >= SCREEN_H:
        return EMPTY, 0, 0, 0
    index = int(px) // TILEMAP_PX
    if index >= len(COURSE_TILEMAPS):
        return EMPTY, 0, 0, 0
    tm = COURSE_TILEMAPS[index]
    tx = (int(px) % TILEMAP_PX) // 8
    ty = int(py) // 8
    u, v = pyxel.tilemaps[tm].pget(tx, ty)
    if v >= 2:
        return EMPTY, tm, tx, ty
    return u // 2, tm, tx, ty


def part_at(px, py):
    """コース上の点（px, py）にある部品の番号を返す"""
    return tile_at(px, py)[0]


def hit_spike(px, py):
    """点（px, py）がトゲの三角形の中に入っていたらTrue"""
    part, tm, tx, ty = tile_at(px, py)
    if part != SPIKE:
        return False
    u, v = pyxel.tilemaps[tm].pget(tx, ty)
    local_x = (u % 2) * 8 + int(px) % 8
    local_y = v * 8 + int(py) % 8
    return local_y >= 6 and abs(local_x - 7.5) <= (local_y - 1) * 0.5


def ground_top(px, py):
    """点（px, py）がある地面ブロックの、一番上のy座標を返す"""
    top = int(py) // 8 * 8
    while part_at(px, top - 1) == GROUND:
        top -= 8
    return top


# ==================================================
# プレイの開始・ミス・クリア
# ==================================================
def start_play():
    """プレイを始める（タイトル画面やゲームオーバー画面でタップしたとき）"""
    player["x"] = PLAYER_SCREEN_X
    player["y"] = START_Y
    player["speed_y"] = 0
    player["on_ground"] = True
    player["angle"] = 0
    game["state"] = "play"
    game["wait"] = 0
    game["frame"] = 0
    game["progress"] = 0

    # ★穴埋め①【day1 辞書型】【day3】挑戦回数 game["attempt"] を1増やそう
    #   いま　：画面の上の「TRY」が、何回やり直しても 0 のまま
    #   書くと：プレイを始めるたびに「TRY」が1ずつ増える
    #   ヒント：day4 の player["x"] = player["x"] + SPEED と同じ形
    game["attempt"] +=1
    # ↓↓↓ ここに書く（穴埋め①）↓↓↓   # ↑↑↑ ここまで ↑
    # 【新しく出てくる】63番のサウンド（読み込んだ曲）を、チャンネル0で最初から流す
    pyxel.play(0, 63)


def miss():
    """壁やトゲに当たったり、下に落ちたりしてミスしたとき"""
    # ★穴埋め④【day2 if】今回の進み具合 game["progress"] が、ベスト記録 game["best"] より大きかったら、
    #   ベスト記録を今回の進み具合に書き換えよう
    #   いま　：画面の上の「BEST」が、ずっと 0% のまま
    #   書くと：ミスしたとき、今までで一番進めた％が「BEST」に残る
    # ↓↓↓ ここに書く（穴埋め④）↓↓↓
    # ↓↓↓ ここに書く（穴埋め④）↓↓↓
    if game["progress"] > game["best"]:
        game["best"] = game["progress"]
# ↑↑↑ ここまで ↑↑↑

    # ↑↑↑ ここまで ↑↑↑
    game["state"] = "gameover"
    game["wait"] = 0
    pyxel.stop(0)  # 【新しく出てくる】チャンネル0の曲を止める


def clear():
    """曲が最後まで流れたとき（ゴール）"""
    game["progress"] = 100
    game["best"] = 100
    game["state"] = "clear"
    game["wait"] = 0
    pyxel.stop(0)


# ==================================================
# update（データを更新する）
# ==================================================
# 【day3 update関数】フレームが移り変わるときに、座標などのデータを更新する関数
def update_play():
    # プレイを始めてから何回updateしたかを数える（完成済み）
    game["frame"] = game["frame"] + 1

    # ★穴埋め②【day1 計算】進み具合 game["progress"] を計算しよう
    #   曲全体のupdateの回数は BGM_SEC * FPS（45秒 × 30回 = 1350回）。
    #   今の回数 game["frame"] が、そのうちの何％かを求める
    #   いま　：画面の上の％が 0% のまま。左上のバーも伸びない
    #   書くと：進むにつれて％が増えて、バーが右に伸びていく
    #   ヒント：「今の回数 × 100 ÷ 全体の回数」。割り算は、答えが整数になる // を使おう
    # ↓↓↓ ここに書く（穴埋め②）↓↓↓
    game["progress"] = game["frame"] * 100 // (BGM_SEC * FPS)
    # ↑↑↑ ここまで ↑↑↑

    # ★穴埋め③【day2 if】【day4 return】game["frame"] が BGM_SEC * FPS 以上になったら、
    #   clear() を呼んで、return で update_play() を終わりにしよう
    #   いま　：曲が終わっても、そのまま走り続ける
    #   書くと：曲が最後まで流れたら「CLEAR!」が出る
    #   ヒント：確かめるときは、一番上の BGM_SEC を 5 にすると、5秒でクリアできる（確かめたら 45 に戻そう）
    # ↓↓↓ ここに書く（穴埋め③）↓↓↓
    # ↓↓↓ ここに書く（穴埋め③）↓↓↓
    # ↓↓↓ ここに書く（穴埋め③）↓↓↓
    if game["frame"] >= BGM_SEC * FPS:
          clear()
          return
# ↑↑↑ ここまで ↑↑↑

    # ↑↑↑ ここまで ↑↑↑

    # ↑↑↑ ここまで ↑↑↑

    player["x"] = player["x"] + SPEED
    x = player["x"]

    if player["on_ground"] and tapped():
        player["speed_y"] = -JUMP_POWER

    # 横から地面ブロック（壁）にぶつかったらミス
    if part_at(x + 15, player["y"] + 3) == GROUND or part_at(x + 15, player["y"] + 12) == GROUND:
        miss()
        return

    # 重力
    player["speed_y"] = player["speed_y"] + GRAVITY
    player["speed_y"] = min(player["speed_y"], MAX_FALL)
    player["y"] = player["y"] + player["speed_y"]
    y = player["y"]

    # 上がっている途中に、頭を地面ブロックにぶつけたらミス
    if player["speed_y"] < 0 and (part_at(x + 2, y) == GROUND or part_at(x + 13, y) == GROUND):
        miss()
        return

    # 落ちているときに足元が地面なら、地面の上に乗る
    player["on_ground"] = False
    if player["speed_y"] >= 0:
        for foot_x in [x + 2, x + 13]:
            if part_at(foot_x, y + 16) == GROUND:
                player["y"] = ground_top(foot_x, y + 16) - 16
                player["speed_y"] = 0
                player["on_ground"] = True
                break
    y = player["y"]

    # 回転ジャンプ
    if player["on_ground"]:
        # 着地したら、90度ずつの向き（0・90・180・270）にそろえる（完成済み）
        # 【新しく出てくる】round() は小数を四捨五入して整数にする。% 360 で 360度を0度に戻している
        player["angle"] = round(player["angle"] / 90) * 90 % 360
    # ★穴埋め⑤【day2 if / else】地面にいないとき（else）は、回転の角度 player["angle"] を SPIN だけ増やそう
    #   いま　：ジャンプしても、キャラはまっすぐのまま
    #   書くと：空中でくるくる回って、着地すると向きがそろう
    # ↓↓↓ ここに書く（穴埋め⑤）↓↓↓
    # ↓↓↓ ここに書く（穴埋め⑤）↓↓↓
    # ↓↓↓ ここに書く（穴埋め⑤）↓↓↓
     # ↓↓↓ ここに書く（穴埋め⑤）↓↓↓
    else:
         player["angle"] = player["angle"] + SPIN
# ↑↑↑ ここまで ↑↑↑

    # ↑↑↑ ここまで ↑↑↑

    # 画面の下に落ちたらミス（コースの先は何もないので、ここで止まる）
    if y > SCREEN_H:
        miss()
        return

    # トゲに当たったらミス（キャラの体の5か所で調べる）
    body = [(x + 4, y + 8), (x + 11, y + 8), (x + 2, y + 15), (x + 13, y + 15), (x + 8, y + 12)]
    for px, py in body:
        if hit_spike(px, py):
            miss()
            return


def update():
    game["wait"] = game["wait"] + 1

    # 【day2 if / elif】今の画面（state）によって、やることを分ける
    if game["state"] == "title":
        if tapped():
            start_play()
    elif game["state"] == "play":
        update_play()
    elif game["state"] == "gameover":
        if game["wait"] > 10 and tapped():
            start_play()
    elif game["state"] == "clear":
        # クリア画面は、少し長め（1秒）に待ってからタップでタイトルに戻る
        if game["wait"] > 30 and tapped():
            game["state"] = "title"
            game["wait"] = 0


# ==================================================
# draw（絵を描く。ここは完成済み）
# ==================================================
def text_center(y, s, col):
    """文字を画面の横の真ん中に書く（文字は1文字4ピクセル）"""
    pyxel.text((SCREEN_W - len(s) * 4) // 2, y, s, col)


def draw_course():
    """コースとキャラを描く。キャラは画面の同じ場所にいて、コースの方を左に動かす"""
    camera_x = player["x"] - PLAYER_SCREEN_X
    for i in range(len(COURSE_TILEMAPS)):
        # 【新しく出てくる】bltm はタイルマップエディタで作ったコースを描く（blt のタイルマップ版）
        pyxel.bltm(i * TILEMAP_PX - camera_x, 0, COURSE_TILEMAPS[i], 0, 0, TILEMAP_PX, SCREEN_H, 0)
    # 【新しく出てくる】rotate= を付けると、絵を回転させて描ける
    pyxel.blt(PLAYER_SCREEN_X, player["y"], 0, 0, 0, 16, 16, 0, rotate=player["angle"])


def draw_hud():
    """進み具合・ベスト記録・挑戦回数を表示する"""
    # 進み具合のバー（黒い線の上に、進んだ分だけ緑の線を重ねる）
    pyxel.rect(0, 0, SCREEN_W, 3, 0)
    pyxel.rect(0, 0, SCREEN_W * game["progress"] // 100, 3, 11)
    # 【day1 str()】数字を文字にして、+ でつなげて表示する
    pyxel.text(4, 6, str(game["progress"]) + "%", 7)
    pyxel.text(40, 6, "BEST " + str(game["best"]) + "%", 10)
    pyxel.text(104, 6, "TRY " + str(game["attempt"]), 7)


def draw():
    pyxel.cls(1)

    if game["state"] == "title":
        text_center(40, GAME_TITLE, 10)
        pyxel.blt(SCREEN_W // 2 - 8, 56, 0, 0, 0, 16, 16, 0)
        if pyxel.frame_count // 15 % 2 == 0:
            text_center(84, "TAP or SPACE to START", 7)
        text_center(100, "Smartphone: please turn sideways", 6)
        text_center(130, BGM_CREDIT, 13)
        return

    draw_course()
    draw_hud()

    if game["state"] == "gameover":
        pyxel.rect(0, 60, SCREEN_W, 24, 0)
        text_center(69, "TAP to TRY AGAIN", 7)
    elif game["state"] == "clear":
        pyxel.rect(0, 44, SCREEN_W, 56, 0)
        text_center(52, "CLEAR!", 10)
        text_center(66, "TRY " + str(game["attempt"]), 7)
        if game["wait"] > 30:
            text_center(84, "TAP to TITLE", 7)


# ==================================================
# スタート
# ==================================================
pyxel.init(SCREEN_W, SCREEN_H, title=GAME_TITLE, fps=FPS)
pyxel.load("character.pyxres")  # キャラとコースを読み込む
# 【新しく出てくる】曲のファイルを、63番のサウンドに読み込む（load の後に書く）
pyxel.sounds[63].pcm(BGM_FILE)
pyxel.channels[0].gain = 0.5  # 曲の音量
pyxel.run(update, draw)
