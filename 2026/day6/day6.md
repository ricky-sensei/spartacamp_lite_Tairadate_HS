---
title: day6 ゲームを作ろう③ コイン・ジャンプ台・効果音
permalink: /day6/
---

<p><img class="img_top" src="img/day6_final_demo_top.gif" alt="コインを2枚取り、ジャンプ台でトゲを越えてクリアする5秒のデモ"></p>

# day6 ゲームを作ろう③ コイン・ジャンプ台・効果音

day5で完成したゲームに、コインとジャンプ台を追加しよう。最後に、ジャンプとミスに別々の効果音を付けて、音だけでも動きの違いがわかるようにする。

day6は自分のペースで進めるおまけの教材。①と②はコイン、③はジャンプ台、④と⑤は効果音。興味のあるところから始めてもOK。

## 今日作るもの

- コインを取ると、画面上部の `COIN` が1ずつ増える
- やり直すとコインが元の位置に戻り、枚数も0に戻る
- 黄色いジャンプ台を踏むと、タップしなくても高く跳ぶ
- ジャンプしたときとミスしたときに、それぞれ違う音が鳴る

## 準備しよう

### day5のゲームを引き継ごう

<a href="../geometory_dash/sample/steps/day6_start.py" download>day6_start.py をダウンロード</a>

`day6_start.py` を、`day5_start.py` と同じフォルダに保存しよう。day5のファイルは残しておく。

```
自分のプロジェクトフォルダ（名前は自由）
├── day5_start.py
├── day6_start.py
├── character.pyxres
└── bgm
    └── sample_bgm.ogg
```

day5で曲やタイトルを変えた場合は、`BGM_FILE`、`BGM_SEC`、`BGM_CREDIT`、`GAME_TITLE` の4行を自分のファイルから写そう。速さや回転の設定を変えた場合も、同じ名前の設定に値を写せば引き継げる。

別名で保存したキャラやコースを使う場合は、ファイルの最後にある `pyxel.load("character.pyxres")` のファイル名を変更する。

まずは `day6_start.py` を実行してみよう。右上に `COIN 0` が増えている。コインに触れると音が鳴り、コインが消える。枚数はまだ0のまま。

### スタート直後に練習用のコインとジャンプ台を置こう

見本のコースでは、最初のコインはトゲの上にある。動作をすぐに確かめたい場合は、スタート地点の近くに練習用の部品を置いてみよう。

- 自分の `.pyxres` をコピーし、`practice.pyxres` という名前で `day6_start.py` と同じフォルダに保存する
- `day6_start.py` の読み込みを `pyxel.load("practice.pyxres")` に変更する
- `practice.pyxres` があるフォルダで次のコマンドを実行する

```text
pyxel edit practice.pyxres
```

タイルマップエディタでタイルマップ0を開く。イメージバンク1の一番上にある黄色い丸がコイン、平たい黄色の板がジャンプ台。どちらも **2×2マスまとめて** 選ぶ。

左端から16ピクセルずつ区切って考えると、キャラは左から4番目にいる。下の図のように、地面のすぐ上にコインを2枚、その先にジャンプ台を1つ置いて保存しよう。

```text
左端 →                         進む方向 →
...P..C..C..J...
################
```

`P` はキャラの開始位置、`C` はコイン、`J` はジャンプ台、`#` は地面。図の1文字がエディタの2×2マスにあたる。`P` の位置には何も置かなくていい。

ゲームを再実行し、スタート後はタップせずに走ってみよう。コインが2枚消え、台を通過すると音が鳴れば準備完了。まだ大ジャンプはしない。

## day5から増えたところ

### コインの枚数と場所

```python
"coins": 0,
"taken": [],
```

辞書 `game` に追加した2つの項目には、それぞれ別の役割がある。

- `game["coins"]` は、今回のプレイで取ったコインの枚数
- `game["taken"]` は、消したタイルの場所と元の絵を記録するリスト

コイン1枚は8×8ピクセルのタイル4つでできている。1枚取ると `taken` に記録が4つ増えるので、リストの長さをそのまま枚数には使えない。

### 新しく使う部品と関数

- `COIN` はコインの番号。キャラが触れると `take_coin(px, py)` が呼ばれる
- `PAD` はジャンプ台の番号。`part_at(px, py)` で足元の部品を調べる
- `pyxel.play(1, ...)` はチャンネル1で効果音を鳴らす。BGMはday5と同じチャンネル0を使う

ここからは、`↓↓↓ ここに書く` と `↑↑↑ ここまで` の間に行を追加する。見出しの行番号は①から順番に答えのとおりに書いた場合の目安。位置がずれたら、`穴埋め③` のように番号を付けて検索しよう。

## 穴埋め①　コインを数えよう（127行目あたり　take_coin()関数の中）

