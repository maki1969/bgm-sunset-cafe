# 共通成功パターン

*最終更新: 2026-06-15*

## 分析対象

このファイルは `/benchmark` スキルで自動更新される。
手書きのパターン分析は「運用ベンチマーク」セクションより上に記載すること。

## アンダードッグ戦略ベンチマーク（2026-06-15 追加）

### 新規ベンチマーク概要

| チャンネル | 登録者 | 最高再生 | VPH | 主要タイトルパターン |
|------|---|---|---|---|
| easemod | 6,940 | 52万回 | 72 | `Playlist \|[情景+感情語+絵文字]\| JAZZHOP・WORK・STUDY・WALK` |
| BetterLifeRadio | 13,500 | 39万回 | — | `【洋楽Playlist】中毒注意⚠️ [ベネフィット語]洋楽プレイリスト🎧` |
| nanoLifeGroove | 5,750 | 35万回 | 91 | `【プレイリスト】[情景語] \| nano Life Groove \| JAZZHOP / HIPHOP` |
| Rhythmogroove | 5,220 | 20万回×2 | — | `【Playlist】[コーヒー+「完璧」語] \| Rhythmo groove \| JAZZHOP` |

### アンダードッグ共通タイトル設計パターン

#### パターンA: ラベル + 情景 + ジャンルタグ（easemod / nanoLifeGroove）
```
【プレイリスト】or Playlist | [情景語・感情語] | [チャンネル名] | [ジャンル]
```
- 全角括弧でラベルを先頭に置く
- 中核に日本語情景語（3〜10文字）
- 末尾にジャンルタグ列挙（JAZZHOP・WORK・STUDY等）

#### パターンB: フック型 + ベネフィット（BetterLifeRadio）
```
【洋楽Playlist】[注意喚起⚠️] [価値提案]プレイリスト🎧
```
- 「中毒注意」「センスが上がる」など行動変容・ベネフィット訴求
- 警告型フックでCTR誘引

#### パターンC: 感情完璧語 + コーヒー（Rhythmogroove）
```
【Playlist】[コーヒー/朝 + 完璧/すべてうまくいく語] | [チャンネル] | JAZZHOP
```
- 「完璧」「すべてがうまくいく」というポジティブ達成感
- コーヒー・朝という具体的シーン

### 絵文字使用パターン（アンダードッグ実証）

| 絵文字 | 用途 | 使用チャンネル |
|---|---|---|
| 😎☀️ | 気分良さ・開放感 | easemod |
| ⚠️ | 注意喚起・フック | BetterLifeRadio |
| 🎧 | 音楽/ヘッドフォン | BetterLifeRadio |

### 日本語タイトル感情語ランキング（アンダードッグ調査）

| 語 | チャンネル | 効果 |
|---|---|---|
| 気分が良くなる | easemod | CTR訴求・感情共鳴 |
| 軽く流れる溝 | easemod | リズム感・気軽さ |
| ゆるくノれる | nanoLifeGroove | カジュアル感 |
| 散歩が捗る | nanoLifeGroove | ユースケース直結 |
| すきま時間 | nanoLifeGroove | 日常浸透ターゲット |
| 完璧な〜 | Rhythmogroove | 達成感・肯定感 |
| すべてがうまくいく | Rhythmogroove | 強い肯定訴求 |
| 中毒注意 | BetterLifeRadio | リスクワード・フック |
| センスが上がる | BetterLifeRadio | 自己成長ベネフィット |

## 旧ベンチマーク（2026-06-10 データ実証）

| 指標 | The Jazz Hop Café | Chill Lofi Capybara | Lofi Kitty | Otterspace Lofi | pomodorokafe. | CLM 目標 |
|------|---|---|---|---|---|----------|
| 平均再生数 | 20,490 | 24,941 | 0 | 17,905 | 42,514 | — |
| 平均日次再生 | 164 | 436 | 0 | 444 | 525 | — |
| 平均ER% | 4.0% | 1.3% | 0.0% | 1.1% | 2.4% | — |
| 投稿頻度 | 117.6日おき | 11.8日おき | 0.0日おき | 8.0日おき | 59.3日おき | — |

## 投稿時間帯（JST）（2026-06-10 データ実証）

### The Jazz Hop Café

