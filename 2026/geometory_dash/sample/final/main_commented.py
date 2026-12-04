# ==================================================
# このファイルについて
# ==================================================
# main.py と中身（動き）はまったく同じで、コメントだけを増やしたもの。
# day1〜day3 で勉強したことが、ゲームのどこで使われているかを書いてある。
#
#   【day1】【day2】【day3】 … その日に勉強したことを使っているところ
#   【新しく出てくる】       … day3 までに出てきていない書き方。今は「こう書くんだな」でOK
#
# 動かし方は main.py と同じ（このファイルを実行しても同じゲームが動く）。

import pyxel  # 【day3】pyxel を使えるようにする（import）

# ==================================================
# ここを書き換えると、自分のゲームにできる
# ==================================================
# 【day1 変数】データに名前をつけて登録する。= は「右のデータを左の名前で登録する」
# 【day1 データ型】"..." で囲んだものは文字列（str型）、囲まない数字は整数（int型）
BGM_FILE = "bgm/sample_bgm.ogg"  # 曲のファイル（OGG）
BGM_SEC = 45  # 曲の長さ（秒）。曲が終わったらゴール
BGM_CREDIT = "BGM: sample (made with Pyxel)"  # 曲の作者の表示
GAME_TITLE = "RICKYMAN DASH"  # ゲームの名前

# ==================================================
# ゲームの設定
# ==================================================
# 【新しく出てくる】名前を全部大文字で書いた変数は「ゲーム中に変えない設定の値」という目印。
#   Python の決まりではなく、読む人のための約束ごと。数字を変えると遊び心地が変わる
# 【day3 アスペクト比】256 x 144 は 16:9。スマホの横画面にぴったり
SCREEN_W = 256  # 画面の横幅（16マス）
SCREEN_H = 144  # 画面の縦幅（9マス）
FPS = 30  # 1秒間に何回 update と draw をするか

SPEED = 3  # キャラが1回のupdateで右に進む量
JUMP_POWER = 11  # ジャンプの強さ
PAD_POWER = 14  # ジャンプ台で跳ぶ強さ
GRAVITY = 1  # 1回のupdateで落ちる速さが増える量
MAX_FALL = 10  # 落ちる速さの上限
PLAYER_SCREEN_X = 48  # キャラを表示する画面上のx座標（キャラの代わりに画面が動く）
START_Y = 112  # スタートのときのキャラのy座標（地面の上）
# 【day3 座標】y座標は下に行くほど大きくなる。地面のてっぺんは y=128 なので、
#   高さ16のキャラを地面の上に置くと y = 128 - 16 = 112

# コースのタイル
TILE_IMG = 1  # コースのタイルの絵が入っているイメージバンク
# 【day3 イメージバンク】pyxel editor で描いた絵を入れておく場所。キャラは0番、タイルは1番に入れている
# 【day2 リスト】[0, 1, 2] のように、いくつかのデータを順番に並べてまとめたもの
COURSE_TILEMAPS = [0, 1, 2]  # コースに使うタイルマップ（左から順につなげる）
# 【day1 四則演算】* は掛け算。タイル1マスは8ピクセルで、タイルマップは横256マス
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
# 【day1 辞書型】{ } でいろんなデータをひとまとまりにして、"キー" で取り出せるようにする
#   使うときは player["y"] のように [ ] でキーを指定する
# 【day3】day3 の character_info と同じ使い方。update で中身を変えて、draw でその値を使って描く
player = {
    "x": PLAYER_SCREEN_X,  # コースの上でのx座標
    "y": START_Y,  # y座標
    "speed_y": 0,  # 縦の速さ（マイナスで上、プラスで下）
    # 【day2 True/False】正しい（True）か間違い（False）かを表すデータ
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
# 【day2 関数】def で処理をまとめて名前をつける。使いたいときに名前() で呼び出す
# 【新しく出てくる】関数の最初の """ ... """ は、その関数の説明書き（コメントの一種）


def tapped():
    """スペースキーか、画面のタップ（マウスのクリック）が押されたらTrue"""
    # 【day3 ジャンプ】day3 のジャンプで使った pyxel.btnp と同じ。キーが押された瞬間に True になる
    # 【新しく出てくる】or は「どちらか一方でも True なら True」（day2 の and の仲間）
    # 【day2 戻り値】return のうしろの値が、関数を呼んだところに返ってくる
    return pyxel.btnp(pyxel.KEY_SPACE) or pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT)