`take_coin()` は、触れたコインの絵を4マス分消してから効果音を鳴らす。絵を消し終わったところで、`game["coins"]` に1を足そう。

day5の穴埋め①で挑戦回数を増やしたときと同じ書き方が使える。4マスを消す `for` の外側に書くのがポイント。すぐ下の `pyxel.play` と字下げをそろえよう。

<details markdown="1">
<summary>答え</summary>

```python
    # ↓↓↓ ここに書く（穴埋め①）↓↓↓
    game["coins"] = game["coins"] + 1
    # ↑↑↑ ここまで ↑↑↑
```
</details>

<p><img class="img_big" src="img/day6_hole1_coin_big.gif" alt="コインを2枚取ってミスし、再スタートしてもCOIN 2のまま残る様子"></p>

- 最初の1枚で `COIN 1`、次の1枚で `COIN 2` になる
- そのままミスしてやり直すと、コインの絵は戻るのに枚数は前のまま残る

## 穴埋め②　やり直したら枚数を戻そう（150行目あたり　start_play()関数の中）

`start_play()` の最初で、`taken` に記録したタイルを元に戻している。これでコインの絵は復活する。残っているのは枚数のリセット。

同じ関数の中で、進み具合を0に戻している行を探そう。`"progress"` の代わりに、どのキーを使えばいいだろう？

<details markdown="1">
<summary>答え</summary>

```python
    # ↓↓↓ ここに書く（穴埋め②）↓↓↓
    game["coins"] = 0
    # ↑↑↑ ここまで ↑↑↑
```
</details>

<p><img class="img_big" src="img/day6_hole2_reset_big.gif" alt="再スタートでCOIN 0に戻り、同じコインをもう一度取って枚数が増える様子"></p>

コインを取ってからミスし、再スタート直後の表示を確認しよう。`TRY` は1増え、`COIN` は0に戻る。同じコインをもう一度取って `COIN 1` になれば完成。

## 穴埋め③　ジャンプ台で高く跳ぼう（246行目あたり　update_play()関数の中）

普通のジャンプでは、地面にいるときにタップすると次の2行が実行される。

```python
player["speed_y"] = -JUMP_POWER
player["on_ground"] = False
```

画面では下に行くほどy座標が大きくなる。上に跳ぶには、縦の速さをマイナスにする。2行目は、地面から離れたことを記録する処理。

ジャンプ台では、普通のジャンプの強さ `JUMP_POWER`（11）を、`PAD_POWER`（14）に置き換える。足元が台かどうかを調べる `if` はすでにあるので、その中に2行を書き足そう。

<details markdown="1">
<summary>答え</summary>

```python
        # ↓↓↓ ここに書く（穴埋め③）↓↓↓
        player["speed_y"] = -PAD_POWER
        player["on_ground"] = False
        # ↑↑↑ ここまで ↑↑↑
```
</details>

<p><img class="img_big" src="img/day6_hole3_pad_big.gif" alt="黄色いジャンプ台を踏み、自動で高く跳んでトゲを越える様子"></p>

- 手前でタップせずに台まで走ると、自動で大ジャンプする
- 普通のジャンプと比べて、最高点が高く、着地する位置も遠くなる

#### 上昇中にもう一度跳ばないのはなぜ？

台に触れた直後は、まだ足元が台と重なっていることがある。そこで `player["speed_y"] >= 0` を条件に加え、上昇中は台の判定をしないようにしている。

## 穴埋め④　ジャンプに音を付けよう（193行目あたり　update_play()関数の中）

ジャンプ台で鳴っていた音の正体は、この1行。

```python
pyxel.play(1, "T240 @1 V60 O4 L32 C E G >C")
```

最初の `1` は音を鳴らすチャンネル。引用符の中は、音の高さや長さを文字で書いた楽譜。最後の `C E G >C` は「ド・ミ・ソ・高いド」を表す。

<details markdown="1">
<summary>解説：T240 @1 V60 O4 L32 C E G &gt;C の読み方</summary>
<p>音楽を文字で表す書き方を MML（Music Macro Language）と呼ぶ。左から順に読むと、最初の5つで音の設定を決め、続く4音で「ド・ミ・ソ・高いド」と駆け上がる。</p>
<table>
<thead><tr><th>記号</th><th>役割</th><th>意味</th></tr></thead>
<tbody>
<tr><td><code>T240</code></td><td>テンポ</td><td>1分間に四分音符を240回刻む速さ。T120 にするとテンポは半分になる。</td></tr>
<tr><td><code>@1</code></td><td>音色</td><td>1番の音色（矩形波）を使う。レトロゲームでよく聴く、ピコピコした音。</td></tr>
<tr><td><code>V60</code></td><td>音量</td><td>0〜127の範囲で音量を60に設定する。数字が大きいほど音が大きくなる。</td></tr>
<tr><td><code>O4</code></td><td>音の高さ</td><td>オクターブを4に設定する。O5 にすると同じメロディーが1オクターブ高くなる。</td></tr>
<tr><td><code>L32</code></td><td>音の長さ</td><td>1音ずつを32分音符で演奏する。L16 にすると、1音の長さは2倍になる。</td></tr>
<tr><td><code>C E G</code></td><td>音名</td><td>ド・ミ・ソを順番に鳴らす。ドレミファソラシは C D E F G A B で表す。</td></tr>
<tr><td><code>&gt;C</code></td><td>高いド</td><td>「&gt;」で1オクターブ上げてからドを鳴らす。ここでは最初のドが O4、最後のドが O5 になる。</td></tr>
</tbody>
</table>
<p>この4音は合わせて約0.125秒。速くて聴き分けにくいときは、ジャンプ台の音の <code>L32</code> だけを <code>L4</code> に変えてみよう。4音でちょうど1秒になり、音が上がっていく様子を聴き取りやすくなる。</p>
</details>

