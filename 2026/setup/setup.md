# WindowsでPythonとPyxelを準備しよう

自分のパソコンでコードを書いて、ゲームを動かせるようにしよう。最後に、**黒い画面に黄色い丸**が出て、**ドット絵を描く画面**も開けたら準備完了！

この手順は Windows 11（Intel・AMD の64ビット版）向け。インターネットにつないで始めよう。学校のパソコンでインストールが制限されていたら、先生に相談してね。

[PythonとVS Codeが入っている人はバージョン確認へ](#バージョンを確認しよう) ／ [day4〜6の教材をダウンロードする人はこちら](#ゲーム制作のファイルを準備する)

## 1　Pythonを入れよう

Pythonは、みんなが書いたプログラムを動かすためのソフトだよ。

### Pythonのインストール

1. [Python公式のWindowsダウンロードページ](https://www.python.org/downloads/windows/)で **Python install manager** を選ぶ。
2. インストールマネージャーのページで **MSIX** ファイルをダウンロードする。ファイルを開き、「インストール」を押そう。
3. インストールが終わったら、スタートメニューで「PowerShell」を検索して開く。
4. 次の1行を半角で入力して Enter キーを押そう。教材では Python 3.14 を使うよ。

```
py install 3.14
```

### バージョンを確認しよう

PowerShell は、パソコンに命令を送る画面。行の先頭に出ている `PS` から `>` までの部分は入力しなくていいよ。

```
py -3.14 --version
```

**Python 3.14.** に続いて数字が出ればOK。最後の数字は違っていても大丈夫。3.14 が見つからないときは、上のインストール手順に戻ろう。

## 2　Pyxelを入れよう

Pyxelは、Pythonで絵を描いたり、音を鳴らしたりするための道具。ドット絵を描く Pyxel Editor も一緒に入るよ。

### 教材と同じバージョンを入れる

同じPowerShellで、次の1行を実行しよう。ダウンロードが終わって、次の命令を入力できるようになるまで待ってね。

```
py -3.14 -m pip install pyxel==2.9.9
```

続けて、次の命令で確認しよう。

```
py -3.14 -m pyxel
```

最初の行に **Pyxel 2.9.9** と出て、その下に命令の一覧が出れば成功！ PowerShellは閉じていいよ。

## 3　VS Codeで作業場所を作ろう

### VS Codeと拡張機能を入れる

1. [Visual Studio Codeの公式サイト](https://code.visualstudio.com/Download)で Windows の **User Installer（x64）** をダウンロードする。
2. ダウンロードしたファイルを開き、画面に沿ってインストールしたら、VS Codeを起動する。
3. **Ctrl + Shift + X** を押して拡張機能を開く。`Japanese Language Pack for Visual Studio Code` を検索し、Microsoft のものを「Install」で入れる。日本語への切り替えと再起動を求められたら、案内に従おう。
4. もう一度 **Ctrl + Shift + X** を押す。`@id:ms-python.python` を検索して、Microsoft の **Python** をインストールする。

### 練習用フォルダを開く

1. **Windowsキー + E** でエクスプローラーを開く。「ドキュメント」に `pyxel_work` というフォルダを作る。
2. VS Codeの「ファイル」→「フォルダーを開く」で `pyxel_work` を選ぶ。信頼するか聞かれたら、自分で作ったフォルダか確認して許可しよう。
3. 「ファイル」→「自動保存」にチェックを入れる。
4. VS Codeの左側のエクスプローラーで「新しいファイル」を押し、`check.py` と入力して Enter キーを押す。
5. **Ctrl + Shift + P** を押して `Python: Select Interpreter` を検索する。「Python: インタープリターを選択」を開き、先ほど入れた **Python 3.14** を選ぼう。

## 4　動かしてみよう

### 黄色い丸を表示する

次のコードを VS Code の **check.py** に貼り付けよう。今はコードの意味が分からなくても大丈夫！

```python
import pyxel

pyxel.init(160, 120, title="Pyxel OK")
pyxel.cls(0)
pyxel.circ(80, 60, 20, 10)
pyxel.show()
```

**Ctrl + S** で保存して、右上の ▶「Python ファイルを実行」を押そう。黒い画面の真ん中に黄色い丸が見えたら成功！ ゲーム画面をクリックして **Esc** で閉じよう。

### Pyxel Editorを開く

VS Codeの「ターミナル」→「新しいターミナル」を選ぼう。下に出る画面で、今いるフォルダの名前が `pyxel_work` になっていることを確認して、次の命令を実行するよ。

```
py -3.14 -m pyxel edit test.pyxres
```

色の一覧と絵を描くマス目が出たら、好きな色を選んで1点描いてみよう。**Ctrl + S** で保存し、ウィンドウを閉じる。左側に `test.pyxres` が増えていたら準備完了！

day3の `pyxel edit character` は、このパソコンでは次のように入力してもOK。day3で使う絵は `character.pyxres` に保存しよう。

```
py -3.14 -m pyxel edit character.pyxres
```

**[day1 Pythonの基礎①に進む](../day1/day1_Pythonの基礎①.html)**

day1では、同じ `pyxel_work` の中に `hello.py` を新しく作ろう。次に勉強するときは、VS Codeでこのフォルダを開けば続きから始められるよ。

## 5　day4から使うゲームの教材

### ゲーム制作のファイルを準備する

day1〜3の練習が終わったら、ゲームのプログラムと絵、音楽をまとめてダウンロードしよう。

<a href="pyxel_game.zip" download>day4〜6の教材をダウンロード（ZIP）</a>

1. ダウンロードした `pyxel_game.zip` を右クリックし、「すべて展開」を選ぶ。day3で描いた絵と混ざらないように、別のフォルダに展開しよう。
2. VS Codeの「ファイル」→「フォルダーを開く」で、下のファイルが並んでいるフォルダを開こう。新しいフォルダでも Python 3.14 を選んでね。
3. その日のファイルを開き、右上の ▶ で実行しよう。絵と音楽も使うので、フォルダの中身は一緒にしておこう。

```
pyxel_game/
├── day4_start.py
├── day5_start.py
├── day6_start.py
├── character.pyxres
└── bgm/
    └── sample_bgm.ogg
```

## うまくいかないとき

### py が認識されない・py install が動かない

インストール後にPowerShellを開き直そう。以前のPythonが入っていて `py install` で「can't open file」と出る場合は、Python install manager を入れたうえで `pymanager install 3.14` を試してね。

### No module named pyxel と出る

VS Codeのターミナルで `py -3.14 check.py` を試そう。丸が出たら、右上の ▶ が使うPythonを確認するよ。PowerShellで次の命令を実行して、表示された場所と同じPythonを「インタープリターを選択」で選ぼう。丸が出ずに同じエラーになる場合は、手順2をもう一度試そう。

```
py -3.14 -c "import sys; print(sys.executable)"
```

### ファイルが見つからない

VS Codeの「ファイル」→「フォルダーを開く」で、動かすファイルが入っているフォルダを開き直し、新しいターミナルを作ろう。day4以降はZIPを展開したか、`character.pyxres` と `bgm` が見えるかも確認しよう。

[教材のもくじに戻る](../index.html)

<div id="page-references" hidden>
<a href="https://docs.python.org/ja/3/using/windows.html">WindowsでPythonを使う</a>
<a href="https://code.visualstudio.com/docs/python/python-tutorial">VS CodeでPythonを使う</a>
<a href="https://pypi.org/project/pyxel/2.9.9/">Pyxel 2.9.9</a>
</div>
