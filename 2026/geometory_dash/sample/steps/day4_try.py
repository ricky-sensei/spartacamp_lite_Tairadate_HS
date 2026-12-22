# ==================================================
# day4 穴埋め版（段階1：走る・跳ぶ・ミスする）
# ==================================================
# ★穴埋め① 〜 ★穴埋め⑦ を、番号の順に1つずつ書いていこう。
# 穴が空いたままでもゲームは動く。1つ書くたびに実行して、動きがどう変わったか確かめよう。
#
#   【day1】【day2】【day3】 … その日に勉強したことを使うところ
#   【新しく出てくる】       … day3 までに出てきていない書き方。今は「こう書くんだな」でOK

import pyxel

GAME_TITLE = "RICKYMAN DASH"  # ゲームの名前

# ==================================================
# ゲームの設定（数字を変えると遊び心地が変わる）
# ==================================================
SCREEN_W = 256  # 画面の横幅（16:9）
SCREEN_H = 144  # 画面の縦幅
FPS = 30  # 1秒間に何回 update と draw をするか

SPEED = 3  # キャラが1回のupdateで右に進む量
JUMP_POWER = 11  # ジャンプの強さ
GRAVITY = 1  # 1回のupdateで落ちる速さが増える量
MAX_FALL = 10  # 落ちる速さの上限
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
}