普通のジャンプには短い「ド・ソ」を使ってみよう。ジャンプ台の音を参考に、引用符の中を「T240 @1 V50 O5 L32 C G」に変更する。`if player["on_ground"] and tapped():` の中で、`player["on_ground"] = False` と字下げをそろえる。

<details markdown="1">
<summary>答え</summary>

```python
        # ↓↓↓ ここに書く（穴埋め④）↓↓↓
        pyxel.play(1, "T240 @1 V50 O5 L32 C G")
        # ↑↑↑ ここまで ↑↑↑
```
</details>

<p><img class="img_big" src="img/day6_hole4_jump_big.gif" alt="通常のジャンプでトゲを2回跳び越える様子"></p>

このGIFは無音。ゲームを実行して、キャラが地面を離れる瞬間に「ド・ソ」と鳴るか聴いてみよう。

ジャンプ中もBGMが流れ続けるか、空中でもう一度タップしてもジャンプ音が鳴らないかを確認しよう。

## 穴埋め⑤　ミスしたときに音を鳴らそう（164行目あたり　miss()関数の中）

`miss()` では、`pyxel.stop(0)` でBGMを止めている。その直後に、低い音を2つ続けて鳴らしてみよう。

④と同じチャンネル1を使う。今度の楽譜は `"T120 @3 V100 O3 L8 C <C"`。`<C` は1オクターブ低いドを表す。

<details markdown="1">
<summary>答え</summary>

```python
    # ↓↓↓ ここに書く（穴埋め⑤）↓↓↓
    pyxel.play(1, "T120 @3 V100 O3 L8 C <C")
    # ↑↑↑ ここまで ↑↑↑
```
</details>

<p><img class="img_big" src="img/day6_hole5_miss_big.gif" alt="トゲに当たり、TAP to TRY AGAINと表示されたあとに再スタートする様子"></p>

このGIFは無音。ゲームを実行して、「TAP to TRY AGAIN」が出る瞬間に低い音が2つ鳴るか聴いてみよう。

ミスしたときにBGMが止まり、やり直すと曲が最初から流れることも確かめよう。

## 自分のゲームにアレンジしよう

### 音を変えてみよう

④の楽譜の最後だけを `C G` から `G C` に変えて、跳んだときの印象を比べてみよう。次に `L32` を `L16` にすると、1音の長さが2倍になる。

### コインの位置でジャンプのタイミングを伝えよう

練習用のファイルを使った場合は、`pyxel.load()` を自分のファイル名に戻そう。コースを編集する前にコピーを残しておくと、配置を試しやすい。

ジャンプ台で跳んだとき、キャラが一番高くなる場所はどこだろう？　そこにコインを置いて、タップせずに取れるか試してみよう。取れなければ、コインを左右か上下に少しずつ移動する。

最後に、曲が終わるまで走り切って、クリア画面に `COIN` と `TRY` が表示されるか確認しよう。

## うまく動かないときは

### コイン1枚で数字が4増える

①の行が内側の `for` に入っていると、タイルを1マス消すたびに枚数が増える。`pyxel.play` と同じ位置まで字下げを戻そう。

### 台の音は鳴るのに跳べない

③の `-PAD_POWER` のマイナスを確認しよう。プラスのままだと下向きに速度が付く。

### ジャンプすると曲が止まる

④の `pyxel.play` の最初の数字が `0` だと、BGMと同じチャンネルを使ってしまう。効果音は `1` に変更する。

### 自分で置いた部品が反応しない

編集したファイル名と `pyxel.load()` のファイル名が一致しているか確認しよう。次に、イメージバンク1から部品を2×2マスで選び、保存してからゲームを再実行する。

## 完成版と見比べよう

「答え」を開くと、完成版のコード全体を確認できる。自分のコードと同じ番号の穴埋めを探して、字下げや記号の違いに注目しよう。

<details markdown="1">
<summary>答え</summary>

```python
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
```
</details>