| 動画 | 投稿時刻(JST) | 再生数 |
|------|---------------|--------|
| cosy coffee club. ☕ autumn jazzy lofi be | 17:30 | 45,297 |
| one coffee please ☝ summer jazzy lofi be | 17:30 | 40,216 |
| pov: it’s time to turn over a new leaf.  | 17:30 | 34,733 |
| caffeine fix. ☕ winter jazzy lofi beats | 18:30 | 28,076 |
| pov: you take a walk in the snow to clea | 18:30 | 28,043 |
| cherry blossom cafe 🌸 spring jazzy lofi  | 18:30 | 27,601 |
| until we meet again. 🚃 chilled lofi beat | 17:30 | 27,137 |
| when will winter end. 🧣 a chilly lofi mi | 18:30 | 24,408 |
| i know who i am now. ⛩ japanese lofi bea | 17:30 | 22,190 |
| CozyJazz 🎷 Jazz Hop & Jazzy Lofi Beats | 18:30 | 20,495 |
| Thank You for the Tragedy. I Need It for | 17:30 | 20,177 |
| live in the moment. 🌂 anime lofi mix | 17:30 | 18,943 |
| my morning cup. ☕ jazzy lofi mix | 18:30 | 18,269 |
| let’s get a christmas tree! 🎄 christmas  | 18:30 | 17,896 |
| it’s time to improve my grades. ✍️ focus | 17:30 | 17,404 |
| sunsets in spring 春の夕焼け 💐 anime lofi bea | 17:30 | 17,298 |
| phew! what a year... i’m ready to start  | 18:30 | 16,666 |
| peace at last. 🚘 midnight lofi vibes | 18:30 | 16,160 |
| TOKYO:6AM LOFI MIX | 17:30 | 14,881 |
| time for a break. ☁ daydream lofi mix | 17:30 | 13,733 |
| A Japanese Journey 🎌 Asian & Anime Lofi  | 17:30 | 13,644 |
| Lofi for Gamers 🎮 Razer x The Jazz Hop C | 19:00 | 13,030 |
| ​@ALMIRAEVA performing Homework, her tra | 19:00 | 12,841 |
| Grounded by Nature 🪕 Folk Hop Music | 17:30 | 11,900 |
| welcome to the jazz club. 🎷 no ai lofi m | 18:30 | 11,887 |
| i’m the star of my own film, but nobody’ | 18:30 | 11,391 |
| Shūden-go 終電後 🔪 Halloween 8bit Lofi | 17:30 | 11,084 |
| lofi from the upside down. 🔦 stranger th | 19:30 | 10,668 |

### Chill Lofi Capybara

| 動画 | 投稿時刻(JST) | 再生数 |
|------|---------------|--------|
| First light, first coffee. ☕🌅 | 19:00 | 51,061 |
| I see you’re still awake. 🌧️👀 | 19:00 | 46,702 |
| a safe little corner for your favorite s | 19:01 | 15,741 |
| Finally… a day to do nothing 🌼 | 19:01 | 13,947 |
| Just Closed My Eyes… ☕ \| Capy’s Calm Spr | 20:00 | 11,980 |
| Coffee Time in the Park ☕ \| Capy’s Sprin | 20:00 | 10,217 |

### Otterspace Lofi

| 動画 | 投稿時刻(JST) | 再生数 |
|------|---------------|--------|
| Spring Feels Slow Today 🌿 Cozy Lofi Beat | 21:00 | 25,287 |
| Peaceful Blue Flowers Walk🌿Relaxing Lofi | 21:00 | 10,523 |

### pomodorokafe.