# 【day2 引数】px, py が引数。呼ぶときに渡した値が入る（きこりの泉に落とした character と同じ）
def tile_at(px, py):
    """コース上の点（px, py）にあるタイルを調べる。
    (部品の番号, タイルマップの番号, タイルのx, タイルのy) を返す"""
    # 【day2 if文・比較演算子】< や >= で比べて、どれかに当てはまったら（or）すぐ return する
    if px < 0 or py < 0 or py >= SCREEN_H:
        # 【新しく出てくる】return のうしろに , で区切って書くと、いくつもの値をまとめて返せる
        return EMPTY, 0, 0, 0
    # 【day1 四則演算】// は割り算の商（あまりを切り捨てた答え）。何枚目のタイルマップかを計算している
    # 【新しく出てくる】int() は小数を整数にする（day1 の str() の仲間）
    index = int(px) // TILEMAP_PX
    # 【新しく出てくる】len() はリストに入っているデータの数を数える
    if index >= len(COURSE_TILEMAPS):
        return EMPTY, 0, 0, 0
    # 【day2 リスト】リスト[番号] で、その番号のデータを取り出す（番号は0から数える）
    tm = COURSE_TILEMAPS[index]
    # 【day1 四則演算】% は割り算のあまり。タイルマップ1枚の中での位置を計算している
    tx = (int(px) % TILEMAP_PX) // 8
    ty = int(py) // 8
    # 【新しく出てくる】pget はタイルマップの1マスに、どの絵が置いてあるかを調べる
    #   答えが2つ（絵の横位置 u と縦位置 v）返ってくるので、u, v に1つずつ入れている
    u, v = pyxel.tilemaps[tm].pget(tx, ty)
    if v >= 2:
        return EMPTY, tm, tx, ty
    return u // 2, tm, tx, ty


def part_at(px, py):
    """コース上の点（px, py）にある部品の番号を返す"""
    # 【day2 関数】関数の中から、別の関数（tile_at）を呼び出すこともできる
    return tile_at(px, py)[0]


def hit_spike(px, py):
    """点（px, py）がトゲの三角形の中に入っていたらTrue。
    トゲの四角い枠の角（三角形の外側）では当たらないようにして、理不尽なミスを減らす"""
    part, tm, tx, ty = tile_at(px, py)
    # 【day2 比較演算子】!= は「等しくない」
    if part != SPIKE:
        return False
    u, v = pyxel.tilemaps[tm].pget(tx, ty)
    local_x = (u % 2) * 8 + int(px) % 8  # トゲの絵の中での位置（0〜15）
    local_y = v * 8 + int(py) % 8
    # 【day2 and】両方の条件が True のときだけ True。三角形の内側かどうかを計算している
    # 【新しく出てくる】abs() は数の大きさ（マイナスを取った値）
    return local_y >= 6 and abs(local_x - 7.5) <= (local_y - 1) * 0.5


def ground_top(px, py):
    """点（px, py）がある地面ブロックの、一番上のy座標を返す"""
    top = int(py) // 8 * 8
    # 【day2 while文】条件が True の間くりかえす。上のマスも地面なら、もう1マス上を調べる
    while part_at(px, top - 1) == GROUND:
        # 【新しく出てくる】top -= 8 は top = top - 8 と同じ意味の短い書き方
        top -= 8
    return top


def take_coin(px, py):
    """点（px, py）にあるコインを取る（16x16の4マスを空にして、元の絵を覚えておく）"""
    part, tm, tx, ty = tile_at(px, py)
    u, v = pyxel.tilemaps[tm].pget(tx, ty)
    left = tx - u % 2
    top = ty - v
    # 【day2 for文】range(2) で 0, 1 の2回くりかえす。for の中に for を書くと 2x2=4回
    for dy in range(2):
        for dx in range(2):
            old = pyxel.tilemaps[tm].pget(left + dx, top + dy)
            # 【新しく出てくる】append はリストの最後にデータを追加する
            game["taken"].append((tm, left + dx, top + dy, old))
            # 【新しく出てくる】pset はタイルマップの1マスに絵を置く。(0, 0) は何もない絵
            pyxel.tilemaps[tm].pset(left + dx, top + dy, (0, 0))
    # 【day1 変数・辞書型】今の枚数に1を足して、同じ場所に登録しなおす
    game["coins"] = game["coins"] + 1
    # 【新しく出てくる】pyxel.play(チャンネル, 音) で音を鳴らす。音は「ドレミ」を文字で書いたもの（MML）
    pyxel.play(1, "T240 @1 V60 O6 L32 B >E")


