# チャンネル方向性

*決定日: 2026-06-11*

## 基本情報

- チャンネル名: Ker-Choo CHILL
- 短縮名: coastal-cafe
- チャンネルID: UCooZ18sdQb32F92FoiufCHw
- ジャンル: lofi / retro-cartoon-jazz-hop / study-work-cafe
- コアメッセージ: Retro cartoon cafe vibes for the West Coast grind

## ポジショニング

- **差別化ポイント**: パブリックドメインのレトロカートゥーンキャラを固定マスコットとして立てる。競合（Jazz Hop Café: アニメ女子、Chill Lofi Capybara: カピバラ、pomodorokafe.: ドリンクオブジェクト）が未参入の「PD レトロアニメ × カフェジャズ Hop」ポジション
- **ターゲット視聴者**: アメリカ西海岸・英語圏ユーザー、勉強・作業・集中 BGM を求めるリスナー
- **主な利用シーン**: 勉強・リモートワーク・カフェ作業・朝のルーティン

## コンテンツ戦略

- **動画の長さ**: 90分固定
- **投稿頻度**: 毎日（コレクションはバッチ生成し、毎日1本公開スケジュールで運用推奨）
- **テーマの幅**: 西海岸・カリフォルニア情景を軸に展開（coastal_morning / cafe_afternoon / sunset_drive / late_night_studio / rainy_window）
- **1コレクション楽曲数**: 22トラック（90分 ÷ 4分/曲）

## タイトルテンプレート

TTP ベース（Jazz Hop Café スタイル）:

```
{scene}. {emoji} {context} jazz hop lofi beats
```

**例**:
- `last light at the diner. ☕ West Coast jazz hop lofi beats`
- `closing shift at the cafe. 🎷 California jazz hop lofi beats`
- `morning window, no alarm. 🌅 coastal jazz hop lofi beats`

## ビジュアルアイデンティティ

- **サムネイル方針**: テキストあり（pomodorokafe. 型テキストレイアウト × PD レトロカートゥーンキャラ）
- **ブランド背景色**: `#F7E4C5`（ウォームクリーム）
  - 根拠: analytics で明度・暖色系サムネが再生数と正相関（brightness r=+0.334, dominant_hue r=+0.307）
- **構図ルール**: キャラ右寄り / テキスト左上 / 中央〜左にドリンクオブジェクト
- **TTP 対象サムネ**:
  - `pomodorokafe`（テキストレイアウト・構造参照）
  - `jazzhopcafe`（ロフィアート・カフェ雰囲気参照）
  - `chillloficapybara`（キャラ × コージー配色参照）

> **キャラ選定メモ**: Betty Boop・Felix the Cat は商標が存続中のためリスクあり。Ko-Ko the Clown（Fleischer Studios, PD）またはラバーホースアニメーション風のオリジナルキャラクターを推奨。

## 音楽設定

- **音楽エンジン**: Suno
- **`genre_line`（英語直訳）**: `jazzy lofi hip hop, California coastal cafe, warm upright bass, muted trumpet, vinyl crackle, retro vintage feel, chill study grooves`
- **`exclude_styles`**: `trap, 808 bass drops, EDM, aggressive percussion, electric guitar solos, sad emotional`
- **1コレクションあたりの楽曲数**: 22トラック

## テーマ → アクティビティ・シーン対応表（theme_scenes）

| テーマスラッグ | シーンフレーズ（英語） |
|---|---|
| `coastal_morning` | first light on the Pacific Coast |
| `cafe_afternoon` | afternoon at a coastal cafe |
| `sunset_drive` | Pacific Coast Highway golden hour |
| `late_night_studio` | midnight session at the jazz studio |
| `rainy_window` | winter rain on the California window |

## 決定の根拠

| 項目 | 根拠 |
|---|---|
| 英語メイン（西海岸向け） | 戦略的意思決定。※現データでは日本語タイトル +67% 再生だが、グローバル英語圏市場を優先 |
| 90分固定 | 競合主流（1〜2時間）の中間。完全な学習セッション1回分に対応 |
| レトロカートゥーン差別化 | 現チャンネルの既存資産（Retro Cartoon シリーズが再生数 TOP3）を継承・強化 |
| ブランド背景色 #F7E4C5 | analytics: 上位動画が明度180以上・暖色系に集中 |
| 22トラック | 90分 ÷ 4分/曲 = 22.5 → 22トラック |
| pomodorokafe. TTP | 38K登録・平均再生42K が最高効率（登録者比でトップ）。テキストサムネレイアウトを転写 |
