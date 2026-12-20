# day6 自主学習用（コイン・ジャンプ台・効果音）
# ★穴埋め①〜⑤を番号順に進めよう。1つ書いたら保存して動作を確認。

import pyxel

# ==================================================
# ここを書き換えると、自分のゲームにできる
# ==================================================
BGM_FILE = "bgm/sample_bgm.ogg"  # 曲のファイル（OGG）
BGM_SEC = 45  # 曲の長さ（秒）。曲が終わったらゴール
BGM_CREDIT = "BGM: sample (made with Pyxel)"  # 曲の作者の表示
GAME_TITLE = "RICKYMAN DASH"  # ゲームの名前

# ==================================================
# ゲームの設定
# ==================================================
SCREEN_W = 256  # 画面の横幅（16マス）
SCREEN_H = 144  # 画面の縦幅（9マス）
FPS = 30  # 1秒間に何回 update と draw をするか

SPEED = 3  # キャラが1回のupdateで右に進む量
SPIN = 9  # 空中で1回の更新ごとに回る角度
JUMP_POWER = 11  # ジャンプの強さ
PAD_POWER = 14  # ジャンプ台で跳ぶ強さ
GRAVITY = 1  # 1回のupdateで落ちる速さが増える量
MAX_FALL = 10  # 落ちる速さの上限
PLAYER_SCREEN_X = 48  # キャラを表示する画面上のx座標（キャラの代わりに画面が動く）
START_Y = 112  # スタートのときのキャラのy座標（地面の上）

# コースのタイル
TILE_IMG = 1  # コースのタイルの絵が入っているイメージバンク
COURSE_TILEMAPS = [0, 1, 2]  # コースに使うタイルマップ（左から順につなげる）
TILEMAP_PX = 256 * 8  # タイルマップ1枚の横幅（ピクセル）

# 部品の番号（イメージバンク1の、左から何番目の16x16の絵か）
EMPTY = 0  # 何もない
GROUND = 1  # 地面（上に乗れる。横や下からぶつかるとミス）
SPIKE = 2  # トゲ（当たるとミス）
PAD = 3  # ジャンプ台（踏むと大ジャンプ）
COIN = 4  # コイン（取ると1枚増える）

# ==================================================
# キャラとゲームの情報
# ==================================================
player = {
    "x": PLAYER_SCREEN_X,  # コースの上でのx座標
    "y": START_Y,  # y座標
    "speed_y": 0,  # 縦の速さ（マイナスで上、プラスで下）
    "on_ground": True,  # 地面に乗っているか
    "angle": 0,  # 回転の角度
}

game = {
    "state": "title",  # 今の画面（title / play / gameover / clear）
    "frame": 0,  # プレイを始めてから何回updateしたか
    "wait": 0,  # 画面が切り替わってから何回updateしたか
    "attempt": 0,  # 挑戦回数
    "progress": 0,  # 今回の進み具合（％）
    "best": 0,  # ベスト記録（％）
    "coins": 0,  # 今回取ったコインの枚数
    "taken": [],  # 取ったコインの場所（やり直すときにコースへ戻す）
}


# ==================================================
# 便利な関数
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
    """点（px, py）がトゲの三角形の中に入っていたらTrue。
    トゲの四角い枠の角（三角形の外側）では当たらないようにして、理不尽なミスを減らす"""
    part, tm, tx, ty = tile_at(px, py)
    if part != SPIKE:
        return False
    u, v = pyxel.tilemaps[tm].pget(tx, ty)
    local_x = (u % 2) * 8 + int(px) % 8  # トゲの絵の中での位置（0〜15）
    local_y = v * 8 + int(py) % 8
    return local_y >= 6 and abs(local_x - 7.5) <= (local_y - 1) * 0.5


def ground_top(px, py):
    """点（px, py）がある地面ブロックの、一番上のy座標を返す"""
    top = int(py) // 8 * 8
    while part_at(px, top - 1) == GROUND:
        top -= 8
    return top


