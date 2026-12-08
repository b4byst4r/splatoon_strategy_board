# スプラ作戦ボード

スプラトゥーン3の作戦を立てるための、ブラウザで使う作戦ボードです。
マップの図面の上にメイン・サブ・スペシャルウェポンのアイコンを置き、矢印・手書きの線・射程円・範囲を描き込めます。

**使ってみる:** https://b4byst4r.github.io/splatoon_strategy_board/

## できること

- ガチエリア・ガチヤグラ・ガチホコ・ガチアサリの図面（水表記なし、その1/その2 などの種類も切り替え可）
- メイン65種・サブ・スペシャルのアイコンを味方/敵の色で配置
- メインの射程円（試し撃ちライン基準。射程が2つあるブキはモード切り替え）
- ペン・矢印・円・範囲、元に戻す/やり直し
- 盤面はマップ×ルール×図面ごとにブラウザへ自動保存。バックアップの書き出し・読み込み
- 自分の画像で図面やアイコンを差し替え（同梱の画像より優先されます）

インストール不要で、`index.html` を開くだけで動きます（同梱画像の自動読み込みは Web サーバー経由のときだけ働きます）。

## フォルダ構成

```
index.html                 アプリ本体（1ファイル）
images/
  manifest.json            同梱画像の一覧（tools/build_assets.py が作る）
  main_weapon/             メインのアイコン（ファイル名 = ブキ名）
  sub_weapon/              サブのアイコン（ファイル名 = サブ名）
  special_weapon/          スペシャルのアイコン（ファイル名 = スペシャル名）
  map/<area|yagura|hoko|asari>/  図面（ファイル名例:「（エリア）ユノハナ大渓谷　水表記なし.webp」）
tools/build_assets.py      図面 zip の展開・軽量化と manifest.json の作成
```

## 画像を追加・更新するとき

1. アイコンは `images/<種類>/` に「ブキ名.png」のような名前で置きます。図面集の zip は `images/map/` に置きます。
2. `pip install pillow` のあと、`python tools/build_assets.py` を実行します。
3. 変わったファイルをコミットして push します。

## ローカルで確認する

```
python -m http.server 8000
```

ブラウザで http://localhost:8000/ を開きます。

## クレジット・注意

- 本ツールは非公式のファンメイドツールです。任天堂株式会社とは関係ありません。
- 「スプラトゥーン」および作中のブキ・ステージ等の名称・画像の権利は任天堂株式会社に帰属します。
- メインの射程の数値は [スプラトゥーン3 wiki（wikiwiki.jp/splatoon3mix）のブキ射程一覧表](https://wikiwiki.jp/splatoon3mix/%E3%83%96%E3%82%AD/%E3%83%96%E3%82%AD%E6%80%A7%E8%83%BD)（ver.10.1.0 時点）を参考にしています。サブ・スペシャルの範囲は目安です。
- 図面画像: [Sunfish(まんぼう)](https://note.com/sunfish3) 作（[配布元](https://note.com/sunfish3/n/nc3424446269f)）。[クリエイティブ・コモンズ 表示 4.0 国際 ライセンス（CC BY 4.0）](https://creativecommons.org/licenses/by/4.0/deed.ja)のもとで利用しています。公開用に縮小し、webp 形式に変換しています。

## ライセンス

プログラム（`index.html`, `tools/`）は MIT ライセンスです（[LICENSE](LICENSE)）。
`images/` 内の画像は MIT ライセンスの対象外で、それぞれの権利者に帰属します。