| 動画 | 投稿時刻(JST) | 再生数 |
|------|---------------|--------|
| 𝓵𝓪𝓿𝓮𝓷𝓭𝓮𝓻 𝓫𝓸𝓫𝓪 ♡ 𝟸𝟻/𝟻 𝟸𝚂𝙴𝚃𝚂 1𝙷𝚁 \| pomodor | 22:30 | 221,106 |
| 𝓫𝓵𝓾𝓮 𝓬𝓸𝓬𝓸𝓷𝓾𝓽 𝓫𝓸𝓫𝓪 🥥💙 𝟹𝟶/𝟷𝟶 𝟹 𝚂𝙴𝚃𝚂 𝟸𝙷𝚁 \|  | 22:00 | 135,142 |
| 𝒔𝒂𝒌𝒖𝒓𝒂 𝒎𝒂𝒕𝒄𝒉𝒂 🌸 𝟹𝟶/𝟷𝟶 𝟹 𝚂𝙴𝚃𝚂 𝟸𝙷𝚁 \| pomod | 21:01 | 125,516 |
| 𝒻𝒶𝓃𝒸𝓎 𝓈𝓉𝓇𝒶𝓌𝒷𝑒𝓇𝓇𝒾𝑒𝓈 ♡ 𝟸𝟻/𝟻 𝟺𝚂𝙴𝚃𝚂 𝟸𝙷𝚁 \| po | 05:54 | 107,494 |
| 𝒸𝒽𝓇𝒾𝓈𝓉𝓂𝒶𝓈 𝓁𝒶𝓉𝓉𝑒 🎄 𝟹𝟶/𝟷𝟶 𝟹 𝚂𝙴𝚃𝚂 𝟸𝙷𝚁 \| pom | 22:01 | 83,890 |
| 𝕤𝕥𝕣𝕒𝕨𝕓𝕖𝕣𝕣𝕪 𝕞𝕚𝕝𝕜 𝕓𝕠𝕓𝕒 💗 𝟸𝟻/𝟻 𝟺𝚂𝙴𝚃𝚂 𝟸𝙷𝚁 \|  | 22:00 | 77,958 |
| 𝙢𝙖𝙩𝙘𝙝𝙖 𝙙𝙖𝙡𝙜𝙤𝙣𝙖 𝙡𝙖𝙩𝙩𝙚 🍵 𝟸𝟻/𝟻 𝟺𝚂𝙴𝚃𝚂 𝟸𝙷𝚁 \|  | 22:30 | 56,215 |
| 𝓲𝓬𝓮𝓭 𝓵𝓮𝓶𝓸𝓷𝓪𝓭𝓮 🍋 𝟹𝟶/𝟻 𝟺𝚂𝙴𝚃𝚂 𝟸𝙷𝚁 \| pomodor | 21:01 | 55,073 |
| 𝓇𝑒𝒹 𝓋𝑒𝓁𝓋𝑒𝓉 𝒷𝓁𝑜𝓃𝒹𝒾𝑒 ❤ 𝟹𝙷𝚁 𝟻𝟶/𝟷𝟶 𝟹𝚂𝙴𝚃𝚂 \| p | 03:58 | 47,538 |
| 𝙥𝙞𝙣𝙠 𝙢𝙖𝙩𝙘𝙝𝙖 𝙡𝙖𝙩𝙩𝙚 🤍 𝟹𝟶/𝟷𝟶 𝟼𝚂𝙴𝚃𝚂 𝟺𝙷𝚁 \| po | 22:01 | 47,008 |
| 𝓅𝒾𝓃𝓀 𝒽𝑜𝓉 𝒸𝒽𝑜𝒸𝑜𝓁𝒶𝓉𝑒 💗 𝟸𝟻/𝟻 𝟺𝚂𝙴𝚃𝚂 𝟸𝙷𝚁 \| po | 22:01 | 42,529 |
| 𝐰𝐡𝐢𝐩𝐩𝐞𝐝 𝐜𝐚𝐫𝐚𝐦𝐞𝐥 𝐦𝐨𝐜𝐡𝐚 🤎 𝟸𝟻/𝟻 𝟺𝚂𝙴𝚃𝚂 𝟸𝙷𝚁 \| | 21:00 | 41,551 |
| 𝐢𝐜𝐞 𝐜𝐫𝐞𝐚𝐦 𝐬𝐚𝐧𝐝𝐰𝐢𝐜𝐡 🤎 𝟸𝟻/𝟻 𝟸𝚂𝙴𝚃𝚂 1𝙷𝚁 \| po | 22:01 | 39,763 |
| 𝓲𝓷𝓭𝓲𝓰𝓸 𝓭𝓻𝓮𝓪𝓶 𝓫𝓸𝓫𝓪 🦋💙 𝟹𝟶/𝟷𝟶 𝟹 𝚂𝙴𝚃𝚂 𝟸𝙷𝚁 \|  | 21:01 | 38,358 |
| 𝓂𝒶𝓉𝒸𝒽𝒶 𝓁𝒶𝓉𝓉𝑒 ♡ 𝟹𝙷𝚁 𝟻𝟶/𝟷𝟶 𝟹𝚂𝙴𝚃𝚂 \| pomodor | 22:00 | 37,609 |
| 𝐜𝐚𝐭 𝐤𝐚𝐟𝐞 🐈 𝟹𝟶/𝟷𝟶 𝟹 𝚂𝙴𝚃𝚂 𝟸𝙷𝚁 \| pomodoro f | 22:00 | 34,393 |
| 𝕗𝕣𝕖𝕤𝕙 𝕤𝕢𝕦𝕖𝕖𝕫𝕖𝕕 𝕠𝕛 🍊💙 𝟸𝟻/𝟻 𝟺𝚂𝙴𝚃𝚂 𝟸𝙷𝚁 \| po | 21:00 | 31,823 |
| 𝙘𝙖𝙥𝙮𝙗𝙖𝙧𝙖 𝙠𝙖𝙛𝙚 ♡ 𝟸𝟻/𝟻 𝟺𝚂𝙴𝚃𝚂 𝟸𝙷𝚁 \| pomodor | 23:01 | 30,600 |
| 𝕓𝕦𝕥𝕥𝕖𝕣𝕞𝕚𝕝𝕜 𝕡𝕒𝕟𝕔𝕒𝕜𝕖𝕤 🥞 𝟺𝙷𝚁 𝟹𝟶/𝟷𝟶 𝟼𝚂𝙴𝚃𝚂 \|  | 22:30 | 29,253 |
| 𝒃𝒖𝒏𝒏𝒚 𝒌𝒂𝒇𝒆 💗 𝟹𝟶/𝟷𝟶 𝟹 𝚂𝙴𝚃𝚂 𝟸𝙷𝚁 \| pomodoro | 21:00 | 28,735 |
| 𝓁𝓊𝒸𝓀𝓎 𝓂𝑒𝓁𝑜𝓃 𝓈𝑜𝒹𝒶 ☘🍈 𝟹𝟶/𝟷𝟶 𝟹 𝚂𝙴𝚃𝚂 𝟸𝙷𝚁 \| p | 21:00 | 28,295 |
| 𝐠𝐚𝐧𝐚𝐬𝐡𝐞 𝐦𝐨𝐜𝐡𝐚 𝐜𝐫𝐮𝐧𝐜𝐡 💗 𝟸𝟻/𝟻 𝟹𝚂𝙴𝚃𝚂 𝟷.𝟻𝙷𝚁  | 22:00 | 28,112 |
| 𝐡𝐨𝐥𝐢𝐝𝐚𝐲 𝐦𝐨𝐜𝐡𝐚 ☕ 𝟹𝟶/𝟷𝟶 𝟹 𝚂𝙴𝚃𝚂 𝟸𝙷𝚁 \| pomod | 22:31 | 27,309 |
| 𝓅𝒾𝓃𝓀 𝒾𝒸𝑒𝒹 𝒷𝓇𝑜𝓌𝓃𝒾𝑒𝓈 🍫 𝟹𝟶/𝟷𝟶 𝟹 𝚂𝙴𝚃𝚂 𝟸𝙷𝚁 \|  | 22:30 | 24,818 |
| 𝕤𝕥𝕣𝕒𝕨𝕓𝕖𝕣𝕣𝕪 𝕔𝕠𝕔𝕠𝕟𝕦𝕥 𝕕𝕣𝕚𝕟𝕜 🍓🥥 𝟸𝟻/𝟻 𝟸𝚂𝙴𝚃𝚂 1 | 21:00 | 24,780 |
| 𝓁𝓊𝒸𝓀𝓎 𝓂𝒶𝓉𝒸𝒽𝒶 𝓁𝒶𝓉𝓉𝑒 ☘ 𝟸𝟻/𝟻 𝟸𝚂𝙴𝚃𝚂 1𝙷𝚁 \| hy | 22:01 | 24,573 |
| 𝐬𝐭𝐫𝐚𝐰𝐛𝐞𝐫𝐫𝐲 𝐬𝐡𝐨𝐫𝐭𝐜𝐚𝐤𝐞 🍓 𝟹𝟶/𝟷𝟶 𝟹 𝚂𝙴𝚃𝚂 𝟸𝙷𝚁  | 22:01 | 24,566 |
| 𝘮𝘪𝘹𝘦𝘥 𝘣𝘦𝘳𝘳𝘺 𝘴𝘮𝘰𝘰𝘵𝘩𝘪𝘦 🍓 𝟸𝟻/𝟻 𝟹𝚂𝙴𝚃𝚂 𝟷.𝟻𝙷𝚁  | 23:30 | 24,239 |
| 𝒔𝒊𝒍𝒍𝒚 𝒈𝒐𝒐𝒔𝒆 𝒌𝒂𝒇𝒆 🦆 𝟸𝟻/𝟻 𝟺𝚂𝙴𝚃𝚂 𝟸𝙷𝚁 \| pomo | 21:01 | 23,422 |
| 𝓇𝒶𝓈𝓅𝒷𝑒𝓇𝓇𝓎 𝓂𝒶𝒸𝒶𝓇𝑜𝓃𝓈 💗 𝟹𝟶/𝟷𝟶 𝟹 𝚂𝙴𝚃𝚂 𝟸𝙷𝚁 \|  | 22:00 | 22,708 |
| 𝓰𝓵𝓪𝔃𝓮𝓭 𝓱𝓮𝓪𝓻𝓽 𝓭𝓸𝓷𝓾𝓽 💝 𝟹𝟶/𝟷𝟶 𝟹 𝚂𝙴𝚃𝚂 𝟸𝙷𝚁 \|  | 22:30 | 15,980 |
| 𝐮𝐛𝐞 𝐬𝐦𝐨𝐨𝐭𝐡𝐢𝐞 𝐛𝐨𝐛𝐚 💜 𝟸𝙷𝚁 𝟻𝟶/𝟷𝟶 𝟸𝚂𝙴𝚃𝚂 \| fo | 22:01 | 15,936 |
| 𝑺𝑷𝑹𝑰𝑵𝑮 𝑫𝑰𝑷𝑷𝑬𝑫 𝑺𝑻𝑹𝑨𝑾𝑩𝑬𝑹𝑹𝑰𝑬𝑺 🍓 𝟹𝟶/𝟷𝟶 𝟹 𝚂𝙴𝚃 | 21:00 | 14,914 |
| 𝕘𝕚𝕟𝕘𝕖𝕣𝕓𝕣𝕖𝕒𝕕 𝕞𝕒𝕟 🎄 𝟹𝟶/𝟷𝟶 𝟹 𝚂𝙴𝚃𝚂 𝟸𝙷𝚁 \| pom | 22:30 | 14,661 |
| 𝓂𝒶𝓉𝒸𝒽𝒶 𝓂𝒾𝓁𝓀 🥛💚 𝟸𝙷𝚁 𝟻𝟶/𝟷𝟶 𝟸𝚂𝙴𝚃𝚂 \| focus a | 21:01 | 14,075 |
| 𝐜𝐨𝐳𝐲 𝐛𝐫𝐞𝐚𝐤𝐟𝐚𝐬𝐭 𝐬𝐞𝐭 🍞🍯𝟹𝙷𝚁 𝟻𝟶/𝟷𝟶 𝟹𝚂𝙴𝚃𝚂 \| p | 22:30 | 13,921 |
| 𝘩𝑎𝑛𝑎𝑚𝑖 𝑑𝑎𝑛𝑔𝑜 🌸🍡 𝟸𝟻/𝟻 𝟸𝚂𝙴𝚃𝚂 1𝙷𝚁 \| hyper f | 21:00 | 12,360 |
| 𝒷𝓊𝒸𝒽𝑒 𝒹𝑒 𝓃𝑜𝑒𝓁 🎄 𝟹𝙷𝚁 𝟻𝟶/𝟷𝟶 𝟹𝚂𝙴𝚃𝚂 \| pomodo | 22:31 | 12,236 |
| 𝒓𝒐𝒃𝒊𝒏𝒔 𝒆𝒈𝒈 𝒄𝒖𝒑𝒄𝒂𝒌𝒆 🧁🥚 𝟸𝟻/𝟻 𝟺𝚂𝙴𝚃𝚂 𝟸𝙷𝚁 \| p | 21:00 | 11,871 |
| 𝒽𝒾𝒷𝒾𝓈𝒸𝓊𝓈 𝓉𝑒𝒶 🌺 𝟹𝙷𝚁 𝟻𝟶/𝟷𝟶 𝟹𝚂𝙴𝚃𝚂 \| focus a | 21:00 | 10,248 |