def start_play():
    """プレイを最初から始める（曲もコースもコインも最初から）"""
    # 【day2 for文】リストのデータを1つずつ取り出してくりかえす（day2 の teacher_list と同じ）
    for tm, tx, ty, old in game["taken"]:
        pyxel.tilemaps[tm].pset(tx, ty, old)
    game["taken"] = []

    # 【day1 辞書型】キーを指定して、中身を新しい値に変える
    player["x"] = PLAYER_SCREEN_X  # 画面の左端がコースの左端になる位置から始める
    player["y"] = START_Y
    player["speed_y"] = 0
    player["on_ground"] = True
    player["angle"] = 0

    game["state"] = "play"
    game["frame"] = 0
    game["wait"] = 0
    game["progress"] = 0
    game["coins"] = 0
    game["attempt"] = game["attempt"] + 1
    pyxel.play(0, 63)  # 曲を最初から流す（ループしない）


def miss():
    """トゲなどに当たってミスしたとき"""
    # 【新しく出てくる】max() は大きい方の値を返す。今回の記録がベストより良ければ更新される
    game["best"] = max(game["best"], game["progress"])
    game["state"] = "gameover"
    game["wait"] = 0
    pyxel.stop(0)  # 曲を止める
    pyxel.play(1, "T120 @3 V100 O3 L8 C <C")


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
# 【day3 update関数】フレームが移り変わるときに、座標などのデータを更新する関数
def update_play():
    # 進み具合（曲の何％まで来たか）。曲が終わったらゴール
    game["frame"] = game["frame"] + 1
    # 【day1 四則演算】今のフレーム数 ÷ 曲全体のフレーム数 × 100 で ％ を計算している
    # 【新しく出てくる】min() は小さい方の値を返す（100％を超えないようにしている）
    game["progress"] = min(100, game["frame"] * 100 // (BGM_SEC * FPS))
    if game["frame"] >= BGM_SEC * FPS:
        clear()
        # 【新しく出てくる】return だけを書くと、そこで関数を終わりにする（このあとの処理はしない）
        return

    # ジャンプ（地面にいるときだけ）
    # 【day3 ジャンプ】day3 の「地面にいるときだけ、スペースキーでジャンプを始める」と同じ考え方
    if player["on_ground"] and tapped():
        player["speed_y"] = -JUMP_POWER
        player["on_ground"] = False
        pyxel.play(1, "T240 @1 V50 O5 L32 C G")

    # 右に進む
    # 【day3 キャラを動かす】day3 の character_info["x"] = character_info["x"] + 1 と同じ
    player["x"] = player["x"] + SPEED
    x = player["x"]

    # 横から地面ブロックにぶつかったらミス
    # 【day3 座標】x + 15 はキャラの右はし。キャラの右はしに地面があったらぶつかっている
    if part_at(x + 15, player["y"] + 3) == GROUND or part_at(x + 15, player["y"] + 12) == GROUND:
        miss()
        return

    # 縦に動く（重力でだんだん下向きの速さが増える）
    # 【day3 ジャンプ】day3 の「ジャンプの速さを1ずつ減らす」と同じ。速さが上向きから下向きに変わっていく
    player["speed_y"] = min(player["speed_y"] + GRAVITY, MAX_FALL)
    player["y"] = player["y"] + player["speed_y"]
    y = player["y"]

    # 上がっている途中に、頭を地面ブロックにぶつけたらミス
    if player["speed_y"] < 0 and (part_at(x + 2, y) == GROUND or part_at(x + 13, y) == GROUND):
        miss()
        return

    # 落ちているときに足元が地面なら、地面の上に乗る
    # 【day3 ジャンプ】day3 の「地面より下に行ったら、地面に戻してジャンプ終了」を、
    #   ブロックの上にも乗れるようにしたもの
    player["on_ground"] = False
    if player["speed_y"] >= 0:
        # 【day2 for文】キャラの左足と右足の2か所を順番に調べる
        for foot_x in [x + 2, x + 13]:
            if part_at(foot_x, y + 16) == GROUND:
                player["y"] = ground_top(foot_x, y + 16) - 16
                player["speed_y"] = 0
                player["on_ground"] = True
                # 【新しく出てくる】break は for や while のくりかえしを途中でやめる
                break
    y = player["y"]

    # 回転（空中では回り、着地したら90度の向きにそろえる）
    # 【day2 if / else】地面にいるときと、そうでないとき（空中）で処理を分ける
    if player["on_ground"]:
        # 【新しく出てくる】round() は四捨五入（に近い）をして整数にする
        player["angle"] = round(player["angle"] / 90) * 90 % 360
    else:
        player["angle"] = player["angle"] + 9

    # 画面の下に落ちたらミス
    if y > SCREEN_H:
        miss()
        return

    # トゲに当たったらミス（キャラの体の5か所で調べる）
    # 【day2 for文】(x, y) の組を5つ並べたリストから、1つずつ取り出して調べる
    for px, py in [(x + 4, y + 8), (x + 11, y + 8), (x + 2, y + 15), (x + 13, y + 15), (x + 8, y + 12)]:
        if hit_spike(px, py):
            miss()
            return

    # ジャンプ台を踏んだら大ジャンプ
    if player["speed_y"] >= 0 and (part_at(x + 8, y + 15) == PAD or part_at(x + 8, y + 16) == PAD):
        player["speed_y"] = -PAD_POWER
        player["on_ground"] = False
        pyxel.play(1, "T240 @1 V60 O4 L32 C E G >C")

    # コインに触れたら取る
    for px, py in [(x + 4, y + 4), (x + 11, y + 4), (x + 4, y + 11), (x + 11, y + 11)]:
        if part_at(px, py) == COIN:
            take_coin(px, py)
            break


def update():
    game["wait"] = game["wait"] + 1

    # 【day2 if / elif】今の画面（state）によって、やることを分ける。
    #   エアコンの「冷房・暖房・電源オフ」と同じように、条件ごとに処理を選んでいる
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
# 【day3 draw関数】update で更新したデータをもとに、絵や文字を描く関数


def text_center(y, s, col):
    """文字を画面の横の真ん中に書く（文字は1文字4ピクセル）"""
    # 【新しく出てくる】pyxel.text(x, y, 文字, 色番号) で画面に文字を書く。len(s) は文字の数
    pyxel.text((SCREEN_W - len(s) * 4) // 2, y, s, col)


def draw_course():
    """コースとキャラを描く。キャラは画面の同じ場所にいて、コースの方を左に動かす"""
    camera_x = player["x"] - PLAYER_SCREEN_X
    # 【新しく出てくる】enumerate はリストのデータを、番号（i）と一緒に取り出す
    for i, tm in enumerate(COURSE_TILEMAPS):
        # 【新しく出てくる】bltm は pyxel editor のタイルマップエディタで作ったコースを描く。
        #   day3 の blt（イメージバンクの絵を描く）のタイルマップ版
        pyxel.bltm(i * TILEMAP_PX - camera_x, 0, tm, 0, 0, TILEMAP_PX, SCREEN_H, 0)
    # 【day3 blt】イメージバンク0の (0, 0) から 16x16 の絵（キャラ）を描く。
    #   最後から2番目の 0 は day3 と同じ「黒（0番）を透明にする」
    # 【新しく出てくる】rotate=角度 で、絵を回転させて描ける
    pyxel.blt(PLAYER_SCREEN_X, player["y"], 0, 0, 0, 16, 16, 0, rotate=player["angle"])


def draw_hud():
    """進み具合・ベスト記録・挑戦回数・コインの枚数を表示する"""
    # 【day3 図形の描画】rect(左上のx, 左上のy, 幅, 高さ, 色番号) で四角を描く。進み具合のバー
    pyxel.rect(0, 0, SCREEN_W, 3, 0)
    pyxel.rect(0, 0, SCREEN_W * game["progress"] // 100, 3, 11)
    # 【day1 データ型】数字と文字はそのまま足せないので、str() で数字を文字にしてからつなげる
    #   （day1 の練習問題③「リッキー:37歳」と同じ）
    pyxel.text(4, 6, str(game["progress"]) + "%", 7)
    pyxel.text(40, 6, "BEST " + str(game["best"]) + "%", 10)
    pyxel.text(104, 6, "TRY " + str(game["attempt"]), 7)
    pyxel.text(160, 6, "COIN " + str(game["coins"]), 10)


def draw():
    # 【day3 cls】画面を1番の色（紺色）で塗りつぶして、前のフレームの絵を消す
    pyxel.cls(1)

    if game["state"] == "title":
        text_center(40, GAME_TITLE, 10)
        # 【新しく出てくる】pyxel.frame_count はゲームが始まってから何フレーム目か。
        #   タイトルのキャラをくるくる回したり、文字を点滅させたりするのに使っている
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
# 【day3 init】画面の大きさ（横, 縦）とタイトルを決める。fps は1秒間に何回 update と draw をするか
pyxel.init(SCREEN_W, SCREEN_H, title=GAME_TITLE, fps=FPS)
# 【day3 load】pyxel editor で作った character.pyxres（キャラとコース）を読み込む
pyxel.load("character.pyxres")  # キャラとコースを読み込む
# 【新しく出てくる】曲のファイル（OGG）を読み込む。pyxres の中身で上書きされないよう load の後に書く
pyxel.sounds[63].pcm(BGM_FILE)  # 曲を63番のサウンドに読み込む（loadの後に書く）
pyxel.channels[0].gain = 0.5  # 曲の音量
# 【day3 run】update → draw をゲームが終わるまでくりかえす（パラパラ漫画のしくみ）
pyxel.run(update, draw)