game = {
    "state": "title",  # 今の画面（title / play / gameover）
    "wait": 0,  # 画面が切り替わってから何回updateしたか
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
# プレイの開始とミス
# ==================================================
def start_play():
    """プレイを始める（タイトル画面やゲームオーバー画面でタップしたとき）"""
    # ★穴埋め⑥【day1 辞書型】キャラの "x"・"y"・"speed_y" を、スタートのときの値に戻そう
    #   いま　：やり直すと、ミスした場所から始まる（壁の中だと、すぐまたミスになる）
    #   書くと：スタート地点からやり直せる
    #   ヒント：上の player = { ... } で、最初にどんな値を入れていたかを見てみよう
    # ↓↓↓ ここに書く（穴埋め⑥）↓↓↓
    player["x"] = PLAYER_SCREEN_X
    player["y"] = START_Y
    player["speed_y"] = 0
    # ↑↑↑ ここまで ↑↑↑
    player["on_ground"] = True
    game["state"] = "play"
    game["wait"] = 0


def miss():
    """壁やトゲに当たってミスしたとき"""
    # ★穴埋め④【day1 辞書型】今の画面 game["state"] を "gameover" に変えよう
    #   いま　：壁にぶつかっても、上に乗り上げてそのまま進んでいく
    #   書くと：壁にぶつかると止まって「TAP to TRY AGAIN」が出る（でも、まだタップしても何も起きない）
    # ↓↓↓ ここに書く（穴埋め④）↓↓↓
    game["state"] = "gameover"
    # ↑↑↑ ここまで ↑↑↑
    game["wait"] = 0


# ==================================================
# update（データを更新する）
# ==================================================
# 【day3 update関数】フレームが移り変わるときに、座標などのデータを更新する関数
def update_play():
    # ★穴埋め①【day3 キャラを動かす】キャラの "x" を SPEED だけ増やそう
    #   いま　：キャラが止まったまま。画面も動かない
    #   書くと：キャラが右に進む（画面の方が左に流れる）
    #   ヒント：day3 の character_info["x"] = character_info["x"] + 1 と同じ形
    # ↓↓↓ ここに書く（穴埋め①）↓↓↓
    player["x"] = player["x"] + SPEED
    # ↑↑↑ ここまで ↑↑↑
    x = player["x"]

    # ★穴埋め②【day2 if / and】【day3 ジャンプ】
    #   地面に乗っていて（player["on_ground"]）、しかもタップされたら（tapped()）、
    #   縦の速さ player["speed_y"] を -JUMP_POWER にしよう（マイナスは上向き）
    #   いま　：タップしても何も起きない
    #   書くと：ジャンプする……けど、上に飛んでいったまま戻ってこない
    # ↓↓↓ ここに書く（穴埋め②）↓↓↓
    if player["on_ground"] and tapped():
        player["speed_y"] = -JUMP_POWER
    # ↑↑↑ ここまで ↑↑↑

    # 横から地面ブロック（壁）にぶつかったらミス（完成済み）
    if part_at(x + 15, player["y"] + 3) == GROUND or part_at(x + 15, player["y"] + 12) == GROUND:
        miss()
        # 【新しく出てくる】return だけを書くと、そこで関数を終わりにする
        return

    # ★穴埋め③【day3 ジャンプ】縦の速さ player["speed_y"] に GRAVITY を足そう（重力）
    #   いま　：ジャンプすると、上に飛んでいったまま戻ってこない
    #   書くと：だんだん落ちる速さが増えて、山なりに跳んで着地する
    #   ヒント：day3 の「ジャンプの速さを1ずつ減らす」と同じ考え方
    # ↓↓↓ ここに書く（穴埋め③）↓↓↓
    player["speed_y"] = player["speed_y"] + GRAVITY
    # ↑↑↑ ここまで ↑↑↑
    # 【新しく出てくる】min() は小さい方の値を返す。落ちる速さが MAX_FALL を超えないようにしている
    player["speed_y"] = min(player["speed_y"], MAX_FALL)
    player["y"] = player["y"] + player["speed_y"]
    y = player["y"]

    # 上がっている途中に、頭を地面ブロックにぶつけたらミス（完成済み）
    if player["speed_y"] < 0 and (part_at(x + 2, y) == GROUND or part_at(x + 13, y) == GROUND):
        miss()
        return

    # 落ちているときに足元が地面なら、地面の上に乗る（完成済み）
    player["on_ground"] = False
    if player["speed_y"] >= 0:
        for foot_x in [x + 2, x + 13]:
            if part_at(foot_x, y + 16) == GROUND:
                player["y"] = ground_top(foot_x, y + 16) - 16
                player["speed_y"] = 0
                player["on_ground"] = True
                # 【新しく出てくる】break は for のくりかえしを途中でやめる
                break
    y = player["y"]

    # トゲに当たったかを調べる、キャラの体の5か所の座標（完成済み）
    body = [(x + 4, y + 8), (x + 11, y + 8), (x + 2, y + 15), (x + 13, y + 15), (x + 8, y + 12)]

    # ★穴埋め⑦【day2 for】【day2 if】body の5か所を for で1つずつ取り出して、
    #   hit_spike(px, py) が True なら miss() しよう
    #   いま　：トゲをすり抜ける
    #   書くと：トゲに当たるとミスになる（これで完成！）
    #   ヒント：for px, py in body: と書くと、( ) の中の2つの数が px と py に1つずつ入る
    # ↓↓↓ ここに書く（穴埋め⑦）↓↓↓
    for px, py in body:
        if hit_spike(px, py):
            miss()
    # ↑↑↑ ここまで ↑↑↑


def update():
    game["wait"] = game["wait"] + 1

    # 【day2 if / elif】今の画面（state）によって、やることを分ける
    if game["state"] == "title":
        if tapped():
            start_play()
    elif game["state"] == "play":
        update_play()
    # ★穴埋め⑤【day2 if / elif】今の画面が "gameover" のときに、タップされたら start_play() でやり直そう
    #   いま　：ゲームオーバーのあと、タップしても何も起きない
    #   書くと：タップでプレイが始まる……けど、ミスした場所から始まってしまう
    #   ヒント：上の elif game["state"] == "play": と同じ形で書ける。
    #           連打ですぐ始まらないよう、game["wait"] > 10 も and でつなげよう
    # ↓↓↓ ここに書く（穴埋め⑤）↓↓↓
    elif game["state"] == "gameover":
        if game["wait"] > 10 and tapped():
            start_play()
    # ↑↑↑ ここまで ↑↑↑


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
    # 【day3 blt】イメージバンク0の (0, 0) から 16x16 の絵（キャラ）を、黒を透明にして描く
    pyxel.blt(PLAYER_SCREEN_X, player["y"], 0, 0, 0, 16, 16, 0)


def draw():
    pyxel.cls(1)

    if game["state"] == "title":
        text_center(40, GAME_TITLE, 10)
        pyxel.blt(SCREEN_W // 2 - 8, 56, 0, 0, 0, 16, 16, 0)
        if pyxel.frame_count // 15 % 2 == 0:
            text_center(84, "TAP or SPACE to START", 7)
        text_center(100, "Smartphone: please turn sideways", 6)
        return

    draw_course()

    if game["state"] == "gameover":
        pyxel.rect(0, 60, SCREEN_W, 24, 0)
        text_center(69, "TAP to TRY AGAIN", 7)


# ==================================================
# スタート
# ==================================================
pyxel.init(SCREEN_W, SCREEN_H, title=GAME_TITLE, fps=FPS)
pyxel.load("character.pyxres")  # キャラとコースを読み込む
pyxel.run(update, draw)
