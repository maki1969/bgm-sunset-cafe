# Benchmarks - 競合チャンネル分析

CLM のコンテンツ戦略・サムネイル設計・タイトル最適化の参考となるベンチマークチャンネル情報を一元管理する。

## ディレクトリ構成

```
benchmarks/
├── README.md                      # このファイル（インデックス）
├── common-patterns.md             # 全チャンネル共通の成功パターン
├── easemod.md                  # easemod 分析（S級アンダードッグ）
├── nanolifegroove.md           # nanoLifeGroove 分析（A級アンダードッグ）
├── rhythmogroove.md            # Rhythmogroove 分析（A級アンダードッグ）
├── betterliferadio.md          # BetterLifeRadio 分析（S級アンダードッグ）
├── pomodorokafe.md             # pomodorokafe. 分析
├── lofikittychannel.md         # Lofi Kitty 分析（参考）
├── otterspace-lofi.md          # Otterspace Lofi 分析（参考）
├── jazzhopcafe.md              # The Jazz Hop Café 分析（旧・参考保管）
└── chillloficapybara.md        # Chill Lofi Capybara 分析（旧・参考保管）
```

## メインベンチマーク（アンダードッグ重点）

登録者 < 50,000・2025年以降・VPH > 50 or 単発100万超えの条件に合致するチャンネル。

| チャンネル | 登録者 | 最高再生 | VPH | ランク | ポジション |
|---|---|---|---|---|---|
| [easemod](easemod.md) | 6,940 | 52万回 | **72** | S級 | 少数精鋭・Jazzhop日本語タイトル |
| [BetterLifeRadio](betterliferadio.md) | 13,500 | 39万回 | — | S級 | 洋楽×LIVE戦略・中毒注意フック |
| [nanoLifeGroove](nanolifegroove.md) | 5,750 | 35万回 | **91** | A級 | すきま時間訴求・157本投稿 |
| [Rhythmogroove](rhythmogroove.md) | 5,220 | 20万回×2 | — | A級 | 「完璧」感情語・コーヒー×グルーヴ |
| [pomodorokafe.](pomodorokafe.md) | 38,500 | 221,106 | — | 継続観察 | タイマー系・直接競合・高ER% |

## 参考チャンネル（旧ベンチマーク・保管）

| チャンネル | 登録者 | 動画数 | 備考 |
|---|---|---|---|
| [The Jazz Hop Café](jazzhopcafe.md) | 1,120,000 | 327 | aspirational - 1.1M登録大手 |
| [Chill Lofi Capybara](chillloficapybara.md) | 58,500 | 449 | 旧直接競合 |
| [Lofi Kitty](lofikittychannel.md) | 95,100 | 646 | 旧直接競合 |
| [Otterspace Lofi](otterspace-lofi.md) | 32,300 | 422 | 旧直接競合 |

## 更新履歴

- 2026-06-15: アンダードッグ戦略に転換。easemod / nanoLifeGroove / Rhythmogroove / BetterLifeRadio を新規追加。Jazz Hop Café / Chill Lofi Capybara を参考保管に移行
- 2026-06-10: benchmark_collector.py で最新データ取得（拡充版: ER%, 日次再生, タグ, サムネイル分析）