def take_coin(px, py):
    """点（px, py）にあるコインを取る（16x16の4マスを空にして、元の絵を覚えておく）"""
    part, tm, tx, ty = tile_at(px, py)
    u, v = pyxel.tilemaps[tm].pget(tx, ty)
    left = tx - u % 2
    top = ty - v
    for dy in range(2):
        for dx in range(2):
            old = pyxel.tilemaps[tm].pget(left + dx, top + dy)
            game["taken"].append((tm, left + dx, top + dy, old))
            pyxel.tilemaps[tm].pset(left + dx, top + dy, (0, 0))
    # ★穴埋め①【day5 挑戦回数】コインを取ったら、今の枚数に1を足す
    # ↓↓↓ ここに書く（穴埋め①）↓↓↓
    game["coins"] = game["coins"] + 1
    # ↑↑↑ ここまで ↑↑↑
    pyxel.play(1, "T240 @1 V60 O6 L32 B >E")


def start_play():
    """プレイを最初から始める（曲もコースもコインも最初から）"""
    for tm, tx, ty, old in game["taken"]:
        pyxel.tilemaps[tm].pset(tx, ty, old)
    game["taken"] = []

    player["x"] = PLAYER_SCREEN_X  # 画面の左端がコースの左端になる位置から始める
    player["y"] = START_Y
    player["speed_y"] = 0
    player["on_ground"] = True
    player["angle"] = 0

    game["state"] = "play"
    game["frame"] = 0
    game["wait"] = 0
    game["progress"] = 0
    # ★穴埋め②【day4 再スタート】プレイを始めるたびに枚数を0に戻す
    # ↓↓↓ ここに書く（穴埋め②）↓↓↓
    game["coins"] = 0
    # ↑↑↑ ここまで ↑↑↑
    game["attempt"] = game["attempt"] + 1
    pyxel.play(0, 63)  # 曲を最初から流す（ループしない）


def miss():
    """トゲなどに当たってミスしたとき"""
    game["best"] = max(game["best"], game["progress"])
    game["state"] = "gameover"
    game["wait"] = 0
    pyxel.stop(0)  # 曲を止める
    # ★穴埋め⑤【day5 音の再生】ミスしたときに効果音を鳴らす
    # ↓↓↓ ここに書く（穴埋め⑤）↓↓↓
    pyxel.play(1, "T120 @3 V100 O3 L8 C <C")
    # ↑↑↑ ここまで ↑↑↑


def clear():
    """曲が最後まで流れたとき（ゴール）"""
    game["progress"] = 100
    game["best"] = 100
    game["state"] = "clear"
    game["wait"] = 0
    pyxel.stop(0)


# ==================================================
# update（画面ごとの処理）
# ==================================================
def update_play():
    # 進み具合（曲の何％まで来たか）。曲が終わったらゴール
    game["frame"] = game["frame"] + 1
    game["progress"] = min(100, game["frame"] * 100 // (BGM_SEC * FPS))
    if game["frame"] >= BGM_SEC * FPS:
        clear()
        return

    # ジャンプ（地面にいるときだけ）
    if player["on_ground"] and tapped():
        player["speed_y"] = -JUMP_POWER
        player["on_ground"] = False
        # ★穴埋め④【day5 音の再生】通常のジャンプに効果音を付ける
        # ↓↓↓ ここに書く（穴埋め④）↓↓↓
        pyxel.play(1, "T240 @1 V50 O5 L32 C G")
        # ↑↑↑ ここまで ↑↑↑

    # 右に進む
    player["x"] = player["x"] + SPEED
    x = player["x"]

    # 横から地面ブロックにぶつかったらミス
    if part_at(x + 15, player["y"] + 3) == GROUND or part_at(x + 15, player["y"] + 12) == GROUND:
        miss()
        return

    # 縦に動く（重力でだんだん下向きの速さが増える）
    player["speed_y"] = min(player["speed_y"] + GRAVITY, MAX_FALL)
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

    # 回転（空中では回り、着地したら90度の向きにそろえる）
    if player["on_ground"]:
        player["angle"] = round(player["angle"] / 90) * 90 % 360
    else:
        player["angle"] = player["angle"] + SPIN

    # 画面の下に落ちたらミス
    if y > SCREEN_H:
        miss()
        return

    # トゲに当たったらミス（キャラの体の5か所で調べる）
    for px, py in [(x + 4, y + 8), (x + 11, y + 8), (x + 2, y + 15), (x + 13, y + 15), (x + 8, y + 12)]:
        if hit_spike(px, py):
            miss()
            return

    # ジャンプ台を踏んだら大ジャンプ
    if player["speed_y"] >= 0 and (part_at(x + 8, y + 15) == PAD or part_at(x + 8, y + 16) == PAD):
        # ★穴埋め③【day4 ジャンプ】ジャンプ台の力で上向きに跳び、地面から離れる
        # ↓↓↓ ここに書く（穴埋め③）↓↓↓
        player["speed_y"] = -PAD_POWER
        player["on_ground"] = False
        # ↑↑↑ ここまで ↑↑↑
        pyxel.play(1, "T240 @1 V60 O4 L32 C E G >C")

    # コインに触れたら取る
    for px, py in [(x + 4, y + 4), (x + 11, y + 4), (x + 4, y + 11), (x + 11, y + 11)]:
        if part_at(px, py) == COIN:
            take_coin(px, py)
            break


def update():
    game["wait"] = game["wait"] + 1

    if game["state"] == "title":
        if tapped():
            start_play()
    elif game["state"] == "play":
        update_play()
    elif game["state"] == "gameover":
        # ジャンプの連打ですぐに始まらないよう、少し待ってから受け付ける
        if game["wait"] > 10 and tapped():
            start_play()
    elif game["state"] == "clear":
        if game["wait"] > 30 and tapped():
            game["state"] = "title"
            game["wait"] = 0


# ==================================================
# draw（画面ごとの描画）
# ==================================================
def text_center(y, s, col):
    """文字を画面の横の真ん中に書く（文字は1文字4ピクセル）"""
    pyxel.text((SCREEN_W - len(s) * 4) // 2, y, s, col)


def draw_course():
    """コースとキャラを描く。キャラは画面の同じ場所にいて、コースの方を左に動かす"""
    camera_x = player["x"] - PLAYER_SCREEN_X
    for i, tm in enumerate(COURSE_TILEMAPS):
        pyxel.bltm(i * TILEMAP_PX - camera_x, 0, tm, 0, 0, TILEMAP_PX, SCREEN_H, 0)
    pyxel.blt(PLAYER_SCREEN_X, player["y"], 0, 0, 0, 16, 16, 0, rotate=player["angle"])


def draw_hud():
    """進み具合・ベスト記録・挑戦回数・コインの枚数を表示する"""
    pyxel.rect(0, 0, SCREEN_W, 3, 0)
    pyxel.rect(0, 0, SCREEN_W * game["progress"] // 100, 3, 11)
    pyxel.text(4, 6, str(game["progress"]) + "%", 7)
    pyxel.text(40, 6, "BEST " + str(game["best"]) + "%", 10)
    pyxel.text(104, 6, "TRY " + str(game["attempt"]), 7)
    pyxel.text(160, 6, "COIN " + str(game["coins"]), 10)


def draw():
    pyxel.cls(1)

    if game["state"] == "title":
        text_center(40, GAME_TITLE, 10)
        pyxel.blt(SCREEN_W // 2 - 8, 56, 0, 0, 0, 16, 16, 0, rotate=pyxel.frame_count * 6)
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
        text_center(50, "CLEAR!", 10)
        text_center(64, "COIN " + str(game["coins"]) + "   TRY " + str(game["attempt"]), 7)
        if game["wait"] > 30:
            text_center(84, "TAP to TITLE", 7)


# ==================================================
# スタート
# ==================================================
pyxel.init(SCREEN_W, SCREEN_H, title=GAME_TITLE, fps=FPS)
pyxel.load("character.pyxres")  # キャラとコースを読み込む
pyxel.sounds[63].pcm(BGM_FILE)  # 曲を63番のサウンドに読み込む（loadの後に書く）
pyxel.channels[0].gain = 0.5  # 曲の音量
pyxel.run(update, draw)
