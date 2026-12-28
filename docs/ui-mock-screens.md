# 📱 UIモックの画面集

街やアプリでよく見る画面の型を TOON だけで書いた、絵 409枚と動く版 184枚です。店・人・町・作品の名前はどれも架空で、券・明細・役所や病院の画面は見本です。使えるものとしては作っていません。

- ✏️ **使い方:** 近い画面のフェンスを写して、文字と数を書き換えます。部品と枠の書き方は [ui-mocks.md](https://github.com/myon-bioinformatics/ascii_artist/blob/main/docs/ui-mocks.md) の表にあります。
- 👆 **動く版:** 見出しが 👆 の画面は `blocks` で書いてあり、押す・選ぶ・数えるがその場で働きます。JavaScript は使いません。絵を動く版に替えるときは、[動く部品の表](https://github.com/myon-bioinformatics/ascii_artist/blob/main/docs/ui-mocks.md#when-a-part-must-work)を見てください。
- ↔️ `::::details` と `:::samples` は、[markdown](https://github.com/myon-bioinformatics/markdown) で描くと、開いて横に送るカードの並びになります。図の次のカードに、その書き方が出ます。

| ジャンル | 🖼 絵 | 👆 動く版 |
| --- | --- | --- |
| [🍱 食べる・買う](#-食べる買う) | 27 | 14 |
| [🚃 移動・旅・荷物](#-移動旅荷物) | 28 | 9 |
| [🏥 医療・美容・からだ・ペット](#-医療美容からだペット) | 24 | 11 |
| [🏛 役所・防災・地域の暮らし](#-役所防災地域の暮らし) | 23 | 7 |
| [💼 仕事・業務](#-仕事業務) | 33 | 11 |
| [💻 開発・運用](#-開発運用) | 26 | 8 |
| [🎒 学ぶ・調べる](#-学ぶ調べる) | 24 | 6 |
| [🎮 ゲーム・スポーツ・娯楽](#-ゲームスポーツ娯楽) | 34 | 7 |
| [🔌 家電・機械・車](#-家電機械車) | 33 | 11 |
| [👥 人・お金・住まい・読みもの・写真](#-人お金住まい読みもの写真) | 51 | 19 |
| [🫙 どのアプリにもある画面](#-どのアプリにもある画面) | 32 | 7 |
| [💬 会話の中の画面](#-会話の中の画面) | 74 | 74 |

## 🍱 食べる・買う

- 👆 食券を組み合わせる盤面・スニーカーの色と在庫・鍋の買い出しリスト・オークションの入札・セルフレジ・ポイントカード・QRコード決済・支払い方法の選択・レビュー投稿・料金プランの比較・商品の比較・ほしい物リスト・再入荷のお知らせ登録・近くの店舗検索
- 🖼 出前のメニュー・出前の到着待ち・飲食店の席予約・食券の券売機・テーブルの注文端末・スーパーのチラシ・商品の詳細（色とサイズ）・買い物かご・注文の履歴・フリマに出品する・オークションの入札・クーポンの一覧・レシート・セルフレジ・定期便の管理・返品の受付・フードコートの呼び出し画面・お店の口コミ・ポイントカード・QRコード決済・支払い方法の選択・レビュー投稿・料金プランの比較・商品の比較・ほしい物リスト・再入荷のお知らせ登録・近くの店舗検索

::::details 🍱 食べる・買う（絵 27・動く版 14）
:::samples 🍱 食べる・買う（絵 27・動く版 14）
**👆 食券を組み合わせる盤面**

品のボタンを押すと、枚数と合計がその場で変わる。↺ で最初に戻る

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 麺処 ひかり 食券（見本）
    blocks[2]:
      - type: tally
        label: 🎫 1人分を選ぶ
        unit: 円
        look: cells
        columns: 3
        note: 薄いボタンは売り切れ。注文は送られません
        items[15]{icon,text,value,count,off}:
          🍜,しょうゆ 780,780,1,
          🍜,みそ 850,850,,
          🍜,つけ麺 920,920,,true
          🥚,味玉 120,120,,
          🌿,のり 100,100,,
          🥩,角煮 250,250,,
          💪,大盛 100,100,1,
          🍥,替玉 130,130,,
          🍚,ライス 150,150,,
          🥟,餃子3個 220,220,,
          🍗,から揚げ 380,380,,
          🫛,枝豆 200,200,,
          🍵,ウーロン 180,180,,
          🥤,ラムネ 180,180,,
          🎟️,学生証 －50,-50,,
      - type: accordion
        items[2]{text,note}:
          💴 使えるお金,千円札・五百円玉・百円玉・五十円玉・十円玉。1万円札は隣の両替機へ
          🍜 食券を出したあと,カウンターに食券を置き、麺のかたさを伝える
~~~

---

**👆 スニーカーの色と在庫**

色の札を押すと、その色のサイズごとの在庫と届く日に替わる。足の形の切り替えで、試すサイズの順も変わる

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: 軽い布のスニーカー（見本）
    blocks[4]:
      - type: kv
        rows[2]:
          - [2]: 💴 価格,"6,480円（8,100円の2割引）"
          - [2]: ⚖️ 重さ,片足 190g（24.0cm）
      - type: tabs
        look: segments
        tabs[3]:
          - label: ⚪ 白
            blocks[1]:
              - type: table
                headers[3]: サイズ,在庫,届く日
                rows[4]:
                  - [3]: 23.0cm,○ あり,12月29日（火）
                  - [3]: 23.5cm,△ 残り3足,12月29日（火）
                  - [3]: 24.0cm,○ あり,12月29日（火）
                  - [3]: 24.5cm,× なし,1月15日（金）に入荷
          - label: 🔵 紺
            blocks[2]:
              - type: table
                headers[3]: サイズ,在庫,届く日
                rows[4]:
                  - [3]: 23.0cm,○ あり,12月29日（火）
                  - [3]: 23.5cm,○ あり,12月29日（火）
                  - [3]: 24.0cm,△ 残り1足,12月29日（火）
                  - [3]: 24.5cm,○ あり,12月30日（水）
              - type: notice
                tone: warn
                text: 紺の 24.0cm は最後の1足。次の入荷は未定
          - label: 🟡 黄
            blocks[2]:
              - type: table
                headers[3]: サイズ,在庫,届く日
                rows[4]:
                  - [3]: 23.0cm,× なし,入荷の予定なし
                  - [3]: 23.5cm,○ あり,12月30日（水）
                  - [3]: 24.0cm,○ あり,12月30日（水）
                  - [3]: 24.5cm,× なし,入荷の予定なし
              - type: notice
                tone: info
                text: 黄は今季かぎりの色
      - type: switch
        label: 👣 足の幅が広い・甲が高い
        note: 切り替えると、試す順が変わる
        blocks[1]:
          - type: stepper
            label: 幅が広い足で試す順
            steps[3]{label,note}:
              いつもより 0.5cm 上,つま先に 1cm ほどの余り
              ひもを1段ゆるめる,甲の当たりを見る
              いつものサイズ,かかとが浮くときだけ戻す
        off[1]:
          - type: stepper
            label: ふつうの幅の足で試す順
            steps[2]{label,note}:
              いつものサイズ,厚い靴下をはくなら次へ
              0.5cm 上,かかとが浮かなければこちらでも
      - type: accordion
        items[2]{text,note}:
          🧼 お手入れ,中敷きを外して手洗いし、日陰で乾かす
          ↩️ 返品,室内で試しただけなら 14日以内
~~~

---

**👆 鍋の買い出しリスト**

人数を切り替えると分量が替わり、かごに入れた品を押すと数が進む。下のクーポンは売り場の札で絞れる

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 鶏だんご鍋の買い出し（見本）
    blocks[3]:
      - type: switch
        label: 👪 4人分にする
        note: オフのあいだは2人分。先に人数を決めてから印をつける
        blocks[1]:
          - type: checklist
            title: 🛒 4人分
            items[8]{text,note}:
              🥬 白菜,1/2 個
              🧅 長ねぎ,2 本
              🍄 しいたけ,8 枚
              🥕 にんじん,1 本
              🍗 鶏ひき肉,500 g
              🧊 木綿豆腐,2 丁
              🍲 鍋つゆ,2 袋
              🍜 しめのうどん,3 玉
        off[1]:
          - type: checklist
            title: 🛒 2人分
            items[8]{text,note}:
              🥬 白菜,1/4 個
              🧅 長ねぎ,1 本
              🍄 しいたけ,4 枚
              🥕 にんじん,1/2 本
              🍗 鶏ひき肉,250 g
              🧊 木綿豆腐,1 丁
              🍲 鍋つゆ,1 袋
              🍜 しめのうどん,2 玉
      - type: dialog
        label: 🔄 売り切れのときの代わり
        title: 🔄 代わりになる品
        blocks[1]:
          - type: kv
            rows[4]:
              - [2]: 🥬 白菜,キャベツ・もやし
              - [2]: 🍄 しいたけ,しめじ・えのき
              - [2]: 🍗 鶏ひき肉,豚ひき肉・鶏もも肉
              - [2]: 🍜 しめのうどん,ごはんと卵で雑炊
      - type: filter
        label: 🎟️ 使えるクーポン
        tags[4]: 🥬 野菜,🍗 肉,🧊 日配,⏰ 今日まで
        items[7]{text,icon,note,value,tags}:
          白菜 どのサイズでも,🥬,お一人さま1点,30円引,🥬 野菜|⏰ 今日まで
          きのこ 2パック,🍄,しいたけ・しめじ・えのき,50円引,🥬 野菜
          ひき肉 300g以上,🍗,鶏・豚・合いびき,1割引,🍗 肉|⏰ 今日まで
          鶏もも肉,🍗,夕方5時から,2割引,🍗 肉
          豆腐 2丁,🧊,木綿と絹の組み合わせも可,20円引,🧊 日配
          ゆでうどん 3玉,🍜,袋入りだけ,30円引,🧊 日配|⏰ 今日まで
          "500円以上の買い物",🧾,ほかの券と一緒に使える,20円引,⏰ 今日まで
~~~

---

**🛵 出前のメニュー**

評価・時間・配達料のチップ、届け方と分類の切り替え、写真つきの品、最低注文額と配達料無料までの残り

~~~toon
ui-mock:
  title: 出前のメニュー
  chrome: phone
  theme: light
  window_title: どんぶり みなと亭（見本）
  parts[9]:
    - kind: chip
      text: ★ 4.3
      on: false
    - kind: chip
      text: 25〜35分
      on: false
    - kind: chip
      text: 配達料 250円
      on: false
    - kind: tabs
      look: segments
      items[2]: 配達,持ち帰り
      selected: 1
    - kind: tabs
      items[4]: 人気,丼,うどん,一品
      selected: 1
    - kind: gallery
      columns: 2
      thumb: image
      items[4]{title,note,art,tone}:
        親子丼,890円 ・ かごに1,🍚,accent
        焼き餃子 6個,420円 ・ かごに1,🥟,accent
        かつ丼,"1,050円",🍲,neutral
        きつねうどん,780円,🍜,neutral
    - kind: progress
      text: "いま 1,310円。あと190円で注文できます（最低 1,500円）"
      value: 87
    - kind: toast
      text: あと ¥320 で配達料が無料
      icon: 🛵
      tone: info
    - kind: buttons
      items[2]{label,tone,mark}:
        はし 1膳,neutral,""
        かごを見る,accent,cursor
~~~

---

**🗺 出前の到着待ち**

大きな残り時間の下に、道の線画と配達員の位置、作る・運ぶの経過

~~~toon
ui-mock:
  title: 出前の到着待ち
  chrome: phone
  theme: dark
  window_title: 注文の状況（見本）
  parts[7]:
    - kind: statusbar
      time: "18:54"
      icons[2]: 📶,🔋
    - kind: text
      text: あと 8分
      look: display
    - kind: image
      lines[5]:
        - [4]: 0,20,160,20
        - [4]: 0,60,160,60
        - [4]: 40,0,40,80
        - [4]: 110,0,110,80
        - [8]: 10,20,40,20,40,60,145,60
      dots[3]:
        - [3]: 10,20,4
        - [3]: 84,60,7
        - [3]: 145,60,4
      labels[4]{x,y,text}:
        12,9,お店
        75,11,みなと通り
        84,46,配達員
        138,72,お届け先
      text: お届け先まで あと900m
    - kind: timeline
      items[4]{time,text,note,state}:
        "18:32",注文を受け付けました,,done
        "18:36",お店が作っています,みなと亭（見本）,done
        "18:51",配達員が受け取りました,自転車で向かっています,now
        "19:02",到着の予定,,todo
    - kind: toggle
      text: 玄関前に置いてもらう
      on: true
    - kind: bubble
      text: 階段の手前に置いてください
      side: right
      tone: info
    - kind: buttons
      items[2]{label,tone,mark}:
        困ったとき,neutral,
        配達員に連絡,accent,
~~~

---

**🍽 飲食店の席予約**

左に月の暦、右に人数と時刻のます目。取れない日と時刻は消してある

~~~toon
ui-mock:
  title: 飲食店の席予約
  chrome: browser
  window_title: 灯台食堂（見本）／ 席の予約
  parts[3]:
    - kind: stepper
      items[4]: 日と人数,コース,お名前,確認
      selected: 1
    - kind: columns
      items[2]:
        - title: 2027年1月（水曜定休）
          wide: true
          parts[2]:
            - kind: cells
              header: true
              rows[7]:
                - [7]: 日,月,火,水,木,金,土
                - [7]: "","","","","",1,2
                - [7]: 3,4,5,6,7,8,9
                - [7]: 10,11,12,13,14,15,16
                - [7]: 17,18,19,20,21,22,23
                - [7]: 24,25,26,27,28,29,30
                - [7]: 31,"","","","","",""
              chosen[1]: "16"
              tones[1]{cell,tone}:
                "9",danger
              off[8]: "1","2","3","6","9","13","20","27"
            - kind: text
              text: 1日〜3日は正月休み。赤い9日は満席
              look: muted
        - title: 人数と時刻
          wide: true
          parts[4]:
            - kind: tabs
              look: segments
              items[4]: 2名,3名,4名,5名〜
              selected: 3
            - kind: cells
              look: keys
              rows[3]:
                - [3]: "17:00","17:30","18:00"
                - [3]: "18:30","19:00","19:30"
                - [3]: "20:00","20:30","21:00"
              chosen[1]: "18:00"
              off[3]: "18:30","19:00","19:30"
            - kind: radio
              items[3]: テーブル,個室,カウンター
              selected: 1
            - kind: pairs
              items[3]{label,value,look}:
                日時,1月16日（土）18:00,
                人数,4名・テーブル,
                お席の時間,2時間まで,muted
    - kind: buttons
      items[2]{label,tone,mark}:
        電話で相談,neutral,
        コースを選ぶ,accent,cursor
~~~

---

**🎫 食券の券売機**

入れた金額の大きな表示、品のボタンが並ぶ盤面、売り切れ、おつり

~~~toon
ui-mock:
  title: 食券の券売機
  chrome: panel
  window_title: 麺処 ひかり 食券（見本）
  parts[6]:
    - kind: text
      text: "残り 1,120円"
      look: display
    - kind: cells
      look: keys
      rows[5]:
        - [4]: しょうゆ 780,みそ 850,しお 780,つけ麺 920
        - [4]: 味玉 120,のり 100,ねぎ 100,角煮 250
        - [4]: 大盛 100,替玉 130,半ライス 100,ライス 150
        - [4]: 餃子3個 220,餃子6個 400,から揚げ 380,枝豆 200
        - [4]: ビール 500,ウーロン 180,ラムネ 180,お子様 450
      chosen[2]: しょうゆ 780,大盛 100
      off[2]: 角煮 250,つけ麺 920
      tones[13]{cell,tone}:
        しょうゆ 780,danger
        みそ 850,danger
        しお 780,danger
        大盛 100,warning
        替玉 130,warning
        半ライス 100,warning
        ライス 150,warning
        餃子3個 220,success
        餃子6個 400,success
        から揚げ 380,success
        枝豆 200,success
        ウーロン 180,info
        ラムネ 180,info
    - kind: text
      text: 太い枠は選んだ品、取り消し線は売り切れ。上から 麺・具・大盛とご飯・一品・飲み物
      look: muted
    - kind: pairs
      items[3]{label,value,look}:
        入れた金額,"2,000円",
        選んだ品 2点,"880円",
        おつり,"1,120円",total
    - kind: toast
      icon: ⚠
      tone: warning
      text: "新しい紙幣は隣の両替機へ。1万円札は使えません"
    - kind: buttons
      items[2]{label,tone,mark}:
        おつり,danger,
        食券を出す,accent,cursor
~~~

---

**🍣 テーブルの注文端末**

分類のタブ、届く知らせ、3列の品、わさび抜きの切り替え、皿の数と会計の目安、店員を呼ぶボタン

~~~toon
ui-mock:
  title: テーブルの注文端末
  chrome: window
  theme: dark
  window_title: 回転ずし なぎさ（見本）　12番テーブル
  parts[6]:
    - kind: tabs
      items[5]: おすすめ,にぎり,一品,ドリンク,デザート
      selected: 2
    - kind: toast
      text: ご注文の品がまもなくレーンに届きます（まぐろ ×2）
      icon: 🔔
      tone: success
    - kind: columns
      items[3]:
        - title: ""
          wide: false
          parts[1]:
            - kind: menu
              items[6]: おすすめ,にぎり,軍艦・巻物,一品・汁物,デザート,飲み物
              selected: 2
        - title: にぎり
          wide: true
          parts[2]:
            - kind: gallery
              columns: 3
              thumb: image
              items[6]{title,note,art,tone}:
                まぐろ,120円,🍣,accent
                サーモン,120円,🍣,neutral
                えび,120円,🦐,neutral
                いか,120円,🦑,neutral
                うなぎ,180円,🐟,neutral
                たまご,120円,🍳,neutral
            - kind: pagination
              count: 4
              selected: 1
        - title: これから頼む
          wide: false
          parts[4]:
            - kind: pairs
              items[2]{label,value,look}:
                サーモン,2皿,""
                うなぎ,1皿,""
            - kind: toggle
              text: さび抜き
              on: true
            - kind: text
              text: 一度に4皿まで
              look: muted
            - kind: buttons
              items[1]{label,tone,mark}:
                注文する,accent,cursor
    - kind: progress
      text: あと3皿でくじ1回（12皿 ／ 15皿）
      value: 80
    - kind: pairs
      items[3]{label,value,look}:
        120円の皿 9枚,"1,080円",""
        180円の皿 3枚,540円,""
        ここまでのお会計,"1,620円",total
    - kind: buttons
      items[3]{label,tone,mark}:
        🔔 店員を呼ぶ,warning,""
        📋 注文履歴,neutral,""
        ✅ 注文する,success,""
~~~

---

**📰 スーパーのチラシ**

紙に見出しと目玉の大きな値段が4つ、下に日替わりの表

~~~toon
ui-mock:
  title: スーパーのチラシ
  chrome: paper
  parts[7]:
    - kind: text
      text: 年末 大市 ／ スーパーあおば（見本）
      look: heading
    - kind: text
      text: "12月29日（火）・30日（水）の2日間 朝9時〜夜9時"
    - kind: columns
      items[4]:
        - title: 🥬 白菜 1/4
          parts[2]:
            - kind: text
              text: 98円
              look: display
            - kind: text
              text: 税込 105.84円
              look: muted
        - title: 🥚 たまご 10個
          parts[2]:
            - kind: text
              text: 198円
              look: display
            - kind: text
              text: 税込 213.84円
              look: muted
        - title: 🍜 生そば 3食
          parts[2]:
            - kind: text
              text: 298円
              look: display
            - kind: text
              text: 税込 321.84円
              look: muted
        - title: 🍤 えび天 2本
          parts[2]:
            - kind: text
              text: 350円
              look: display
            - kind: text
              text: 税込 378円
              look: muted
    - kind: chip
      text: お一人さま 2点限り
    - kind: chip
      text: 売り切れご免
    - kind: divider
      text: 年末年始の営業
    - kind: table
      rows[4]:
        - [3]: 日,時間,お買い得
        - [3]: 31日（木）,9時〜18時,おせちの品 2割引
        - [3]: 1日（金）,休み,―
        - [3]: 2日（土）,10時〜19時,初売り 福袋
~~~

---

**👟 商品の詳細（色とサイズ）**

写真と説明を左右に置き、色×サイズの在庫を罫線の表で選ぶ

~~~toon
ui-mock:
  title: 商品の詳細（色とサイズ）
  chrome: browser
  theme: light
  window_title: くつの青葉（見本）
  parts[3]:
    - kind: breadcrumb
      items[4]: ホーム,レディース,くつ,スニーカー
    - kind: columns
      items[2]:
        - parts[3]:
            - kind: image
              art: 👟
            - kind: gallery
              columns: 3
              items[3]{title,art,tone}:
                横,👟,accent
                裏,👣,
                着用,🚶,
            - kind: text
              text: 1 / 3
              look: muted
        - title: 軽い布のスニーカー
          wide: true
          parts[6]:
            - kind: rating
              value: 4
              text: 4.3（212件）
            - kind: pairs
              items[2]{label,value,look}:
                通常価格,"8,100円",strike
                いまの価格 2割引,"6,480円",total
            - kind: cells
              look: grid
              header: true
              rows[4]:
                - [5]: 色＼cm,"23.0","23.5","24.0","24.5"
                - [5]: ⚪ 白,○,残3,○,無
                - [5]: 🔵 紺,○,○,残1,○
                - [5]: 🟡 黄,無,○,○,無
              chosen[1]: r3c4
              off[1]: 無
              tones[2]{cell,tone}:
                残3,warning
                残1,warning
            - kind: toast
              icon: ⏳
              tone: warning
              text: 紺・24.0cm は残り1足です
            - kind: buttons
              items[2]{label,tone,mark}:
                ♡ お気に入り,neutral,
                かごに入れる,accent,cursor
            - kind: text
              text: "明日 12月29日（火）までにお届け。14日以内は返品できます"
              look: muted
    - kind: accordion
      items[3]{text,open}:
        サイズの選び方,true
        素材とお手入れ,false
        口コミ 212件,false
~~~

---

**🛒 買い物かご**

手続きの段、品と数と小計の表、残りわずかの注意、送料無料までの棒、クーポン、贈り物の包装、合計

~~~toon
ui-mock:
  title: 買い物かご
  chrome: phone
  window_title: 買い物かご（5点）
  parts[8]:
    - kind: stepper
      items[4]: カート,お届け先,お支払い,完了
      selected: 1
    - kind: table
      rows[4]:
        - [3]: 商品,数,小計
        - [3]: ハンドソープ 詰め替え,－ 2 ＋,796円
        - [3]: ランチクロス 藍,－ 1 ＋,"1,280円"
        - [3]: 方眼ノート 5冊組,－ 2 ＋,"1,284円"
    - kind: text
      text: ランチクロスは残り1点
      look: muted
    - kind: progress
      text: "あと620円で送料無料（3,980円から）"
      value: 84
    - kind: field
      text: FUYU300
      label: クーポン
      note: 300円引きを使いました
      invalid: false
    - kind: toggle
      text: ギフト包装（＋¥200）
      on: false
    - kind: pairs
      items[4]{label,value,look}:
        商品の小計,"3,360円",""
        送料,550円,""
        クーポン,－300円,""
        合計（税込）,"3,610円",total
    - kind: buttons
      items[2]{label,tone,mark}:
        買い物を続ける,neutral,""
        レジへ進む,accent,cursor
~~~

---

**📦 注文の履歴**

注文ごとに横長の帯（写真・中身・操作）を積む。年と状態で絞る

~~~toon
ui-mock:
  title: 注文の履歴
  chrome: browser
  window_title: ひかり商店（見本）／ 注文の履歴
  parts[8]:
    - kind: input
      leading: 🔍
      text: 買ったものを探す
    - kind: select
      text: 期間
      items[2]: 2026年,すべての状態
    - kind: divider
      text: "12月27日（日）の注文 ・ 3,610円"
    - kind: columns
      items[3]:
        - parts[1]:
            - kind: image
              art: 🧴🍱📓
        - title: 明日 12月29日（火）に届く予定
          wide: true
          parts[2]:
            - kind: text
              text: ハンドソープ ほか2品
            - kind: stepper
              items[4]: 注文,準備,発送,お届け
              selected: 3
        - parts[2]:
            - kind: buttons
              items[1]{label,tone,mark}:
                荷物を追う,accent,cursor
            - kind: buttons
              items[1]{label,tone,mark}:
                領収書（見本）,neutral,
    - kind: divider
      text: "12月19日（土）の注文 ・ 6,480円"
    - kind: columns
      items[3]:
        - parts[1]:
            - kind: image
              art: 👟
        - title: 12月21日（月）にお届け済み
          wide: true
          parts[2]:
            - kind: text
              text: 軽い布のスニーカー 紺 24.0cm
            - kind: text
              text: 返品は1月4日（月）まで
              look: muted
        - parts[2]:
            - kind: buttons
              items[1]{label,tone,mark}:
                もう一度買う,neutral,
            - kind: buttons
              items[1]{label,tone,mark}:
                返品する,neutral,
    - kind: pagination
      count: 5
      selected: 1
    - kind: text
      text: 2026年は 24件の注文
      look: muted
~~~

---

**📸 フリマに出品する**

写真の枠、品名、分類と状態、送料の持ち方、値段から手数料を引いた手取り、値下げの相談の切り替え

~~~toon
ui-mock:
  title: フリマに出品する
  chrome: phone
  theme: light
  window_title: 出品する（見本）
  parts[10]:
    - kind: appbar
      title: 出品する
      leading: ✕
      actions[1]: 💾
    - kind: gallery
      columns: 4
      thumb: image
      items[4]{title,note,art,tone}:
        表紙,"",🧥,accent
        背中,"",🧥,neutral
        えり,"",🧣,neutral
        追加,"",＋,neutral
    - kind: field
      text: ウールのコート M 2回着用
      label: 商品名
      note: 14 / 40字
      invalid: false
    - kind: select
      text: 分類
      items[1]: 服 › 上着
    - kind: select
      text: 状態
      items[1]: 目立った傷や汚れなし
    - kind: radio
      items[2]: 送料込み（出品者が払う）,着払い
      selected: 1
    - kind: field
      text: "¥ 2,400"
      label: 販売価格
      note: "似た品は 1,800〜3,200円で売れています"
      invalid: false
    - kind: pairs
      items[4]{label,value,look}:
        販売価格,"2,400円",""
        手数料 10%,－240円,""
        送料,－210円,""
        手取り,"1,950円",total
    - kind: toggle
      text: 値下げの相談を受ける
      on: true
    - kind: buttons
      items[2]{label,tone,mark}:
        下書きに残す,neutral,""
        出品する,accent,""
~~~

---

**🔨 オークションの入札**

いまの値段と残り時間、値上がりの線、追い越された知らせ、次の額の升目、自動入札の切り替え、入札の履歴

~~~toon
ui-mock:
  title: オークションの入札
  chrome: phone
  theme: dark
  window_title: 古い柱時計 動作未確認（見本）
  parts[9]:
    - kind: text
      text: "12,500円"
      look: display
    - kind: stats
      items[3]{label,value}:
        残り,4分12秒
        入札,18件
        見ている人,46人
    - kind: image
      text: 値上がりのようす（18件の入札）
      broken: false
      lines[2]:
        - [6]: 0,60,0,0,160,0
        - [28]: 0,4,30,4,30,10,55,10,55,18,80,18,80,38,110,38,110,48,135,48,135,53,150,53,150,55,160,55
      dots[1]:
        - [3]: 160,55,3
      labels[4]{x,y,text}:
        16,15,"1,000円"
        132,62,"12,500円"
        20,-8,12月21日
        148,-8,いま
    - kind: toast
      text: ほかの人が高い額を入れました。今の1位はあなたではありません
      icon: ⚠
      tone: danger
    - kind: cells
      rows[1]:
        - [3]: "13,000","13,500","14,000"
      header: false
      chosen[1]: "13,000"
      off: []
      tones: []
      look: keys
    - kind: text
      text: 500円きざみ。終了5分前からの入札で5分延びます
      look: muted
    - kind: toggle
      text: 上限まで自動で入札する
      on: true
    - kind: buttons
      items[2]{label,tone,mark}:
        自動で競る,neutral,""
        入札の確認へ,accent,cursor
    - kind: table
      rows[4]:
        - [3]: 時刻,入札した人,額
        - [3]: "21:54",a＊＊＊3,"12,500円"
        - [3]: "21:41",あなた,"12,000円"
        - [3]: "20:18",a＊＊＊3,"11,000円"
~~~
---
**👆 オークションの入札**

動くところ: タブで切り替える・開け閉めする・確認を開く

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: 🔨 オークションの入札
    blocks[5]:
      - type: breadcrumb
        items[3]{label,href}:
          カメラ,"#"
          フィルムカメラ,"#"
          二眼レフ（動作品）,""
      - type: stats
        items[4]:
          - [2]: 現在の価格,"¥12,500"
          - [2]: 入札,14件
          - [2]: 残り,2時間08分
          - [2]: ウォッチ,37人
      - type: notice
        tone: warn
        title: ⏰ 自動延長
        text: 終了5分前に入札があると、終了が5分延びます。
      - type: tabs
        tabs[3]:
          - label: 🧾 入札の履歴
            blocks[1]:
              - type: table
                caption: 新しい順
                headers[3]: 入札者,金額,時刻
                rows[3]:
                  - [3]: a***3,"¥12,500","20:41"
                  - [3]: k***7,"¥12,000","20:15"
                  - [3]: a***3,"¥11,500","19:58"
          - label: 📦 商品の説明
            blocks[1]:
              - type: kv
                rows[3]:
                  - [2]: 状態,動作を確認済み
                  - [2]: 付属品,革ケース・ストラップ
                  - [2]: 発送,落札者負担（60サイズ）
          - label: ❓ 入札のきまり
            blocks[1]:
              - type: accordion
                one: true
                items[3]{text,note,open}:
                  入札のきざみは？,¥500 ごとです。現在の価格より ¥500 以上高い額で入札できます。,true
                  自動入札とは？,上限額を決めておくと、ほかの入札に合わせて最小の額で入札し直します。,
                  取り消せますか？,入札の取り消しはできません。金額を確かめてから入札してください。,
      - type: dialog
        label: 🔨 ¥13,000 で入札する
        title: 入札の確認
        note: ¥13,000 で入札します。入札の取り消しはできません。
~~~

---

**🎁 クーポンの一覧**

券を半分に割った形（左に大きな割引、右に条件）を積み、コードの入力と、レジで見せるバーコードを下に置く

~~~toon
ui-mock:
  title: クーポンの一覧
  chrome: phone
  window_title: クーポン（見本）
  parts[9]:
    - kind: tabs
      look: segments
      items[3]: 使える 3,使った 5,期限切れ 2
      selected: 1
    - kind: columns
      items[2]:
        - title: ""
          wide: false
          parts[2]:
            - kind: text
              text: 20%引
              look: display
            - kind: chip
              text: あと3日
              on: false
        - title: 冬物ぜんぶ
          wide: false
          parts[2]:
            - kind: text
              text: "5,000円以上・1回だけ"
              look: muted
            - kind: buttons
              items[1]{label,tone,mark}:
                使う,accent,cursor
    - kind: columns
      items[2]:
        - title: ""
          wide: false
          parts[2]:
            - kind: text
              text: 300円引
              look: display
            - kind: chip
              text: 1月15日まで
              on: false
        - title: 日用品
          wide: false
          parts[2]:
            - kind: text
              text: "2,000円以上・何度でも"
              look: muted
            - kind: buttons
              items[1]{label,tone,mark}:
                使う,neutral,""
    - kind: columns
      items[2]:
        - title: ""
          wide: false
          parts[2]:
            - kind: text
              text: 送料 0円
              look: display
            - kind: chip
              text: 誕生月のお礼
              on: false
        - title: 1月の注文に
          wide: false
          parts[2]:
            - kind: text
              text: 1月1日（金）から使えます
              look: muted
            - kind: chip
              text: まだ使えません
              on: false
    - kind: input
      text: クーポンのコード
      leading: 🎫
      trailing: →
    - kind: divider
      text: ✂ ─ ─ レジで見せる ─ ─ ✂
    - kind: barcode
      text: 見本 0000 1234 5678
      look: bar
    - kind: progress
      text: "画面を閉じるまで 0:42"
      value: 70
    - kind: text
      text: ほかの割引とは一緒に使えません（12月28日 時点）
      look: muted
~~~

---

**🧾 レシート**

細長い紙に品目・税率ごとの内訳・合計・お釣り、最後に読み取り線

~~~toon
ui-mock:
  title: レシート
  chrome: paper
  parts[8]:
    - kind: text
      text: スーパーあおば 青葉台店（見本）
      look: heading
    - kind: text
      text: "2026年12月28日（月）18:07　レジ3　担当 見本"
      look: muted
    - kind: pairs
      items[7]{label,value,look}:
        牛乳 1L ※,"218",
        食パン 6枚 ※,"148",
        たまご 10個 ※,"258",
        コロッケ 2個 ※,"198",
        └ 30%引,－59,muted
        台所用洗剤,"298",
        レジ袋 中,"5",
    - kind: pairs
      items[6]{label,value,look}:
        小計 7点,"1,066",
        "8%対象 763 の税","61",muted
        "10%対象 303 の税","30",muted
        合計,"¥1,157",total
        お預かり（現金）,"2,157",
        お釣り,"1,000",
    - kind: text
      text: ※は軽減税率 8% の品
      look: muted
    - kind: pairs
      items[2]{label,value}:
        今回のポイント,"10"
        合わせて,"342"
    - kind: barcode
      text: 見本 0003-1228
    - kind: text
      text: 返品は7日以内にこのレシートをお持ちください
      look: muted
~~~

---

**🏪 セルフレジ**

会計の段、重さが合わない知らせ、読み取った品と合計、バーコードの無い品の升目、支払い方法、店員を呼ぶボタン

~~~toon
ui-mock:
  title: セルフレジ
  chrome: panel
  theme: dark
  window_title: セルフレジ 2番（見本）
  parts[7]:
    - kind: stepper
      items[4]: 会員,読み取り,支払い,お持ち帰り
      selected: 2
    - kind: toast
      text: 重さが合いません。読み取った品を袋の台に置いてください
      icon: ⚖
      tone: danger
    - kind: columns
      items[2]:
        - title: 読み取った品
          wide: true
          parts[2]:
            - kind: pairs
              items[4]{label,value,look}:
                にんじん 3本,98円,""
                納豆 3個組,88円,""
                おにぎり 鮭 ×2,260円,""
                緑茶 600ml,108円,""
            - kind: chip
              text: ✕ 1つ取り消す
              on: false
        - title: 合計 5点
          wide: false
          parts[2]{kind,text,look}:
            text,554円,display
            text,税込,muted
    - kind: text
      text: バーコードの無い品はこちら
    - kind: cells
      rows[2]:
        - [4]: 🥬 野菜,🍎 果物,🥐 パン,🍤 惣菜
        - [4]: 袋 小 3円,袋 中 5円,袋 大 7円,袋は不要
      header: false
      chosen[1]: 袋は不要
      off: []
      tones: []
      look: keys
    - kind: radio
      items[4]: 現金,カード,電子マネー,コード払い
    - kind: buttons
      items[3]{label,tone,mark}:
        店員を呼ぶ,warning,""
        割引券,neutral,""
        お会計へ,accent,""
~~~
---
**👆 セルフレジ**

動くところ: 選ぶと数と合計が変わる・タブで切り替える・確認を開く・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 🛒 セルフレジ
    blocks[4]:
      - type: stepper
        label: お会計の流れ
        current: 1
        steps[3]{label,note}:
          読み取り,バーコードをかざす
          支払い,方法を選ぶ
          レシート,
      - type: tally
        label: 🛒 読み取った商品
        unit: 円
        note: 数を変えると合計が変わります。支払いは行われません
        items[5]{icon,text,note,value,most,count}:
          🍞,食パン 6枚切り,198円,198,9,1
          🥛,牛乳 1L,238円,238,9,2
          🍎,りんご,128円,128,9,3
          👜,レジ袋 大,5円,5,9,1
          🏷,まとめ買いの値引き,りんご3個,-30,,1
      - type: tabs
        look: segments
        tabs[3]:
          - label: 💴 現金
            blocks[1]{type,text}:
              text,紙幣と硬貨を投入口に入れてください。
          - label: 💳 カード
            blocks[1]{type,text}:
              text,カードを読み取り機に差してください。
          - label: 📱 コード払い
            blocks[1]{type,text}:
              text,スマホのコードを読み取り機にかざしてください。
      - type: dialog
        label: 🙋 店員を呼ぶ
        title: 店員を呼びました
        note: そのままお待ちください。年齢確認の商品もこちらで対応します。
~~~

---

**🔁 定期便の管理**

品ごとの残り量の横棒と、これから3か月の届く月の表。間隔の変更と1回休み

~~~toon
ui-mock:
  title: 定期便の管理
  chrome: window
  window_title: 定期便（見本）
  parts[9]:
    - kind: stats
      items[3]{label,value}:
        次のお届け,1月8日（金）
        変更の締め切り,1月5日（火）
        続けている月,14か月
    - kind: text
      text: 家に残っている量の目安
      look: heading
    - kind: bars
      items[3]{label,from,value,note,tone}:
        ☕ コーヒー豆,0,15,あと4日,danger
        🧼 洗濯洗剤,0,40,あと18日,warning
        🐈 猫の砂,0,80,あと40日,success
    - kind: toast
      icon: ☕
      tone: danger
      text: コーヒー豆は次のお届け（11日後）より先になくなりそうです
    - kind: cells
      look: grid
      header: true
      rows[4]:
        - [4]: 届く月,1月,2月,3月
        - [4]: コーヒー豆,届く,届く,届く
        - [4]: 洗濯洗剤,届く,なし,届く
        - [4]: 猫の砂,1回休み,届く,なし
      tones[2]{cell,tone}:
        届く,success
        1回休み,warning
    - kind: select
      text: コーヒー豆の間隔
      items[2]: 1か月ごと,1袋
    - kind: pairs
      items[4]{label,value,look}:
        コーヒー豆 1袋,"1,480円",
        洗濯洗剤 1本,"980円",
        定期便の割引 5%,－123円,
        1月のお支払い,"2,337円",total
    - kind: toggle
      text: 発送の3日前に知らせる
      on: true
    - kind: buttons
      items[3]{label,tone,mark}:
        やめる手続き,neutral,
        早めに届ける,accent,cursor
        変更を保存,neutral,
~~~

---

**↩ 返品の受付**

手続きの段、返す品、理由とひとこと、返す前のチェック、返し方、返金の内訳、受付所で見せる印

~~~toon
ui-mock:
  title: 返品の受付
  chrome: dialog
  window_title: 返品の受付（見本）
  parts[10]:
    - kind: stepper
      items[4]: 商品を選ぶ,理由,返送方法,確認
      selected: 2
    - kind: rows
      items[1]{text,icon,note}:
        軽い布のスニーカー 紺,👟,返品は1月4日まで
    - kind: select
      text: 理由
      items[1]: サイズが合わなかった
    - kind: field
      text: 少し小さく感じました
      label: くわしく（任意）
      invalid: false
    - kind: checklist
      items[3]{text,checked}:
        室内で試しただけ,true
        箱と値札がそろっている,true
        交換でなく返金を希望する,true
    - kind: radio
      items[3]: 店に持ち込む,集荷に来てもらう,近くの受付所
      selected: 3
    - kind: pairs
      items[3]{label,value,look}:
        商品の代金,"6,480円",""
        返送料（お客さま都合）,－800円,""
        戻る金額,"5,680円",total
    - kind: barcode
      text: 受付所で見せる印（見本）
      look: qr
    - kind: text
      text: 受け取りの確認から3〜5日で、支払いに使った方法へ戻ります
      look: muted
    - kind: buttons
      items[2]{label,tone,mark}:
        戻る,neutral,""
        返品を申し込む,accent,cursor
~~~

---

**📺 フードコートの呼び出し画面**

天井の画面を左右に割り、呼び出し中の番号を大きく、調理中を小さく

~~~toon
ui-mock:
  title: フードコートの呼び出し画面
  chrome: tv
  theme: dark
  parts[3]:
    - kind: columns
      items[2]:
        - title: 🔔 お渡しできます
          wide: true
          parts[2]:
            - kind: text
              text: 147番
              look: display
            - kind: cells
              look: keys
              rows[2]:
                - [3]: 139,142,143
                - [3]: 145,146,147
              chosen[1]: "147"
              tones[1]{cell,tone}:
                "139",warning
        - title: 🍳 調理中
          parts[2]:
            - kind: cells
              rows[3]:
                - [2]: 144,148
                - [2]: 149,150
                - [2]: 151,152
            - kind: text
              text: いまの待ち 約12分
              look: muted
    - kind: toast
      icon: 📣
      tone: warning
      text: 139番のお客さま、カレーの窓口までお越しください
    - kind: text
      text: 食器は返却口へ ・ 給水機は柱の裏 ・ ラストオーダー 20:30（見本）
      look: muted
~~~

---

**⭐ お店の口コミ**

平均の大きな数字、星ごとの件数の横棒、下に口コミとお店の返事

~~~toon
ui-mock:
  title: お店の口コミ
  chrome: browser
  window_title: 灯台食堂（見本）／ 口コミ
  parts[6]:
    - kind: columns
      items[2]:
        - parts[3]:
            - kind: text
              text: "4.3"
              look: display
            - kind: rating
              value: 4
            - kind: text
              text: 108件の口コミ
              look: muted
        - wide: true
          parts[1]:
            - kind: bars
              items[5]{label,value,note,tone}:
                ★5,54,58件,success
                ★4,29,31件,success
                ★3,11,12件,warning
                ★2,4,4件,danger
                ★1,3,3件,danger
    - kind: tabs
      items[4]: 新しい順,高い順,低い順,写真つき
    - kind: card
      title: ★★★★☆ 刺身の定食が分厚い
      text: "土曜の12時すぎで30分待ち。駐車場は6台なので早めが安心"
      note: 見本 太郎 ・ 12月26日に来店 ・ 役に立った 12
    - kind: bubble
      side: right
      tone: info
      text: お店の返事：お待たせしました。11時の開店すぐが空いています
    - kind: card
      title: ★★☆☆☆ 味は良いけれど
      text: 混んでいて、頼んだ品が1つ来なかった
      note: 見本 花子 ・ 12月19日に来店 ・ 役に立った 3
    - kind: buttons
      items[2]{label,tone,mark}:
        写真を見る 64枚,neutral,
        口コミを書く,accent,
~~~

---

**🥐 ポイントカード**

スタンプの升目、ためる決まり、次の特典までの進み、ポイントの残り、最近の履歴、交換のボタン、下に行き先

~~~toon
ui-mock:
  title: ポイントカード
  chrome: phone
  theme: dark
  parts[10]:
    - kind: appbar
      title: つばめベーカリー
      leading: ☰
      avatar: 🐦
      actions[1]: 🔔
    - kind: cells
      rows[2]:
        - [5]: 印,印,印,印,印
        - [5]: 印,印,"8","9",10 🎁パン
      header: false
      chosen: []
      off: []
      tones[2]{cell,tone}:
        印,danger
        10 🎁パン,warning
    - kind: text
      text: スタンプ 7 / 10 ・ 会員 No. 0000-0000-0042
      look: muted
    - kind: text
      text: 500円のお買い上げで1個。水曜は2倍
      look: muted
    - kind: progress
      text: あと3個でパン1個プレゼント
      value: 70
    - kind: stats
      items[3]{label,value}:
        ポイント,"1,280"
        ランク,シルバー
        有効期限,3/31
    - kind: rows
      items[3]{text,icon,note}:
        お買い物 ¥860,＋,8pt
        スタンプ 1個,●,12/27
        クーポンと交換,－,300pt
    - kind: toast
      text: お誕生月はポイント3倍
      icon: 🎂
      tone: success
    - kind: buttons
      items[2]{label,tone,mark}:
        🎁 交換する,neutral,""
        ▦ カードを見せる,accent,cursor
    - kind: nav
      items[4]{label,icon}:
        ホーム,⌂
        カード,💳
        クーポン,🎫
        店舗,📍
      selected: 2
~~~
---
**👆 ポイントカード**

動くところ: 開け閉めする

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 💳 ポイントカード
    blocks[5]:
      - type: progress
        shape: waffle
        label: スタンプ
        value: 7
        maximum: 10
      - type: notice
        tone: info
        title: 🎁 あと3個
        text: スタンプが10個たまると、パンを1個プレゼントします。
      - type: stats
        items[3]:
          - [2]: ポイント,"1,280"
          - [2]: ランク,シルバー
          - [2]: 有効期限,3/31
      - type: list
        items[3]{icon,text,note}:
          ＋,お買い物 ¥860,8pt
          ●,スタンプ 1個,12/27
          －,クーポンと交換,300pt
      - type: accordion
        items[2]{text,note,open}:
          ポイントの有効期限は？,最後のお買い物から1年です。,
          ランクはいつ変わる？,毎月1日に、前の6か月のお買い物額で決まります。,
~~~
---
**📲 QRコード決済**

見せる・読み取るの切り替え、店員に見せるバーコードとコード、更新までの時間、残高、下にアプリの行き先。コードは絵で読み取れません

~~~toon
ui-mock:
  title: QRコード決済
  chrome: phone
  theme: light
  window_title: 支払い（見本）
  parts[9]:
    - kind: statusbar
      time: "18:32"
      icons[3]: 📶,🛜,🔋
    - kind: appbar
      title: 支払う
      leading: ‹
      actions[1]: ⚙
    - kind: tabs
      look: segments
      items[2]: 見せて払う,読み取って払う
      selected: 1
    - kind: barcode
      text: 見本 0000 0000 0000 0042
      look: bar
    - kind: barcode
      text: レジで見せる（見本）
      look: qr
    - kind: progress
      text: "コードの更新まで 0:48"
      value: 80
    - kind: stats
      items[2]{label,value}:
        残高,"¥3,420"
        今月のポイント,128pt
    - kind: buttons
      items[3]{label,tone,mark}:
        ＋ チャージ,accent,""
        ⇄ 送る,neutral,""
        🧾 履歴,neutral,""
    - kind: nav
      items[4]{label,icon}:
        ホーム,⌂
        支払う,▣
        クーポン,✂
        アカウント,◯
      selected: 2
~~~
---
**👆 QRコード決済**

動くところ: 選ぶと数と合計が変わる・タブで切り替える

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 📱 QRコード決済
    blocks[3]:
      - type: stats
        items[2]:
          - [2]: 残高,"¥3,420"
          - [2]: 今月のポイント,128pt
      - type: tabs
        look: segments
        tabs[2]:
          - label: 見せて払う
            blocks[1]:
              - type: notice
                tone: info
                title: ▦ コードは絵だけ
                text: コードは絵だけです。レジでは 48秒ごとに新しくなります。
          - label: 読み取って払う
            blocks[1]{type,text}:
              text,お店のコードをカメラで読み取り、金額を入れて店員に見せます。
      - type: tally
        label: ＋ チャージする額
        unit: 円
        look: cells
        columns: 4
        note: 押した額を足します。お金は動きません
        items[4]{icon,text,value,count}:
          💴,"1,000",1000,
          💴,"3,000",3000,1
          💴,"5,000",5000,
          💴,"10,000",10000,
~~~
---
**💳 支払い方法の選択**

支払い方法を 1 つ選ぶ並び、登録済みカードの要約、支払う金額

~~~toon
ui-mock:
  title: 支払い方法の選択
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ‹
      title: お支払い
    - kind: stepper
      selected: 3
      items[4]: カート,お届け先,お支払い,完了
    - kind: radio
      selected: 1
      items[5]: 💳 クレジットカード,▦ コード決済,🏪 コンビニ払い,📦 代金引換,🏦 銀行振込
    - kind: card
      title: 💳 •••• •••• •••• 0000
      text: 有効期限 00/00 ・ 名義 YAMADA
      note: 登録済み
      action: 変更
      tone: info
    - kind: select
      text: お支払い回数
      items[1]: 1回払い
    - kind: toggle
      text: "ポイントを使う（1,280pt）"
      on: false
    - kind: pairs
      items[3]{label,value,look}:
        商品と送料,"¥3,920",
        手数料,¥0,muted
        お支払い額,"¥3,920",total
    - kind: buttons
      items[1]{label,tone,mark}:
        🔒 注文を確定する,accent,cursor
~~~
---
**👆 支払い方法の選択**

動くところ: タブで切り替える・スイッチで出し分ける・確認を開く・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 💳 支払い方法の選択
    blocks[4]:
      - type: stepper
        label: ご注文の流れ
        current: 3
        steps[4]{label,note}:
          カート,
          お届け先,
          お支払い,方法を選ぶ
          完了,
      - type: tabs
        look: select
        tabs[5]:
          - label: 💳 クレジットカード
            blocks[1]:
              - type: kv
                rows[3]:
                  - [2]: カード,•••• 0000（登録済み）
                  - [2]: 手数料,¥0
                  - [2]: お支払い額,"¥3,920"
          - label: ▦ コード決済
            blocks[1]:
              - type: kv
                rows[3]:
                  - [2]: 手続き,確定のあとアプリが開きます
                  - [2]: 手数料,¥0
                  - [2]: お支払い額,"¥3,920"
          - label: 🏪 コンビニ払い
            blocks[1]:
              - type: kv
                rows[3]:
                  - [2]: 期限,ご注文から3日以内
                  - [2]: 手数料,¥220
                  - [2]: お支払い額,"¥4,140"
          - label: 📦 代金引換
            blocks[1]:
              - type: kv
                rows[3]:
                  - [2]: 手続き,受け取りのときに配達員へ
                  - [2]: 手数料,¥330
                  - [2]: お支払い額,"¥4,250"
          - label: 🏦 銀行振込
            blocks[1]:
              - type: kv
                rows[3]:
                  - [2]: 期限,ご注文から7日以内
                  - [2]: 手数料,お客さま負担
                  - [2]: お支払い額,"¥3,920"
      - type: switch
        label: "🪙 ポイントを使う（1,280pt）"
        blocks[1]{type,text}:
          text,"1,280pt を使い、お支払い額から ¥1,280 を引きます。"
        off[1]{type,text,muted}:
          text,ポイントは使いません。,true
      - type: dialog
        label: 🔒 注文を確定する
        title: 注文の確認
        note: 選んだ方法で注文を確定します。確定のあとは、注文履歴から変更できます。
~~~
---
**✍ レビュー投稿**

星の数、ひとことのタグ、感想の欄、写真の枠、ニックネームの切り替え

~~~toon
ui-mock:
  title: レビュー投稿
  chrome: dialog
  window_title: レビューを書く
  theme: light
  parts[9]:
    - kind: image
      art: ☕
      text: マグカップ 白
    - kind: rating
      value: 4
      text: よい
    - kind: chip
      text: 👍 使いやすい
    - kind: chip
      text: 🎨 色がきれい
    - kind: chip
      text: 📦 梱包がていねい
    - kind: field
      label: 感想
      text: 手になじむ形で、毎朝使っています。
      note: 17 / 500 文字
    - kind: gallery
      columns: 4
      items[2]{title,note,art,tone}:
        写真1,,🖼,neutral
        追加,あと4枚,＋,neutral
    - kind: toggle
      text: ニックネームで投稿する
      on: true
    - kind: buttons
      items[2]{label,tone,mark}:
        やめる,neutral,
        投稿する,accent,cursor
~~~
---
**👆 レビュー投稿**

動くところ: 札で絞り込む・スイッチで出し分ける・確認を開く

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: ⭐ レビュー投稿
    blocks[5]:
      - type: rating
        items[4]{label,value,note}:
          総合,4.5,128件
          使いやすさ,4.5,
          デザイン,5,
          値段,3.5,
      - type: filter
        label: みんなのレビュー
        tags[3]: 👍 使いやすい,🎨 色がきれい,📦 梱包がていねい
        items[4]{icon,text,tags,href}:
          ★5,毎朝使っています。手になじみます。,👍 使いやすい,
          ★5,写真より落ち着いた白でした。,🎨 色がきれい,
          ★4,箱も緩衝材もしっかりしていました。,📦 梱包がていねい,
          ★4,軽くて洗いやすく、色もよいです。,👍 使いやすい|🎨 色がきれい,
      - type: bubbles
        items[2]{who,text,side,reaction}:
          みかん,電子レンジは使えますか？,,
          ショップ,はい、電子レンジ・食洗機に対応しています。,right,👍
      - type: switch
        label: 🙈 ニックネームで投稿する
        blocks[1]{type,text}:
          text,「みかん」として表示されます。
        off[1]{type,text}:
          text,「購入者さん」として表示されます。
      - type: dialog
        label: ✍️ レビューを投稿する
        title: 投稿しました
        note: ありがとうございます。確認のあと、1〜2日で公開されます。
~~~
---
**💠 料金プランの比較**

月払いと年払いの切り替え、おすすめに印のある 3 つのプラン、機能の比較表

~~~toon
ui-mock:
  title: 料金プランの比較
  chrome: browser
  window_title: sora-hokan.example.com/plans
  theme: light
  parts[6]:
    - kind: text
      text: あなたに合うプランを選ぶ
      look: heading
    - kind: tabs
      look: segments
      selected: 2
      items[2]: 月払い,年払い（2か月分お得）
    - kind: columns
      items[3]:
        - title: 🌱 フリー
          parts[2]:
            - kind: text
              text: ¥0
              look: display
            - kind: text
              text: 5GB ・ 1人
              look: muted
        - title: ⭐ スタンダード
          parts[3]:
            - kind: text
              text: ¥400
              look: display
            - kind: text
              text: 月あたり ・ 200GB ・ 1人
              look: muted
            - kind: chip
              text: ⭐ いちばん選ばれています
        - title: 👪 ファミリー
          parts[2]:
            - kind: text
              text: ¥900
              look: display
            - kind: text
              text: 月あたり ・ 2TB ・ 6人まで
              look: muted
    - kind: table
      rows[5]:
        - [4]: 機能,フリー,スタンダード,ファミリー
        - [4]: 容量,5GB,200GB,2TB
        - [4]: 人数,1人,1人,6人まで
        - [4]: 自動バックアップ,－,✓,✓
        - [4]: 30日前に戻す,－,✓,✓
    - kind: accordion
      items[3]{text,open}:
        途中でプランを変えられますか？,true
        解約はいつでもできますか？,false
        支払い方法は？,false
    - kind: buttons
      items[2]{label,tone,mark}:
        まずは無料で,neutral,
        スタンダードにする,accent,cursor
~~~
---
**👆 料金プランの比較**

動くところ: タブで切り替える・開け閉めする

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: 💰 料金プランの比較
    blocks[4]:
      - type: tabs
        look: segments
        tabs[2]:
          - label: 月払い
            blocks[1]:
              - type: table
                caption: 月払いの料金
                headers[4]: 機能,🌱 フリー,⭐ スタンダード,👪 ファミリー
                rows[5]:
                  - [4]: 料金,¥0,¥480 / 月,"¥1,080 / 月"
                  - [4]: 容量,5GB,200GB,2TB
                  - [4]: 人数,1人,1人,6人まで
                  - [4]: 自動バックアップ,－,✓,✓
                  - [4]: 30日前に戻す,－,✓,✓
          - label: 年払い（2か月分お得）
            blocks[1]:
              - type: table
                caption: 年払いの料金（1か月あたり）
                headers[4]: 機能,🌱 フリー,⭐ スタンダード,👪 ファミリー
                rows[5]:
                  - [4]: 料金,¥0,¥400 / 月,¥900 / 月
                  - [4]: 容量,5GB,200GB,2TB
                  - [4]: 人数,1人,1人,6人まで
                  - [4]: 自動バックアップ,－,✓,✓
                  - [4]: 30日前に戻す,－,✓,✓
      - type: badges
        items[2]:
          - text: ⭐ いちばん選ばれています：スタンダード
            status: pass
          - 14日間は無料で試せます
      - type: accordion
        one: true
        items[3]{text,note,open}:
          途中でプランを変えられますか？,いつでも変えられます。差額は日割りで計算します。,true
          解約はいつでもできますか？,できます。次の更新日までは使えます。,
          支払い方法は？,クレジットカード・コード決済・コンビニ払いに対応しています。,
      - type: links
        look: buttons
        items[2]{label,href}:
          🌱 まずは無料で,"#"
          ⭐ スタンダードにする,"#"
~~~
---
**⚖ 商品の比較**

写真、仕様の表、評価、ちがいだけを見る切り替え、かごに入れるボタン

~~~toon
ui-mock:
  title: 商品の比較
  chrome: browser
  window_title: shop.example.com/compare
  theme: light
  parts[8]:
    - kind: breadcrumb
      items[3]: 家電,掃除機,比較（3点）
    - kind: gallery
      columns: 3
      items[3]{title,note,art,tone}:
        かるがる S,"¥19,800",🧹,neutral
        しずか M,"¥27,800",🧹,accent
        ぱわふる L,"¥39,800",🧹,neutral
    - kind: toggle
      text: ちがう項目だけ見る
      on: false
    - kind: table
      rows[6]:
        - [4]: 項目,かるがる S,しずか M,ぱわふる L
        - [4]: 重さ,1.1kg,1.6kg,2.4kg
        - [4]: 連続運転,20分,40分,60分
        - [4]: 音の大きさ,68dB,54dB,70dB
        - [4]: 充電,3時間,3時間,4時間
        - [4]: 保証,1年,1年,3年
    - kind: rating
      value: 4
      text: しずか M（212件）
    - kind: chip
      text: ✕ かるがる S
    - kind: chip
      text: ＋ 商品を追加
    - kind: buttons
      items[3]{label,tone,mark}:
        🛒 S,neutral,
        🛒 M,accent,cursor
        🛒 L,neutral,
~~~
---
**👆 商品の比較**

動くところ: スイッチで出し分ける

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: ⚖️ 商品の比較
    blocks[4]:
      - type: breadcrumb
        items[3]{label,href}:
          家電,"#"
          掃除機,"#"
          比較（3点）,""
      - type: switch
        label: 🔍 ちがう項目だけ見る
        blocks[1]:
          - type: table
            caption: ちがう項目（4）
            headers[4]: 項目,かるがる S,しずか M,ぱわふる L
            rows[4]:
              - [4]: 価格,"¥19,800","¥27,800","¥39,800"
              - [4]: 重さ,1.1kg,1.6kg,2.4kg
              - [4]: 連続運転,20分,40分,60分
              - [4]: 音の大きさ,68dB,54dB,70dB
        off[1]:
          - type: table
            caption: すべての項目（7）
            headers[4]: 項目,かるがる S,しずか M,ぱわふる L
            rows[7]:
              - [4]: 価格,"¥19,800","¥27,800","¥39,800"
              - [4]: 重さ,1.1kg,1.6kg,2.4kg
              - [4]: 連続運転,20分,40分,60分
              - [4]: 音の大きさ,68dB,54dB,70dB
              - [4]: 方式,コードレス,コードレス,コードレス
              - [4]: ごみ捨て,ワンタッチ,ワンタッチ,ワンタッチ
              - [4]: 色,白,白,白
      - type: rating
        items[3]{label,value,note}:
          かるがる S,4,96件
          しずか M,4.5,212件
          ぱわふる L,4,58件
      - type: links
        look: buttons
        items[3]{label,href}:
          🛒 かるがる S,"#"
          🛒 しずか M,"#"
          🛒 ぱわふる L,"#"
~~~
---
**💝 ほしい物リスト**

並び順、値下がりと在庫つきの品の並び、共有の切り替え、かごへ移す操作

~~~toon
ui-mock:
  title: ほしい物リスト
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ‹
      title: ほしい物 6点
      actions[2]: ↗,⋯
    - kind: select
      items[2]: 追加が新しい順,すべての状態
    - kind: chip
      text: ↓ 値下げ 2
    - kind: chip
      text: ⚠ 在庫わずか 1
    - kind: gallery
      columns: 2
      items[4]{title,note,art,tone}:
        ランタン,"¥3,200 ↓12%",🏮,success
        ひざ掛け,"¥2,480",🧣,neutral
        保温ボトル,残り2点,🍶,warning
        折りたたみ椅子,売り切れ,🪑,danger
    - kind: toggle
      text: 家族とリストを共有
      on: true
    - kind: toast
      icon: ↓
      tone: success
      text: ランタンが ¥440 値下がりしました
    - kind: buttons
      items[2]{label,tone,mark}:
        ✓ 選ぶ,neutral,
        🛒 すべてカートへ,accent,
~~~
---
**👆 ほしい物リスト**

動くところ: 札で絞り込む・スイッチで出し分ける・メニューを開く

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🎁 ほしい物リスト
    blocks[4]:
      - type: notice
        tone: info
        title: ↓ 値下がり
        text: ランタンが ¥440 値下がりしました。
      - type: filter
        label: ほしい物（6点）
        tags[4]: ↓ 値下げ,⚠ 在庫わずか,✕ 売り切れ,🛒 買える
        items[6]{icon,text,tags,href}:
          🏮,"ランタン ¥3,200（12% 引き）",↓ 値下げ|🛒 買える,
          🧣,"ひざ掛け ¥2,480",🛒 買える,
          🍶,"保温ボトル ¥2,900（残り2点）",⚠ 在庫わずか|🛒 買える,
          🪑,"折りたたみ椅子 ¥4,600",✕ 売り切れ,
          🧤,"手ぶくろ ¥1,500（20% 引き）",↓ 値下げ|🛒 買える,
          📚,"木のブックエンド ¥1,800",🛒 買える,
      - type: switch
        label: 👪 家族とリストを共有
        blocks[1]{type,text}:
          text,家族3人がこのリストを見られます。買った物には ✓ が付きます。
        off[1]{type,text,muted}:
          text,このリストは自分だけが見られます。,true
      - type: menu
        label: ⋯ リストの操作
        items[3]{icon,text,note,href}:
          🛒,すべてカートへ,買える5点,"#"
          ↗,リストを送る,リンクを作る,"#"
          🗂,別のリストへ移す,誕生日・引っ越し,"#"
~~~
---
**🔔 再入荷のお知らせ登録**

売り切れの品に、サイズと色、メールの欄、知らせ方を選んで登録する

~~~toon
ui-mock:
  title: 再入荷のお知らせ登録
  chrome: dialog
  window_title: 再入荷をお知らせ
  theme: light
  parts[8]:
    - kind: image
      art: 🪑
      text: 折りたたみ椅子
    - kind: toast
      icon: ✕
      tone: danger
      text: ただいま売り切れです
    - kind: cells
      look: grid
      header: true
      rows[3]:
        - [4]: 色＼サイズ,S,M,L
        - [4]: 🟢 グリーン,○,売切,残2
        - [4]: 🟤 ブラウン,無,○,○
      chosen[1]: 売切
      off[1]: 無
      tones[2]{cell,tone}:
        売切,danger
        残2,warning
    - kind: radio
      selected: 1
      items[2]: ✉ メールで知らせる,🔔 アプリの通知で知らせる
    - kind: field
      label: メールアドレス
      text: taro@example
      note: メールアドレスの形を確かめてください
      invalid: true
    - kind: checklist
      items[2]{text,checked}:
        値下げのときも知らせる,true
        似た商品のおすすめも受け取る,false
    - kind: text
      text: 入荷から24時間は取り置きされません。お知らせは1回だけ届きます。
      look: muted
    - kind: buttons
      items[2]{label,tone,mark}:
        閉じる,neutral,
        登録する,accent,cursor
~~~
---
**👆 再入荷のお知らせ登録**

動くところ: タブで切り替える・印を付ける・確認を開く

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 🔔 再入荷のお知らせ登録
    blocks[4]:
      - type: notice
        tone: block
        title: ✕ 売り切れ
        text: 折りたたみ椅子（グリーン・M）は、ただいま売り切れです。
      - type: tabs
        look: select
        tabs[2]:
          - label: ✉ メールで知らせる
            blocks[1]{type,text}:
              text,登録のメールアドレスへ、入荷したら1回だけ送ります。
          - label: 🔔 アプリの通知で知らせる
            blocks[1]{type,text}:
              text,通知をオンにした端末へ、入荷したらすぐに届きます。
      - type: checklist
        title: いっしょに受け取る
        items[2]{text,checked,note}:
          値下げのときも知らせる,true,
          似た商品のおすすめも受け取る,,週に1回まで
      - type: dialog
        label: 🔔 登録する
        title: 登録しました
        note: 入荷したらお知らせします。入荷から24時間は取り置きされません。
~~~
---
**🏬 近くの店舗検索**

郵便番号で探す、サービスのチップ、ピンの地図、近い順の店と営業時間

~~~toon
ui-mock:
  title: 近くの店舗検索
  chrome: phone
  theme: light
  parts[9]:
    - kind: appbar
      leading: ‹
      title: 店舗をさがす
      actions[1]: ◎
    - kind: input
      leading: 📍
      text: 000-0000 または 町の名前
      trailing: 🔍
    - kind: chip
      text: 🟢 営業中
    - kind: chip
      text: 🅿 駐車場
    - kind: chip
      text: 📦 店舗受け取り
    - kind: image
      lines[6]:
        - [4]: 0,25,160,25
        - [4]: 0,60,160,60
        - [4]: 45,0,45,80
        - [4]: 115,0,115,80
        - [10]: 60,32,105,32,105,53,60,53,60,32
        - [8]: 0,78,50,72,110,76,160,70
      dots[5]:
        - [3]: 30,42,5
        - [3]: 45,25,3
        - [3]: 22,60,3
        - [3]: 115,60,3
        - [3]: 140,25,3
      labels[7]{x,y,text}:
        30,33,◎ 現在地
        56,18,① 250m
        22,68,② 480m
        126,52,③ 620m
        146,17,④ 900m
        82,43,公園
        82,84,～ 川 ～
      text: 現在地から 1km
    - kind: tabs
      look: segments
      selected: 1
      items[2]: 近い順,営業時間が長い順
    - kind: rows
      items[4]{text,icon,note}:
        ① みなと通り店,🟢,250m
        ② 川ぞい店,🟢,480m
        ③ 公園前店,🔴,"620m 9:00〜"
        ④ 駅南店,🟢,900m
    - kind: buttons
      items[2]{label,tone,mark}:
        📞 電話,neutral,
        🧭 道順,accent,cursor
~~~
---
**👆 近くの店舗検索**

動くところ: 札で絞り込む・開け閉めする

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 📍 近くの店舗検索
    blocks[2]:
      - type: filter
        label: 現在地から 1km の店舗
        tags[3]: 🟢 営業中,🅿 駐車場,📦 店舗受け取り
        items[4]{icon,text,tags,href}:
          ①,"みなと通り店 250m（〜21:00）",🟢 営業中|📦 店舗受け取り,
          ②,"川ぞい店 480m（〜20:00）",🟢 営業中|🅿 駐車場,
          ③,"公園前店 620m（あす 9:00〜）",🅿 駐車場|📦 店舗受け取り,
          ④,"駅南店 900m（〜23:00）",🟢 営業中,
      - type: accordion
        one: true
        items[3]{text,note,open}:
          ① みなと通り店,"9:00〜21:00 ・ 000-0000-0000 ・ 店舗受け取りは当日 15:00 までの注文",true
          ② 川ぞい店,"10:00〜20:00 ・ 駐車場 12台 ・ 毎週水曜はお休み",
          ④ 駅南店,"7:00〜23:00 ・ 改札から歩いて2分",
~~~
:::
::::

## 🚃 移動・旅・荷物

- 👆 車内の指定席えらび・旅のしおり（晴れと雨）・荷造りのチェック・駅の券売機・デジタル搭乗券・配車の手配・駐車場の空き状況・レンタカーの車種選び・バスの接近表示
- 🖼 宿の検索結果・宿の料金カレンダー・航空券の検索結果・機内の座席選び・搭乗券・旅程表・カーシェアの空き時間・駐車場の満空表示・駅の発車案内・運行情報・車内の停車駅案内・バス停の接近表示・路線図・タクシー配車・カーナビ・荷物の追跡・宅配ロッカー・不在連絡票・駅の券売機・乗車券・シェアサイクルを借りる・EV 充電スポット・デジタル搭乗券・配車の手配・駐車場の空き状況・レンタカーの車種選び・バスの接近表示・端末を探す地図と浮かぶ操作

::::details 🚃 移動・旅・荷物（絵 28・動く版 9）
:::samples 🚃 移動・旅・荷物（絵 28・動く版 9）
**👆 車内の指定席えらび**

席を押すと、選んだ席の数と運賃・料金の合計が変わる

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: しらなみ7号　3号車（見本）
    note: みなと 09:12 発 → みさき 11:40 着
    blocks[2]:
      - type: badges
        items[3]: ⬆ 進む向き,A・D が窓ぎわ,B・C が通路ぎわ
      - type: tally
        label: 💺 3号車の席
        look: cells
        columns: 5
        unit: 円
        note: 1〜2番は前が広い席で 4410円、3〜6番は 3890円（乗車券と特急券の合計）。× は予約ずみ
        items[30]{text,note,value,count,off}:
          1A,広い,4410,,true
          1B,広い,4410,,true
          "","","","",""
          1C,広い,4410,,
          1D,広い,4410,,true
          2A,広い,4410,,
          2B,広い,4410,,
          "","","","",""
          2C,広い,4410,,
          2D,広い,4410,,
          3A,,3890,,true
          3B,,3890,,
          "","","","",""
          3C,,3890,,true
          3D,,3890,,true
          4A,,3890,,
          4B,,3890,,
          "","","","",""
          4C,,3890,,
          4D,,3890,,true
          5A,,3890,1,
          5B,,3890,1,
          "","","","",""
          5C,,3890,,
          5D,,3890,,
          6A,,3890,,true
          6B,,3890,,true
          "","","","",""
          6C,,3890,,
          6D,,3890,,
~~~

---

**👆 旅のしおり（晴れと雨）**

日にちの札で1日目・2日目・割り勘を切り替え、☔ をオンにすると雨の日の予定に変わる

~~~toon
blocks[1]:
  - type: tabs
    id: trip-days
    tabs[3]:
      - label: 1日目 3/20（土）
        blocks[1]:
          - type: switch
            id: rain-1
            label: ☔ 雨の日の予定
            on: false
            blocks[1]:
              - type: stepper
                look: timeline
                label: 1日目・雨
                steps[5]{time,label,note}:
                  "09:12",🚄 みなと駅を出発,特急 しらなみ7号・3号車
                  "11:40",🧳 みさき駅に到着,荷物は駅のロッカーへ
                  "12:00",🍜 昼ごはん,駅の中のそば屋
                  "13:00",🐟 水族館,駅からバス8分・屋内だけで2時間
                  "15:30",🏨 宿に入る,夕食は 18:30 から
            off[1]:
              - type: stepper
                look: timeline
                label: 1日目・晴れ
                steps[5]{time,label,note}:
                  "09:12",🚄 みなと駅を出発,特急 しらなみ7号・3号車
                  "11:40",🧳 みさき駅に到着,荷物は駅のロッカーへ
                  "12:00",🍜 昼ごはん,海の見えるそば屋
                  "13:30",🥾 灯台まで散歩,片道25分・歩きやすい靴で
                  "15:30",🏨 宿に入る,夕食は 18:30 から
      - label: 2日目 3/21（日）
        blocks[1]:
          - type: switch
            id: rain-2
            label: ☔ 雨の日の予定
            on: false
            blocks[1]:
              - type: stepper
                look: timeline
                label: 2日目・雨
                steps[4]{time,label,note}:
                  "08:30",🍚 朝ごはん,1階の広間・ゆっくりめに
                  "10:30",🏺 絵付け体験,宿のとなり・約1時間半
                  "13:05",🚄 みさき駅を出発,特急 しらなみ12号
                  "15:33",👋 みなと駅で解散,
            off[1]:
              - type: stepper
                look: timeline
                label: 2日目・晴れ
                steps[4]{time,label,note}:
                  "07:30",🍚 朝ごはん,1階の広間
                  "10:20",🍊 朝市でおみやげ,干物・みかん
                  "13:05",🚄 みさき駅を出発,特急 しらなみ12号
                  "15:33",👋 みなと駅で解散,
      - label: 💴 割り勘
        blocks[2]:
          - type: table
            headers[3]: なにに,4人分,1人分
            rows[4]:
              - [3]: 交通,"31,120円","7,780円"
              - [3]: 宿（2食つき）,"64,000円","16,000円"
              - [3]: 食事ほか,"16,880円","4,220円"
              - [3]: 合計,"112,000円","28,000円"
          - type: notice
            tone: info
            title: 集めかた
            text: 宿の分は前の週に、残りは帰りの電車で集める
~~~

---

**👆 荷造りのチェック**

入れたものに印を付けると数が進み、行き先に合うスイッチをオンにすると足りない持ち物の欄が出る

~~~toon
blocks[4]:
  - type: accordion
    id: packing
    items[3]:
      - text: 👕 着るもの
        note: 1泊2日
        open: true
        blocks[1]:
          - type: checklist
            title: 着るもの
            items[5]{text,checked,note}:
              着がえ 1日分,true,
              くつ下 2足,true,1足は予備
              ねまき,,宿にあれば要らない
              薄い上着,,電車の中は冷える
              折りたたみ傘,,
      - text: 🪥 洗面とくらし
        blocks[1]:
          - type: checklist
            title: 洗面とくらし
            items[4]{text,checked,note}:
              歯みがきセット,,宿にあれば要らない
              ハンカチ・ティッシュ,,
              エコバッグ,,朝市のおみやげ用
              ごみ袋 2枚,,ぬれた物入れにも
      - text: 🔌 出発の朝に入れる
        note: 忘れやすい
        blocks[1]:
          - type: checklist
            title: 出発の朝に入れる
            items[5]{text,checked,note}:
              スマホの充電器,,前の晩に使うので最後
              きっぷ,,上着のポケットへ
              財布・家のかぎ,,
              めがね・コンタクト,,
              飲みもの,,
  - type: switch
    id: pack-sea
    label: 🏖️ 海で遊ぶ
    on: false
    blocks[1]:
      - type: checklist
        title: 海で遊ぶとき
        items[4]{text,note}:
          水着・ラッシュガード,
          大きめのタオル,1人1枚
          サンダル,
          日焼け止め,
  - type: switch
    id: pack-kids
    label: 🧒 小さい子と行く
    on: false
    blocks[1]:
      - type: checklist
        title: 小さい子と行くとき
        items[4]{text,note}:
          着がえをもう1組,すぐ出せる所に
          おやつと水筒,
          絵本かシール帳,電車で2時間半ある
          ウェットティッシュ,
  - type: notice
    tone: info
    title: 出かける前に
    text: 窓・ガス・エアコンを見てから、かぎをかける
~~~

---

**🏨 宿の検索結果**

行き先と日程の欄、選んでいる条件のチップ、しぼり込みと宿のカードの2列

~~~toon
ui-mock:
  title: 宿の検索結果
  chrome: browser
  window_title: みさき温泉の宿（見本）
  parts[4]:
    - kind: input
      text: みさき温泉・3/19（金）から2泊・大人2人
      leading: 🔍
    - kind: chip
      text: ♨ 温泉
      on: false
    - kind: chip
      text: 🍳 朝食付き
      on: false
    - kind: columns
      items[2]:
        - title: しぼり込み
          wide: false
          parts[3]:
            - kind: checklist
              items[4]{text,checked}:
                朝食つき,true
                駅から徒歩10分以内,true
                露天風呂,false
                ペット可,false
            - kind: slider
              text: 1泊の上限（千円）
              value: 20
            - kind: chip
              text: ↺ 条件を消す
              on: false
        - title: 14件中 1〜3件
          wide: true
          parts[5]:
            - kind: tabs
              look: segments
              items[3]: 安い順,評価順,駅に近い順
              selected: 1
            - kind: card
              text: ★★★☆☆ 3.4　朝食つき・駅から9分
              title: 民宿 なぎさ
              action: "1泊 9,800 円"
              tone: neutral
            - kind: card
              text: ★★★★☆ 4.2　朝食つき・駅から6分
              note: この料金はあと1室
              title: 見本の宿 しおさい
              action: "1泊 16,300 円"
              tone: warning
            - kind: card
              text: ★★★★☆ 4.0　2食つき・駅から3分
              title: みさきグランド見本館
              action: "1泊 18,600 円"
              tone: neutral
            - kind: pagination
              count: 5
              selected: 1
~~~

---

**🗓 宿の料金カレンダー**
日付と料金を1つのますに入れた暦と、選んだ2泊の合計。

~~~toon
ui-mock:
  title: 宿の料金カレンダー
  chrome: browser
  window_title: 見本の宿 しおさい・3月の空室
  parts[4]:
    - kind: select
      items[2]: 大人2人・1室,2泊
    - kind: cells
      header: true
      look: grid
      rows[6]:
        - [7]: 日,月,火,水,木,金,土
        - [7]: "","1 9.8","2 9.8","3 休館","4 9.8","5 12.8","6 16.8"
        - [7]: "7 10.8","8 9.8","9 9.8","10 休館","11 9.8","12 12.8","13 満室"
        - [7]: "14 10.8","15 9.8","16 9.8","17 休館","18 9.8","19 12.8","20 19.8"
        - [7]: "21 満室","22 10.8","23 9.8","24 休館","25 9.8","26 12.8","27 16.8"
        - [7]: "28 10.8","29 9.8","30 9.8","31 休館","","",""
      chosen[2]: "19 12.8","20 19.8"
      off[7]: "3 休館","10 休館","17 休館","24 休館","31 休館","13 満室","21 満室"
      tones[5]{cell,tone}:
        日,danger
        土,info
        "6 16.8",warning
        "20 19.8",warning
        "27 16.8",warning
    - kind: text
      look: muted
      text: 日にちの次は1室1泊の料金（千円）。色の付いたますは高い日
    - kind: pairs
      items[4]{label,value,look}:
        3/19（金）,"12,800 円",
        3/20（土）,"19,800 円",
        入湯税 150円×2人×2泊,"600 円",muted
        2泊の合計,"33,200 円",total
~~~

---

**✈️ 航空券の検索結果**
1日の時間軸に便を横棒で並べ、長さで所要時間、右に値段。

~~~toon
ui-mock:
  title: 航空券の検索結果
  chrome: browser
  window_title: みなと → 青葉台・片道（見本）
  parts[5]:
    - kind: tabs
      items[4]: 3/18 木,3/19 金,3/20 土,3/21 日
      selected: 2
    - kind: text
      look: muted
      text: 棒の左端が 6時、右端が 22時。色ちがいは乗り継ぎ便
    - kind: bars
      items[5]{label,from,value,note,tone}:
        "07:00 なみ101",6,9,"12,800 円",info
        "09:30 なみ105",22,9,"15,300 円",info
        "10:15 かぜ212",27,28,"9,900 円",warning
        "15:20 なみ115",58,9,"14,200 円",info
        "19:00 なみ121",81,10,"11,500 円",info
    - kind: card
      title: いちばん安い　かぜ212便
      text: "10:15 → 14:45（4時間30分・乗り継ぎ1回）"
      note: 預ける荷物は別料金
      action: "9,900 円で選ぶ"
      tone: warning
    - kind: toggle
      text: 直行便だけ見る
      on: false
~~~

---

**💺 機内の座席選び**
通路をはさんだ3席＋3席のます目を、非常口の線で前後に分ける。

~~~toon
ui-mock:
  title: 機内の座席選び
  chrome: phone
  window_title: なみ115便 座席（見本）
  parts[7]:
    - kind: text
      look: muted
      text: ▲ 機首　　□ 空席　線で消した席は予約ずみ
    - kind: cells
      header: true
      rows[4]:
        - [7]: A,B,C,"",D,E,F
        - [7]: 9A,9B,9C,"",9D,9E,9F
        - [7]: 10A,10B,10C,"",10D,10E,10F
        - [7]: 11A,11B,11C,"",11D,11E,11F
      off[9]: 9A,9C,9D,9F,10A,10B,10F,11C,11D
    - kind: divider
      text: ◀ 非常口・足元が広い ▶
    - kind: cells
      rows[3]:
        - [7]: 12A,12B,12C,"",12D,12E,12F
        - [7]: 14A,14B,14C,"",14D,14E,14F
        - [7]: 15A,15B,15C,"",15D,15E,15F
      chosen[2]: 12E,12F
      off[7]: 12A,12B,14A,14D,15A,15E,15F
      tones[4]{cell,tone}:
        12C,warning
        12D,warning
        12E,warning
        12F,warning
    - kind: text
      look: muted
      text: 色の付いた12列目は足元が広い席（＋1,500円）。13列目はありません
    - kind: pairs
      items[3]{label,value,look}:
        "運賃 14,200円×2","28,400 円",
        "足元が広い席 1,500円×2","3,000 円",
        合計,"31,400 円",total
    - kind: buttons
      items[2]{label,tone}:
        おまかせ,neutral
        12E・12F にする,accent
~~~

---

**🎫 搭乗券**
切り取り線で本券と控えに分かれた紙の券。

~~~toon
ui-mock:
  title: 搭乗券（見本）
  chrome: paper
  parts[8]:
    - kind: text
      look: muted
      text: 搭乗券 BOARDING PASS（見本）
    - kind: text
      look: display
      text: みなと✈青葉台
    - kind: cells
      look: grid
      header: true
      rows[2]:
        - [4]: 便名,搭乗口,座席,組
        - [4]: なみ115,7,12E,2
    - kind: pairs
      items[4]{label,value}:
        おなまえ,見本 花子 様
        搭乗開始,"14:50"
        搭乗口の締切,"15:10"
        出発,3/19（金）15:20
    - kind: barcode
      look: qr
      text: 搭乗口でかざす（見本）
    - kind: divider
      text: ✂ きりとり
    - kind: text
      text: 控え　なみ115便　3/19　12E
    - kind: text
      look: muted
      text: 見本 花子 様・手荷物 1個
~~~

---

**🧳 旅程表**
1日目と2日目の時間の流れを左右に並べた旅のしおり。

~~~toon
ui-mock:
  title: 旅程表
  chrome: window
  window_title: みさき温泉 1泊2日
  parts[3]:
    - kind: columns
      items[2]:
        - title: 1日目 3/20（土）
          parts[1]:
            - kind: timeline
              items[5]{time,text,note}:
                "09:12",みなと駅を出発,特急 しらなみ7号・3号車
                "11:40",みさき駅に到着,荷物は駅のロッカーへ
                "12:00",昼ごはん,そば（予約なし）
                "13:30",灯台まで散歩,片道25分・雨なら水族館
                "15:30",宿に入る,夕食は 18:30 から
        - title: 2日目 3/21（日）
          parts[1]:
            - kind: timeline
              items[5]{time,text,note}:
                "07:30",朝ごはん,1階の広間
                "10:00",宿を出る,精算は前の夜に
                "10:20",朝市でおみやげ,干物・みかん
                "13:05",みさき駅を出発,特急 しらなみ12号
                "15:33",みなと駅で解散,
    - kind: divider
      text: 4人で割り勘
    - kind: stats
      items[4]{label,value}:
        交通,"31,120円"
        宿,"64,000円"
        食事ほか,"16,880円"
        1人あたり,"28,000円"
~~~

---

**🚗 カーシェアの空き時間**
車×1時間ごとの空き表で、使う3時間を選ぶ。

~~~toon
ui-mock:
  title: カーシェアの空き時間
  chrome: phone
  window_title: 青葉台駅前（見本）
  parts[7]:
    - kind: select
      text: 使う日
      items[1]: 3/21（日）
    - kind: cells
      header: true
      rows[5]:
        - [10]: 時,9,10,11,12,13,14,15,16,17
        - [10]: 軽,済,済,済,○,○,済,済,済,○
        - [10]: 小型,○,済,済,○,○,○,○,○,○
        - [10]: 広い,済,済,済,済,済,済,○,○,済
        - [10]: 電気,○,○,済,済,○,○,済,済,済
      chosen[3]: r3c6,r3c7,r3c8
      off[1]: 済
      tones[1]{cell,tone}:
        ○,success
    - kind: text
      look: muted
      text: ○ 空き　済 予約ずみ　太枠 選んだ時間
    - kind: text
      text: 🚙 小型　13:00〜16:00（3時間）
    - kind: pairs
      items[3]{label,value,look}:
        "時間 880円×3","2,640 円",
        距離 18円×20km の予定,"360 円",
        見込み,"3,000 円",total
    - kind: text
      look: muted
      text: 給油カードは運転席の日よけの裏（見本）
    - kind: fab
      icon: 🔑
      label: 予約する
      tone: accent
~~~

---

**🅿️ 駐車場の満空表示**
入口の大きな電光板。階ごとに「満」「空」と残り台数。

~~~toon
ui-mock:
  title: 駐車場の満空表示
  chrome: tv
  theme: dark
  parts[4]:
    - kind: text
      look: heading
      text: P 青葉台中央パーキング（見本）
    - kind: columns
      items[3]:
        - title: 1階
          parts[3]:
            - kind: cells
              look: keys
              rows[1]:
                - [1]: 満
              tones[1]{cell,tone}:
                満,danger
            - kind: text
              look: display
              text: 残り 0
            - kind: progress
              text: 60 / 60台
              value: 100
        - title: 2階
          parts[3]:
            - kind: cells
              look: keys
              rows[1]:
                - [1]: 空
              tones[1]{cell,tone}:
                空,success
            - kind: text
              look: display
              text: 残り 12
            - kind: progress
              text: 48 / 60台
              value: 80
        - title: 屋上
          parts[3]:
            - kind: cells
              look: keys
              rows[1]:
                - [1]: 空
              tones[1]{cell,tone}:
                空,success
            - kind: text
              look: display
              text: 残り 45
            - kind: progress
              text: 15 / 60台
              value: 25
    - kind: toast
      icon: ⚠
      tone: warning
      text: 高さ 2.1m まで・1階は満車のため2階へ
    - kind: text
      look: muted
      text: "30分 200円　当日24時まで最大 1,200円"
~~~

---

**🚉 駅の発車案内**
のりばごとに左右へ分けた発車標と、下を流れるお知らせ。

~~~toon
ui-mock:
  title: 駅の発車案内
  chrome: tv
  theme: dark
  parts[3]:
    - kind: text
      look: display
      text: "10:03"
    - kind: columns
      items[2]:
        - title: 1番線　青葉台 方面
          parts[2]:
            - kind: cells
              look: grid
              header: true
              rows[4]:
                - [4]: 種別,時刻,行き先,両数
                - [4]: 急行,"10:05",青葉台,8
                - [4]: 普通,"10:11",大学前,6
                - [4]: 急行,"10:20",青葉台,8
              chosen[1]: "10:05"
              tones[2]{cell,tone}:
                急行,danger
                普通,info
            - kind: text
              text: ▶ まもなく電車がまいります
        - title: 2番線　みなと 方面
          parts[2]:
            - kind: cells
              look: grid
              header: true
              rows[4]:
                - [4]: 種別,時刻,行き先,両数
                - [4]: 普通,"09:58",みなと,6
                - [4]: 急行,"10:09",みなと,8
                - [4]: 普通,"10:17",港町,6
              chosen[1]: "09:58"
              tones[2]{cell,tone}:
                急行,danger
                普通,info
            - kind: text
              text: ▶ 約7分おくれ（10:05ごろ）
    - kind: toast
      tone: info
      icon: 📢
      text: 点字ブロックの内側でお待ちください
~~~

---

**⚠️ 運行情報**
止まっている区間を縦の線図で示し、ほかの路線は表で一覧。

~~~toon
ui-mock:
  title: 運行情報
  chrome: phone
  window_title: 運行情報（見本）
  parts[7]:
    - kind: statusbar
      time: "10:05"
      icons[2]: 📶,🔋
    - kind: toast
      tone: danger
      icon: ⛔
      text: みなと線　一部区間で運転見合わせ
    - kind: canvas
      tone: danger
      lines[7]:
        - ● みなと
        - ┃　折り返し運転
        - ● 港町
        - ╳　運転見合わせ
        - ● 中央
        - ┃　おくれ 10〜15分
        - ● 青葉台
    - kind: pairs
      items[3]{label,value}:
        理由,線路の点検
        "再開の見込み","10:40 ごろ"
        振替輸送,バス 12系統
    - kind: divider
      text: ほかの路線
    - kind: table
      rows[4]:
        - [3]: 路線,状況,おくれ
        - [3]: 環状線,おくれ,約5分
        - [3]: 南北線,平常,なし
        - [3]: 空港線,平常,なし
    - kind: toggle
      text: みなと線の再開を知らせる
      on: true
~~~

---

**🚃 車内の停車駅案内**
ドアの上の画面。次の駅を大きく、残りの駅と所要分、ホームの階段の位置。

~~~toon
ui-mock:
  title: 車内の停車駅案内
  chrome: tv
  parts[6]:
    - kind: text
      text: 急行　青葉台ゆき　　この車両は 5号車
    - kind: text
      look: display
      text: つぎは 中央
    - kind: stepper
      selected: 2
      items[5]: 港町,中央 2分,大学前 6分,植物園 9分,青葉台 14分
    - kind: toast
      icon: 🚪
      tone: success
      text: 出口は右側です ▶　環状線は乗り換え
    - kind: text
      look: muted
      text: 中央駅のホーム（枠が付いた数字がこの車両）
    - kind: cells
      rows[2]:
        - [8]: 1,2,3,4,5,6,7,8
        - [8]: 階段,"","",EV,"",階段,"",WC
      chosen[1]: 5
~~~

---

**🚌 バス停の接近表示**
腕時計で見る、あと何分とバスの今いる場所。

~~~toon
ui-mock:
  title: バス停の接近表示
  chrome: watch
  theme: dark
  parts[4]:
    - kind: text
      text: 12系統 みなと駅ゆき
    - kind: text
      look: display
      text: あと4分
    - kind: cells
      rows[2]:
        - [4]: "",🚌,"",📍
        - [4]: 3つ前,2つ前,1つ前,ここ
      chosen[1]: 2つ前
    - kind: text
      look: muted
      text: "10:12 現在・次は 10:31"
~~~

---

**🗺 路線図**
輪・横・縦の3路線を線だけで描き、下の駅の表では乗り換え駅を太枠にする。

~~~toon
ui-mock:
  title: 路線図
  chrome: browser
  window_title: 路線図（架空の町）
  parts[4]:
    - kind: image
      lines[3]:
        - [8]: 0,40,195,40,215,60,240,60
        - [20]: 60,40,60,55,75,70,145,70,160,55,160,25,145,10,75,10,60,25,60,40
        - [8]: 110,70,110,10,125,0,200,0
      dots[8]:
        - [3]: 0,40,3
        - [3]: 60,40,4
        - [3]: 110,40,4
        - [3]: 160,40,4
        - [3]: 240,60,3
        - [3]: 110,70,4
        - [3]: 110,10,4
        - [3]: 200,0,3
      labels[8]{x,y,text}:
        0,53,みなと
        42,51,港町
        127,50,市場
        178,29,中央
        240,47,青葉台
        93,60,北町
        93,20,南浜
        200,12,灯台
      text: 横＝みなと線、輪＝環状線、縦＝南北線
    - kind: cells
      rows[3]:
        - [6]: みなと線,みなと,港町,市場,中央,青葉台
        - [6]: 環状線,港町,北町,中央,南浜,""
        - [6]: 南北線,北町,市場,南浜,灯台,""
      chosen[5]: 港町,市場,中央,北町,南浜
    - kind: text
      look: muted
      text: 太枠の駅で乗り換えできます（主な駅だけ）
    - kind: tabs
      look: segments
      items[3]: 路線図,時刻表,運賃
~~~

---

**🚕 タクシー配車**
道の線画に車と自分の位置、その下に到着までの分と車の情報。

~~~toon
ui-mock:
  title: タクシー配車
  chrome: phone
  window_title: お迎え中（見本）
  parts[6]:
    - kind: image
      lines[9]:
        - [4]: 0,10,240,10
        - [4]: 0,40,240,40
        - [4]: 0,70,240,70
        - [4]: 40,0,40,79
        - [4]: 110,0,110,79
        - [4]: 180,0,180,79
        - [6]: 49,60,49,19,164,19
        - [6]: 157,25,165,19,157,13
        - [10]: 190,46,240,46,240,64,190,64,190,46
      dots[2]:
        - [3]: 40,70,6
        - [3]: 40,70,3
      faces[1]:
        - [3]: 180,10,7
      labels[3]{x,y,text}:
        80,55,しろい車
        208,25,あなた
        215,55,みなと駅
      text: ◎ いまの車の場所　→ 通る道
    - kind: text
      look: display
      text: あと3分
    - kind: rows
      items[2]{icon,text,note}:
        🚕,しろい車・見本 12-34,4人乗り
        👤,運転手 見本 太郎,★ 4.8
    - kind: pairs
      items[2]{label,value}:
        行き先,青葉台 見本ホール
        運賃の目安,"1,400〜1,700 円"
    - kind: bubble
      side: left
      text: 東口の時計台の前で待っています
    - kind: buttons
      items[2]{label,tone}:
        取り消す,danger
        運転手へ連絡,neutral
~~~

---

**🧭 カーナビ**

次の案内と地図、到着の予定、先の工事の知らせ、目的地などの操作、下に機能の切り替え

~~~toon
ui-mock:
  title: カーナビ
  chrome: tv
  theme: dark
  parts[4]:
    - kind: columns
      items[2]:
        - title: 次の案内
          wide: false
          parts[4]:
            - kind: text
              text: ↱ 300m
              look: display
            - kind: text
              text: ひかり橋 交差点を右へ
            - kind: cells
              rows[1]:
                - [4]: ↰,↑,↑,↱
              header: false
              chosen[1]: ↱
              off: []
              tones: []
              look: keys
            - kind: text
              text: そのあと 1.2km 直進
              look: muted
        - title: 進む向きが上
          wide: true
          parts[2]:
            - kind: image
              text: ▲ 自分の車　→ 曲がる道　○ 店
              broken: false
              lines[7]:
                - [6]: 0,55,90,55,90,79
                - [6]: 120,79,120,55,240,55
                - [6]: 0,35,90,35,90,0
                - [6]: 240,35,120,35,120,0
                - [8]: 98,1,105,15,112,1,98,1
                - [6]: 105,20,105,45,205,45
                - [6]: 197,51,206,45,197,39
              dots[1]:
                - [3]: 146,68,5
              labels[4]{x,y,text}:
                48,68,ひかり橋
                48,45,川ぞい通り
                172,68,給油所
                176,18,港への道
            - kind: toast
              text: 2km先 工事で車線が減ります
              icon: 🚧
              tone: warning
    - kind: stats
      items[3]{label,value}:
        到着の予定,"10:42"
        残り,8.5 km
        あと,17分
    - kind: buttons
      items[3]{label,tone,mark}:
        🔍 目的地,neutral,""
        🔇 音声,neutral,""
        ✕ 案内終了,danger,""
    - kind: nav
      items[4]{label,icon}:
        ナビ,🧭
        音楽,🎵
        電話,📞
        車両,🚗
      selected: 1
~~~

---

**📦 荷物の追跡**

送り状番号、届く時間帯、配達員の場所の図、できごとの縦の並び、今日の配達の進み、受け取り方、日時の変更

~~~toon
ui-mock:
  title: 荷物の追跡
  chrome: phone
  window_title: 荷物の追跡（見本）
  parts[8]:
    - kind: text
      text: 送り状番号 見本-0000-0000
      look: muted
    - kind: text
      text: 今日14〜16時
      look: display
    - kind: image
      text: 配達員はあと3件でお伺いします
      broken: false
      art: 🗺
    - kind: timeline
      items[6]{text,note,time,state}:
        荷物を受け付け,みなと営業所,"3/18 17:20",done
        仕分け場を出発,港町センター,"3/18 21:05",done
        近くの営業所に到着,青葉台営業所,"3/19 05:40",done
        配達に出発,担当 見本 太郎,"3/19 08:15",now
        お届け,手渡し,3/19 14〜16時,todo
        受け取り完了,"","",todo
    - kind: progress
      text: 今日の配達（31 / 50軒目）
      value: 62
    - kind: radio
      items[3]: 手渡し,玄関前に置く,宅配ロッカー
      selected: 1
    - kind: buttons
      items[2]{label,tone,mark}:
        📅 日時を変える,neutral,""
        📦 置き配にする,accent,""
    - kind: toast
      text: 到着の10分前にお知らせします
      icon: 🔔
      tone: info
~~~

---

**🔐 宅配ロッカー**

受け取りの段、番号のキーと扉の升目、開いた扉の知らせ、閉め忘れまでの時間、保管の期限、もう1個受け取る

~~~toon
ui-mock:
  title: 宅配ロッカー
  chrome: panel
  window_title: 宅配ロッカー（見本）
  parts[7]:
    - kind: stepper
      items[3]: 番号入力,とびらが開く,受け取り
      selected: 2
    - kind: text
      text: 番号を押すと扉が開きます
      look: heading
    - kind: columns
      items[2]:
        - title: 扉
          wide: false
          parts[2]:
            - kind: cells
              rows[5]:
                - [2]: 1 小,6 小
                - [2]: 2 小,7 中
                - [2]: 3 小,8 中
                - [2]: 4 中,9 大
                - [2]: 5 中,10 冷蔵
              header: false
              chosen[1]: 7 中
              off[2]: 3 小,9 大
              tones[2]{cell,tone}:
                7 中,success
                10 冷蔵,info
              look: grid
            - kind: text
              text: 線で消した扉は点検中
              look: muted
        - title: 番号 ＊＊＊＊
          wide: false
          parts[1]:
            - kind: cells
              rows[4]:
                - [3]: "1","2","3"
                - [3]: "4","5","6"
                - [3]: "7","8","9"
                - [3]: 消,"0",決定
              header: false
              chosen: []
              off: []
              tones: []
              look: keys
    - kind: toast
      text: 7番が開きました。箱を取って扉を閉めてください
      icon: 🔓
      tone: success
    - kind: progress
      text: 閉め忘れブザーまで 18秒
      value: 60
    - kind: text
      text: 保管期限 1月19日 まで・残り 1 個
      look: muted
    - kind: buttons
      items[2]{label,tone,mark}:
        もう1個受け取る,accent,cursor
        終わる,neutral,""
~~~

---

**📮 不在連絡票**
ポストに入る紙の票。印の付いたらんと、番号で選ぶ再配達の時間帯。

~~~toon
ui-mock:
  title: 不在連絡票（見本）
  chrome: paper
  parts[8]:
    - kind: text
      look: heading
      text: ご不在連絡票（見本）
    - kind: text
      text: 見本 花子 様
    - kind: pairs
      items[4]{label,value}:
        うかがった日時,3/19（金）14:20
        ご依頼主,ひかり商店
        品名,みかん（冷蔵なし）
        担当,見本 太郎
    - kind: checklist
      items[3]{text,checked}:
        持ち帰りました,true
        宅配ロッカー ＿番に入れました,false
        となりの方に預けました,false
    - kind: divider
      text: 再配達の時間帯
    - kind: cells
      look: grid
      rows[3]:
        - [2]: ① 午前中,② 14〜16時
        - [2]: ③ 16〜18時,④ 18〜20時
        - [2]: ⑤ 19〜21時,⑥ 指定なし
    - kind: barcode
      look: qr
      text: 申し込みはこちら（読み取れません）
    - kind: text
      look: muted
      text: お預かりは 3/26（金）まで
~~~

---

**🎫 駅の券売機**

入れたお金、人数、おとな・こどものタブ、運賃のボタンの升目、枚数と合計、ことばの切り替え。足りない運賃のボタンは消える

~~~toon
ui-mock:
  title: 駅の券売機
  chrome: panel
  window_title: きっぷうりば（見本）
  parts[9]:
    - kind: text
      text: 入れたお金
      look: muted
    - kind: text
      text: "1,000円"
      look: display
    - kind: tabs
      look: segments
      items[4]: 1人,2人,3人,4人
      selected: 2
    - kind: tabs
      items[3]: おとな,こども,おとな＋こども
      selected: 1
    - kind: cells
      rows[3]:
        - [4]: 150円,180円,210円,240円
        - [4]: 280円,320円,360円,410円
        - [4]: 460円,520円,580円,640円
      header: false
      chosen[1]: 210円
      off[3]: 520円,580円,640円
      tones: []
      look: keys
    - kind: pairs
      items[2]{label,value,look}:
        210円×2枚,420 円,""
        おつり,580 円,total
    - kind: select
      text: 🌐
      items[1]: 日本語
    - kind: buttons
      items[3]{label,tone,mark}:
        とりけし,danger,""
        よびだし,neutral,""
        買う,success,cursor
    - kind: text
      text: 消えたボタンは2人分に足りない運賃です
      look: muted
~~~
---
**👆 駅の券売機**

動くところ: 選ぶと数と合計が変わる・タブで切り替える

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 🎫 駅の券売機
    blocks[2]:
      - type: tabs
        look: segments
        tabs[3]:
          - label: 🎫 きっぷ
            blocks[1]:
              - type: tally
                label: 🎫 みなと駅から
                unit: 円
                note: 駅も運賃も架空の見本です。きっぷは出ません
                items[6]{icon,text,note,value,most,count}:
                  🧑,みどり町,おとな,150,6,
                  🧑,市民ホール前,おとな,210,6,
                  🧑,はるかぜ空港,おとな,320,6,2
                  🧑,しおさい温泉,おとな,410,6,
                  🧒,はるかぜ空港,こども,160,6,
                  🧒,しおさい温泉,こども,210,6,
          - label: 🎟 回数券
            blocks[1]:
              - type: kv
                rows[2]:
                  - [2]: 11枚つづり,10枚分の運賃
                  - [2]: 有効期間,3か月
          - label: 💳 チャージ
            blocks[1]:
              - type: tally
                label: 💳 チャージする額
                unit: 円
                items[3]{icon,text,value,most,count}:
                  ＋,"1,000円",1000,9,
                  ＋,"3,000円",3000,3,
                  ＋,"5,000円",5000,2,
      - type: notice
        tone: info
        title: 投入できるお金
        text: 千円札と硬貨が使えます。おつりは発券と一緒に出ます。
~~~

---

**🚄 乗車券**
発駅と着駅を左右に大きく置いた、磁気券ふうの紙の切符。

~~~toon
ui-mock:
  title: 乗車券・特急券（見本）
  chrome: paper
  parts[6]:
    - kind: text
      text: 乗車券・特急券（見本）
    - kind: columns
      items[2]:
        - title: 発
          parts[2]:
            - kind: text
              look: display
              text: みなと
            - kind: text
              text: "09:12 発"
        - title: 着
          parts[2]:
            - kind: text
              look: display
              text: みさき
            - kind: text
              text: "11:40 着"
    - kind: text
      look: heading
      text: 3月20日　しらなみ7号　3号車 5番 A席
    - kind: pairs
      items[3]{label,value,look}:
        乗車券,"2,310 円",
        特急券,"1,580 円",
        領収額,"3,890 円",total
    - kind: divider
    - kind: text
      look: muted
      text: 当日限り有効　3月12日 みなと駅 券売機3 発行
~~~

---

**🚲 シェアサイクルを借りる**

近くのポート、料金の選択、電池の残りで選ぶ車体、開錠コード

~~~toon
ui-mock:
  title: シェアサイクルを借りる
  chrome: phone
  parts[7]:
    - kind: statusbar
      time: "9:41"
      icons[3]: 📶,🛜,🔋
    - kind: appbar
      title: 自転車を借りる
      leading: ‹
    - kind: card
      text: 電動 3 台　ふつう 5 台
      note: ここから 120 m
      title: ポート：みなと広場前
      tone: info
    - kind: radio
      items[2]: 30 分 ¥130,"1 日パス ¥1,500"
      selected: 1
    - kind: rows
      items[2]{text,icon,note}:
        電動 A-204,🔋,残り 82%
        電動 A-117,🔋,残り 35%
    - kind: field
      text: 4 桁の数字が届きます
      label: 開錠コード
      invalid: false
    - kind: buttons
      items[1]{label,tone,mark}:
        予約して開錠,accent,cursor
~~~

---

**🔌 EV 充電スポット**

条件のチップ、空きと出力つきのスポット、いまの電池残量

~~~toon
ui-mock:
  title: EV 充電スポット
  chrome: phone
  parts[9]:
    - kind: statusbar
      time: "9:41"
      icons[3]: 📶,🛜,🔋
    - kind: appbar
      title: 近くの充電器
      leading: ☰
      actions[1]: ⌕
    - kind: chip
      text: 急速
    - kind: chip
      text: 24 時間
    - kind: chip
      text: 空きあり
    - kind: card
      text: 急速 50kW ×2　空き 1
      note: 450 m
      title: 市役所 西駐車場
      action: 経路
      tone: success
    - kind: card
      text: 普通 6kW ×8　空き 0
      note: 1.2 km
      title: ショッピングモール P2
      action: 空いたら通知
      tone: neutral
    - kind: progress
      text: いまの電池残量
      value: 64
    - kind: nav
      items[3]{label,icon}:
        地図,⌖
        お気に入り,☆
        履歴,◷
      selected: 1
~~~
---
**🛫 デジタル搭乗券**

便の情報、バーコード、搭乗口が変わった知らせ

~~~toon
ui-mock:
  title: デジタル搭乗券
  chrome: phone
  theme: dark
  parts[8]:
    - kind: appbar
      leading: ‹
      title: 搭乗券
      actions[1]: ⤴
    - kind: text
      text: みなと ✈ はるかぜ
      look: display
    - kind: text
      text: あおぞら航空 AZ 204 便・1月16日・山田 太郎 様
      look: muted
    - kind: cells
      look: grid
      header: true
      rows[2]:
        - [4]: 搭乗口,座席,搭乗,出発
        - [4]: 12,23A,"10:05","10:30"
      tones[1]{cell,tone}:
        r2c1,warning
    - kind: stepper
      selected: 2
      items[3]: チェックイン,保安検査,搭乗
    - kind: barcode
      text: 搭乗口でかざしてください（見本）
    - kind: toast
      icon: ⚠
      tone: warning
      text: 搭乗口が 14 から 12 に変わりました
    - kind: buttons
      items[2]{label,tone,mark}:
        ウォレットに追加,accent,cursor
        座席を変更,neutral,
~~~
---
**👆 デジタル搭乗券**

動くところ: 手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: ✈ デジタル搭乗券
    blocks[4]:
      - type: stats
        items[4]:
          - [2]: 搭乗口,"12"
          - [2]: 座席,23A
          - [2]: 搭乗,"10:05"
          - [2]: 出発,"10:30"
      - type: stepper
        label: 搭乗までの流れ
        current: 2
        steps[3]{label,note}:
          チェックイン,済み
          保安検査,出発の20分前まで
          搭乗,"10:05 から"
      - type: kv
        rows[3]:
          - [2]: 便,あおぞら航空 AZ 204
          - [2]: 区間,みなと空港 → はるかぜ空港
          - [2]: 手荷物,預け1個・機内1個
      - type: notice
        tone: warn
        title: 搭乗口の変更
        text: 搭乗口が 14 から 12 に変わりました。
~~~
---
**🚖 配車の手配**

乗る場所と行き先、小さな経路図、車の種類、向かっている運転手

~~~toon
ui-mock:
  title: 配車の手配
  chrome: phone
  theme: light
  parts[8]:
    - kind: input
      leading: ◉
      text: 現在地・みどり町2丁目
      trailing: ✕
    - kind: input
      leading: ⚑
      text: みなと市民ホール
      trailing: ＋
    - kind: image
      lines[5]:
        - [4]: 0,20,160,20
        - [4]: 0,60,160,60
        - [4]: 40,0,40,80
        - [4]: 110,0,110,80
        - [8]: 10,60,110,60,110,20,150,20
      dots[3]:
        - [3]: 10,60,4
        - [3]: 70,60,7
        - [3]: 150,20,4
      labels[4]{x,y,text}:
        14,72,乗車地
        70,46,車
        75,9,みなと通り
        140,32,市民ホール
      text: 太い丸が車・目的地まで 2.4km
    - kind: text
      text: あと 4分
      look: display
    - kind: radio
      selected: 1
      items[3]: "ふつう 1,480円","ワゴン 2,100円","ハイヤー 3,200円"
    - kind: card
      title: 白のセダン・みなと 000 あ 00-00
      text: 運転手 山田さん・★4.9
      note: お迎えに向かっています
      action: 連絡する
      tone: success
    - kind: select
      text: 支払い
      items[1]: カード 末尾0000
    - kind: buttons
      items[2]{label,tone,mark}:
        配車を確定,accent,cursor
        キャンセル,neutral,
~~~
---
**👆 配車の手配**

動くところ: タブで切り替える・確認を開く・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🚕 配車の手配
    blocks[4]:
      - type: kv
        rows[2]:
          - [2]: ◉ 乗車地,みどり町2丁目
          - [2]: ⚑ 目的地,みなと市民ホール
      - type: tabs
        look: segments
        tabs[3]:
          - label: 🚕 ふつう
            blocks[1]:
              - type: stats
                items[3]:
                  - [2]: 料金,"1,480円"
                  - [2]: 到着まで,4分
                  - [2]: 定員,4名
          - label: 🚐 ワゴン
            blocks[1]:
              - type: stats
                items[3]:
                  - [2]: 料金,"2,100円"
                  - [2]: 到着まで,7分
                  - [2]: 定員,6名
          - label: 🚘 ハイヤー
            blocks[1]:
              - type: stats
                items[3]:
                  - [2]: 料金,"3,200円"
                  - [2]: 到着まで,12分
                  - [2]: 定員,4名
      - type: stepper
        look: timeline
        label: お迎えから到着まで
        current: 2
        steps[4]{time,label,note}:
          "10:02",🚕 配車を受け付けました,白のセダン・山田さん
          "10:04",◉ お迎えに向かっています,あと4分
          "10:08",🚪 乗車,みどり町2丁目
          "10:20",⚑ 到着の予定,みなと市民ホール
      - type: dialog
        label: ✕ キャンセル
        title: 配車をキャンセルしますか
        note: 車が到着する前なら、キャンセル料はかかりません。
~~~
---
**🅿 駐車場の空き状況**

場内の図、階ごとの空き、近くの駐車場

~~~toon
ui-mock:
  title: 駐車場の空き状況
  chrome: phone
  theme: dark
  parts[9]:
    - kind: input
      leading: 🔍
      text: みなと駅の近く
      trailing: ◎
    - kind: tabs
      look: segments
      selected: 2
      items[3]: 1階,2階,屋上
    - kind: cells
      rows[3]:
        - [12]: 1,2,3,4,5,6,7,8,9,10,♿11,♿12
        - [12]: "","","","","","","","","","","",""
        - [12]: 13,14,15,16,17,18,19,20,21,22,23,24
      off[15]: "1","2","4","7","8","9","13","16","17","18","20","21","22","24","♿12"
      tones[2]{cell,tone}:
        ♿11,info
        ♿12,info
    - kind: text
      text: 2階 A列（入口側）・線で消したマスは駐車中、♿ は優先
      look: muted
    - kind: bars
      items[3]{label,value,note,tone}:
        1階,97,空き 2,danger
        2階,73,空き 16,warning
        屋上,53,空き 30,success
    - kind: stats
      items[3]{label,value}:
        空き,"48"
        満車率,74%
        30分,220円
    - kind: rows
      items[3]{text,icon,note}:
        みなと駅前パーキング,Ｐ,空き 48
        市民ホール駐車場,Ｐ,空き 3
        海岸通りパーキング,Ｐ,満車
    - kind: toggle
      text: 空きのある所だけ
      on: true
    - kind: nav
      selected: 1
      items[3]{label,icon}:
        地図,⌖
        一覧,☰
        履歴,◷
~~~
---
**👆 駐車場の空き状況**

動くところ: タブで切り替える・スイッチで出し分ける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🅿 駐車場の空き状況
    blocks[3]:
      - type: switch
        label: 空きのある所だけ
        blocks[1]:
          - type: list
            items[2]{icon,text,note,href}:
              Ｐ,みなと駅前パーキング,空き 48,
              Ｐ,市民ホール駐車場,空き 3,
        off[1]:
          - type: list
            items[3]{icon,text,note,href}:
              Ｐ,みなと駅前パーキング,空き 48,
              Ｐ,市民ホール駐車場,空き 3,
              Ｐ,海岸通りパーキング,満車,
      - type: tabs
        look: segments
        tabs[3]:
          - label: 1階
            blocks[1]{type,shape,label,value,maximum}:
              progress,waffle,駐車中,58,60
          - label: 2階
            blocks[1]{type,shape,label,value,maximum}:
              progress,waffle,駐車中,44,60
          - label: 屋上
            blocks[1]{type,shape,label,value,maximum}:
              progress,waffle,駐車中,34,64
      - type: table
        caption: 料金
        headers[2]: 区分,料金
        rows[2]:
          - [2]: 30分ごと,220円
          - [2]: 1日の上限,"1,320円"
~~~
---
**🚙 レンタカーの車種選び**

受け取りの情報、車のクラスの並び、追加の選択、料金の内訳

~~~toon
ui-mock:
  title: レンタカーの車種選び
  chrome: browser
  window_title: rentacar.example.com/cars
  theme: light
  parts[7]:
    - kind: breadcrumb
      items[3]: 日時と店舗,車種,オプション
    - kind: select
      text: 出発
      items[3]: みなと駅前店,"1/16 10:00","1/17 18:00"
    - kind: chip
      text: 🚭 禁煙
    - kind: chip
      text: 👥 5人まで
    - kind: gallery
      columns: 3
      items[3]{title,note,art,tone}:
        軽,"5,500円から",🚗,neutral
        コンパクト,"7,150円から",🚙,accent
        ミニバン,"13,200円から",🚐,neutral
    - kind: checklist
      items[3]{text,checked}:
        "免責補償 1,100円",true
        "チャイルドシート 550円",false
        "ETCカード 330円",true
    - kind: pairs
      items[3]{label,value,look}:
        コンパクト 2日,"14,300円",
        オプション,"1,430円",
        合計,"15,730円",total
~~~
---
**👆 レンタカーの車種選び**

動くところ: 選ぶと数と合計が変わる・札で絞り込む

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: 🚗 レンタカーの車種選び
    blocks[3]:
      - type: breadcrumb
        items[3]{label,href}:
          日時と店舗,"#"
          車種,""
          オプション,"#"
      - type: filter
        label: 条件でしぼる
        tags[3]: 👥 5人まで,👪 7人まで,🚭 禁煙
        items[4]{icon,text,tags,href}:
          🚗,"軽 5,500円から",🚭 禁煙,
          🚙,"コンパクト 7,150円から",👥 5人まで|🚭 禁煙,
          🚘,"セダン 9,900円から",👥 5人まで,
          🚐,"ミニバン 13,200円から",👪 7人まで|🚭 禁煙,
      - type: tally
        label: 🧾 日数とオプション
        unit: 円
        note: 店も料金も架空の見本です。数は借りる日数（9日まで）
        items[6]{icon,text,note,value,most,count}:
          🚗,軽,1日,5500,9,
          🚙,コンパクト,1日,7150,9,2
          🚐,ミニバン,1日,13200,9,
          🛡,免責補償,1回,1100,,1
          👶,チャイルドシート,1回,550,2,
          💳,ETCカード,1回,330,,1
~~~
---
**🚏 バスの接近表示**

次に来るバスと、いちばん近いバスがあと何停留所か

~~~toon
ui-mock:
  title: バスの接近表示
  chrome: tv
  theme: dark
  parts[7]:
    - kind: text
      text: 🚏 みどり町二丁目・のりば 2
      look: heading
    - kind: text
      text: まもなく
      look: display
    - kind: table
      rows[4]:
        - [4]: 系統,行き先,時刻,あと
        - [4]: "12",みなと駅,"10:24",まもなく
        - [4]: "21",市民ホール,"10:31",約7分
        - [4]: "12",みなと駅,"10:44",約20分
    - kind: cells
      rows[3]:
        - [4]: 3つ前,2つ前,1つ前,ここ
        - [4]: 海岸通り,みどり小前,みどり町1丁目,二丁目
        - [4]: "","",🚌,📍
      chosen[1]: r3c3
      tones[1]{cell,tone}:
        r3c3,info
    - kind: toast
      icon: 🚌
      tone: success
      text: まもなく 12 系統 みなと駅ゆきが まいります
    - kind: toast
      icon: ⚠
      tone: warning
      text: 21 系統は 道路の混雑で 約5分 おくれています
    - kind: text
      text: "10:23 現在・♿ は低床のバスです"
      look: muted
~~~
---
**👆 バスの接近表示**

動くところ: 札で絞り込む・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 🚏 バスの接近表示
    blocks[4]:
      - type: table
        caption: みどり町二丁目・のりば 2
        headers[4]: 系統,行き先,時刻,あと
        rows[3]:
          - [4]: "12",みなと駅,"10:24",まもなく
          - [4]: "21",市民ホール,"10:31",約7分
          - [4]: "12",みなと駅,"10:44",約20分
      - type: stepper
        look: timeline
        label: 12 系統 みなと駅ゆき（バスは 1つ前）
        current: 3
        steps[4]{time,label,note}:
          "10:19",海岸通り,3つ前
          "10:21",みどり小前,2つ前
          "10:23",🚌 みどり町1丁目,1つ前
          "10:24",📍 みどり町二丁目,ここ
      - type: filter
        one: true
        label: 系統でしぼる
        tags[2]: 12 系統,21 系統
        items[3]{icon,text,tags,href}:
          🚌,"10:24 みなと駅 まもなく",12 系統,
          🚌,"10:31 市民ホール 約7分",21 系統,
          🚌,"10:44 みなと駅 約20分",12 系統,
      - type: notice
        tone: warn
        title: おくれ
        text: 21 系統は道路の混雑で約5分おくれています。
~~~

---

**🗺️ 端末を探す地図と浮かぶ操作**

架空の街の地図を大きく見せ、地図の種類と中心へ戻る操作をまとめる。下に4つの探索対象を切り替える横並びのナビ。位置情報は取得しない見本。

~~~toon
ui-mock:
  title: 端末を探す地図と浮かぶ操作
  chrome: phone
  theme: light
  parts[6]:
    - kind: statusbar
      time: "12:00"
      icons[2]: ◉,▰
    - kind: appbar
      title: 探す（見本）
      actions[2]: ▥,↗
    - kind: image
      text: 架空の街 ・ 端末の表示例
      lines[7]:
        - [8]: 175,0,168,25,184,65,190,100
        - [8]: 181,0,174,25,190,65,196,100
        - [6]: 0,25,80,25,220,25
        - [6]: 0,76,100,76,220,76
        - [6]: 58,0,55,50,62,100
        - [6]: 120,0,125,50,118,100
        - [10]: 3,40,42,40,42,64,3,64,3,40
      dots[2]:
        - [3]: 91,42,4
        - [3]: 147,64,3
      labels[3]{x,y,text}:
        91,53,端末A
        26,52,公園
        145,87,星見駅
    - kind: chip
      text: ▥ 地図
      tone: info
    - kind: fab
      icon: ↗
      label: 中心へ
      tone: accent
    - kind: nav
      selected: 2
      items[4]{label,icon}:
        人,人
        端末,▣
        持ち物,◆
        自分,↗
~~~
:::
::::

## 🏥 医療・美容・からだ・ペット

- 👆 美容室の見積もり・受診の前の控え・ねこのお世話、だれの番・睡眠の記録・美容院の予約・デジタル診察券・おくすり手帳・歩数の記録・食事の記録一覧・習慣トラッカー・ペットの世話当番
- 🖼 病院の予約・診察の順番待ち・問診票・お薬手帳・検査結果の一覧・歯の図・診療費の自動精算機・美容室の予約台帳・ネイルのデザイン選び・筋トレの記録・ランニングの腕時計・睡眠の記録・気分の日記・ペット手帳・ヨガ教室の時間割・介護の連絡帳・美容院の予約・デジタル診察券・おくすり手帳・歩数の記録・瞑想タイマー・食事の記録一覧・習慣トラッカー・ペットの世話当番

::::details 🏥 医療・美容・からだ・ペット（絵 24・動く版 11）
:::samples 🏥 医療・美容・からだ・ペット（絵 24・動く版 11）
**👆 美容室の見積もり**

メニューに印をつけ、頭をほぐす回数を選ぶと、数と合計の金額が変わる

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 髪の店 なみおと（見本）
    blocks[1]:
      - type: tally
        id: hair-estimate
        label: 💇 きょうのメニュー
        unit: 円
        note: 店も値段も架空の見本です。↺ で最初の形に戻ります
        items[9]{icon,text,note,value,most,count,off}:
          ✂️,カット,シャンプー込み・約60分,4400,,1,
          💈,前髪だけ,約15分,1100,,,
          🎨,カラー,約60分,7700,,,
          🌀,パーマ,約90分,8800,,,
          📐,縮毛をのばす,きょうは担当が休み,14300,,,true
          🧴,髪の手入れ,約20分,2200,,,
          💆,頭をほぐす,1回 10分,1100,3,,
          📏,髪が胸より下,薬が増える分,1100,,,
          🎟️,はじめての方の割引,1回だけ,-1000,,,
~~~

---

**👆 受診の前の控え**

見出しを押すと質問が開き、あてはまるものに印をつけると、その欄の数が増える。待合室で見返すための控え

~~~toon
blocks[3]:
  - type: accordion
    id: visit-memo
    items[4]:
      - text: 🕰️ いつから
        note: 聞かれやすいこと
        open: true
        blocks[1]:
          - type: checklist
            title: 近いものに印
            items[4]{text}:
              きょう
              2〜3日前
              1週間ほど前
              もっと前・くり返している
      - text: 🌤️ どんなとき
        note: 気になる時間や動き
        blocks[1]:
          - type: checklist
            title: あてはまるものに印
            items[5]{text}:
              朝、起きたとき
              夜、横になったとき
              動いたとき
              じっとしているとき
              決まっていない・わからない
      - text: 📣 先に伝えておくこと
        note: 言い忘れやすいもの
        blocks[1]:
          - type: checklist
            title: 受付か診察で言う
            items[5]{text,note}:
              いま飲んでいる薬・サプリがある,名前はお薬手帳で見せる
              薬や食べ物のアレルギーがある,何で、どうなったか
              妊娠中・授乳中、またはその可能性がある,
              ほかの病院にかかっている,病院の名前
              耳が聞こえにくい・筆談がよい,受付で先に
      - text: ❓ 聞いて帰ること
        note: 聞けたら印
        blocks[1]:
          - type: checklist
            title: 帰る前に
            items[4]{text}:
              次はいつ来ればよいか
              家で気をつけること
              薬の飲み方と、飲み忘れたとき
              どうなったら早めに来るか
  - type: checklist
    title: 🎒 持ちもの
    items[4]{text,note}:
      保険の資格が分かるもの,
      お薬手帳,薬がなければ要らない
      診察券,はじめてなら要らない
      めがね・補聴器,使っている人だけ
  - type: notice
    tone: info
    text: 印は保存も送信もされません。具合が悪いときは、控えを埋めるより先に病院へ連絡してください
~~~

---

**👆 ねこのお世話、だれの番**

スイッチを入れると、家族の毎日のお世話が、留守を頼む人への引きつぎ（時刻の順・置き場所・終わったら印）に入れ替わる

~~~toon
blocks[1]:
  - type: switch
    id: cat-care
    label: 🧳 留守を人に頼む日
    note: こむぎ（ねこ・3歳）の見本
    on: false
    off[2]:
      - type: checklist
        title: 🐈 きょうのお世話
        items[6]{text,note}:
          朝ごはん,食器は毎回洗う
          水をかえる,2か所とも
          トイレの砂,朝と夜
          ブラシ,いやがったら終わり
          おもちゃで遊ぶ,ひもは片づける
          夜ごはん,
      - type: accordion
        one: true
        items[2]{text,note}:
          📅 週に1回,トイレをまるごと洗う・フードの残りを見る・寝床の布を洗う
          🗓️ 月に1回,爪を見る・キャリーを出して慣らす・予防接種のはがきを確かめる
    blocks[3]:
      - type: stepper
        look: timeline
        label: 来てもらう日の順番
        steps[5]{time,label,note}:
          "17:00",玄関を入る,戸はすぐ閉める。足もとにいることが多い
          "17:05",姿を見る,押し入れの上の段にいることが多い
          "17:10",ごはんと水,
          "17:20",トイレの砂,
          "17:30",戸じまりして帰る,
      - type: accordion
        id: cat-places
        items[3]{text,note}:
          🥣 ごはんはどこ,台所の下の棚。青い計量スプーンで、袋に書いた線まで
          🧹 砂とごみ袋はどこ,洗面所の右。使った砂は二重にしてふたつきの箱へ
          🙀 出てこないとき,呼ばずに待つ。ごはんを置けば帰ってから食べる
      - type: checklist
        title: 🔑 帰る前に
        items[5]{text,note}:
          こむぎが部屋の中にいるのを見た,
          水が2か所とも入っている,
          窓と網戸が閉まっている,
          玄関のかぎをかけた,
          写真を1枚送った,飼い主へ
~~~

---

**🩺 病院の予約**

予約の段、診療科と医師、1週間の時間割の升目と印の意味、受診する方と診察券の番号、仮に選んだ枠

~~~toon
ui-mock:
  title: 病院の予約
  chrome: phone
  window_title: みなと診療所（見本）
  parts[9]:
    - kind: stepper
      items[3]: 診療科,日時,確認
      selected: 2
    - kind: select
      items[2]: 内科,2回目以降の方
    - kind: text
      text: 2027年1月18日〜23日
      look: heading
    - kind: cells
      rows[7]:
        - [7]: "",月18,火19,水20,木21,金22,土23
        - [7]: "9:00",満,満,○,休,満,満
        - [7]: "9:30",満,○,○,休,△,満
        - [7]: "10:00",△,○,△,休,○,満
        - [7]: "10:30",○,△,○,休,○,△
        - [7]: "11:00",○,○,○,休,○,満
        - [7]: "11:30",○,△,○,休,△,満
      header: true
      chosen[1]: r5c4
      off[2]: 満,休
      tones[2]{cell,tone}:
        ○,success
        △,warning
      look: grid
    - kind: text
      text: ○ 空きあり　△ 残り1　満 予約不可　休 休診日
      look: muted
    - kind: select
      text: 受診する方
      items[1]: 本人
    - kind: field
      text: 000-0000
      label: 診察券番号
      note: 初めての方は空欄のままで
      invalid: false
    - kind: toast
      text: "水曜 1月20日 10:30 を仮に選んでいます"
      icon: 📌
      tone: accent
    - kind: buttons
      items[2]{label,tone,mark}:
        診療科へ戻る,neutral,""
        この時間で確認へ,accent,cursor
~~~

---

**📺 診察の順番待ち**
待合室の画面。診察室ごとの大きな番号と、その下に次の番号の列

~~~toon
ui-mock:
  title: 診察の順番待ち（待合室の画面）
  chrome: tv
  theme: dark
  parts[5]:
    - kind: text
      text: みなと診療所（見本）　1月20日（水） 10:42
      look: muted
    - kind: columns
      items[3]:
        - title: 第1診察室
          wide: true
          parts[2]:
            - kind: text
              text: "127"
              look: display
            - kind: toast
              icon: 🔔
              tone: warning
              text: 中へお入りください
        - title: 第2診察室
          parts[2]:
            - kind: text
              text: "214"
              look: display
            - kind: text
              text: 診察中
              look: muted
        - title: 採血・検査
          parts[2]:
            - kind: text
              text: "308"
              look: display
            - kind: text
              text: 検査中
              look: muted
    - kind: cells
      look: grid
      header: true
      rows[4]:
        - [6]: 部屋,つぎ,2番目,3番目,4番目,待ち目安
        - [6]: 第1,128,130,131,133,約35分
        - [6]: 第2,215,216,218,"",約20分
        - [6]: 検査,309,"","","",約5分
      chosen[3]: 128,215,309
    - kind: toast
      icon: ☎
      tone: neutral
      text: 125番・129番の方は受付までお越しください
    - kind: text
      text: 診察の内容により、番号の順が前後することがあります
      look: muted
~~~

---

**📝 問診票**
待合室で渡される紙。体の図に印をつけ、横で時期と様子を選ぶ

~~~toon
ui-mock:
  title: 問診票（体の図つき）
  chrome: paper
  parts[8]:
    - kind: text
      text: はじめての方の問診票（見本）
      look: heading
    - kind: pairs
      items[3]{label,value}:
        お名前,見本 花子
        記入日,2027年1月19日（火）
        受付番号,"0042"
    - kind: columns
      items[2]:
        - title: 気になる所に ○
          parts[1]:
            - kind: image
              text: 右の肩に印（向かって左）
              lines[7]:
                - [4]: 9,33,9,30
                - [4]: 11,33,11,30
                - [32]: 9,30,4,29,2,18,1,15,3,15,6,26,6,16,5,1,8,1,10,14,12,1,15,1,14,16,14,26,17,15,19,15
                - [8]: 19,15,18,18,16,29,11,30
                - [4]: 2,1,18,1
                - [4]: 6,16,14,16
                - [4]: 9,30,11,30
              dots[2]:
                - [3]: 10,36,3
                - [3]: 5,28,2
              labels[3]{x,y,text}:
                -7,28,ここ
                -6,5,右
                26,5,左
        - title: いつから
          wide: true
          parts[3]:
            - kind: radio
              items[4]: きょう,2〜3日前,1週間ほど前,もっと前
              selected: 3
            - kind: divider
              text: どんなとき
            - kind: checklist
              items[4]{text,checked}:
                腕を上げるとき,true
                じっとしているとき,false
                朝おきたとき,true
                わからない,false
    - kind: field
      label: ほかに伝えたいこと
      text: 先週、棚の片づけをした
    - kind: divider
      text: あてはまるものに印
    - kind: checklist
      items[3]{text,checked}:
        いま飲んでいる薬がある（お薬手帳を出す）,true
        薬や食べ物でアレルギーが出たことがある,false
        妊娠中・授乳中、またはその可能性がある,false
    - kind: text
      text: 書けない所は空けたままで構いません。受付でうかがいます
      look: muted
    - kind: barcode
      text: 見本 0042
~~~

---

**💊 お薬手帳**
薬局でもらう貼り紙の形。明細、薬の名前の表、薬剤師のひとこと、読み取り印が縦に続く

~~~toon
ui-mock:
  title: お薬手帳の1ページ
  chrome: paper
  parts[7]:
    - kind: text
      text: お薬手帳（見本）
      look: heading
    - kind: pairs
      items[4]{label,value}:
        調剤した日,2027年1月20日（水）
        お名前,見本 花子 さま
        出した所,みなと診療所（見本）
        薬局,青葉台のくすり屋（見本）
    - kind: table
      rows[4]:
        - [3]: 薬の名前,のむとき,ひとこと
        - [3]: 見本のくすりA,朝食のあと,白い丸い粒
        - [3]: 見本のくすりB,夕食のあと,黄色いカプセル
        - [3]: 見本のぬり薬C,お風呂のあと,ふたに青い印
    - kind: divider
      text: 薬剤師から
    - kind: text
      text: 前回から変わったのは「ぬり薬C」だけです。残りがあれば次回お持ちください
    - kind: barcode
      look: qr
      text: 見本・読み取れません
    - kind: text
      text: 量や回数は、実際の袋の表示と薬剤師の説明が正しいものです
      look: muted
~~~

---

**🧪 検査結果の一覧**
項目ごとの目盛りの上に、架空の帯と今回の点を重ねる。表は前回との見くらべ

~~~toon
ui-mock:
  title: 検査結果の一覧
  chrome: browser
  window_title: 検査結果（見本・架空の単位）
  parts[6]:
    - kind: tabs
      items[3]: 1月20日,10月14日,7月8日
      selected: 1
    - kind: canvas
      text: 0〜100 の架空の目盛り　[===] 見本の帯　o 今回
      lines[6]:
        - "     0    20    40    60    80   100"
        - "     |.....|.....|.....|.....|.....|"
        - "  A  ............[==o==]............"
        - "  B  .........[========]..o........."
        - "  C  ......[o=======]..............."
        - "  D  .........[====o======]........."
    - kind: table
      rows[5]:
        - [5]: 項目,今回,前回,見本の帯,印
        - [5]: 見本A,"50","47",40〜60,帯の中
        - [5]: 見本B,"70","53",30〜60,帯の外
        - [5]: 見本C,"23","25",20〜50,帯の中
        - [5]: 見本D,"47","48",30〜70,帯の中
    - kind: toast
      icon: ◆
      tone: warning
      text: 見本B が帯の外です。意味は診察のときに説明があります
    - kind: field
      label: 診察で聞きたいこと
      text: 見本B は前回と何が違う？
    - kind: buttons
      items[2]{label,tone}:
        印刷する,neutral
        質問を保存,accent
~~~

---

**🦷 歯の図**
歯医者のいすの横の画面。右と左に分けた歯の番号のますに記号を入れる

~~~toon
ui-mock:
  title: 歯の図と処置の記号
  chrome: window
  window_title: ことり歯科（見本）　見本 太郎 さま
  parts[6]:
    - kind: tabs
      look: segments
      items[3]: 歯の図,歯ぐき,写真
    - kind: columns
      items[2]:
        - title: 右（上段が上の歯）
          parts[1]:
            - kind: cells
              look: grid
              rows[4]:
                - [8]: ×,/,○,/,/,/,/,/
                - [8]: 8,7,6,5,4,3,2,1
                - [8]: 8,7,6,5,4,3,2,1
                - [8]: ×,○,/,/,/,/,/,/
              tones[1]{cell,tone}:
                ○,info
        - title: 左（下段が下の歯）
          parts[1]:
            - kind: cells
              look: grid
              rows[4]:
                - [8]: /,/,/,/,/,C,/,×
                - [8]: 1,2,3,4,5,6,7,8
                - [8]: 1,2,3,4,5,6,7,8
                - [8]: /,/,/,/,/,○,/,×
              chosen[1]: C
              tones[2]{cell,tone}:
                ○,info
                C,warning
    - kind: stats
      items[4]{label,value}:
        / そのまま,"24"
        ○ 治した歯,"3"
        C 気になる歯,"1"
        × 無い歯,"4"
    - kind: card
      title: 左上 6番
      text: きょう写真を撮った歯。次回くわしく見ます
      note: 記号と説明は見本
      tone: warning
    - kind: chip
      text: 次回 2月3日（水） 17:30
    - kind: chip
      text: 前回 10月7日（水）
~~~

---

**🏧 診療費の自動精算機**
会計の機械。大きな金額、点数からの計算、おつり、押す所が3つ

~~~toon
ui-mock:
  title: 診療費の自動精算機
  chrome: panel
  window_title: 自動精算機（見本）
  parts[7]:
    - kind: text
      text: お支払いの金額　受付番号 0042
      look: muted
    - kind: text
      text: "1,860 円"
      look: display
    - kind: pairs
      items[6]{label,value,look}:
        診察,290 点,
        検査,250 点,
        処方せん,80 点,
        点数の合計,620 点,total
        1点 10円として,"6,200 円",muted
        窓口で払う分（3割）,"1,860 円",total
    - kind: cells
      look: keys
      rows[2]:
        - [3]: 現金,カード,スマホ
        - [3]: 明細あり,領収書,係を呼ぶ
      chosen[3]: 現金,明細あり,領収書
    - kind: divider
      text: お金を入れてください
    - kind: pairs
      items[2]{label,value,look}:
        入れた金額,"2,000 円",
        おつり,140 円,total
    - kind: toast
      icon: ⚠
      tone: warning
      text: 診察券の取り忘れにご注意ください
~~~

---

**💇 美容室の予約台帳**
店の側の画面。担当×時刻の台帳と、選んだ予約の中身を横に並べる

~~~toon
ui-mock:
  title: 美容室の予約台帳
  chrome: window
  window_title: 髪の店 なみおと（見本）　1月23日（土）
  parts[3]:
    - kind: columns
      items[2]:
        - title: 担当と時刻
          wide: true
          parts[2]:
            - kind: cells
              look: grid
              header: true
              rows[9]:
                - [4]: "",もり,さとう,ゆい
                - [4]: 10時,カット 青,パーマ 林,休み
                - [4]: 11時,カット 石,↓,休み
                - [4]: 12時,昼,カット 原,カット 西
                - [4]: 13時,空き,昼,前髪 東
                - [4]: 14時,カラー 見本,カット 岡,昼
                - [4]: 15時,↓,空き,カラー 南
                - [4]: 16時,空き,縮毛 北,↓
                - [4]: 17時,カット 森,↓,空き
              chosen[1]: カラー 見本
              off[2]: 昼,休み
              tones[1]{cell,tone}:
                空き,success
            - kind: text
              text: ↓ は前の予約の続き
              look: muted
        - title: 選んだ予約
          parts[4]:
            - kind: text
              text: 見本 さま　3回目
              look: heading
            - kind: pairs
              items[5]{label,value,look}:
                担当,もり,
                時間,14〜16時,
                カット,"4,400 円",
                カラー,"7,700 円",
                合計,"12,100 円",total
            - kind: bubble
              text: 前回より少し明るめで
            - kind: buttons
              items[2]{label,tone}:
                時間を変える,neutral
                来店,success
    - kind: divider
      text: 空き 4 枠
    - kind: buttons
      items[3]{label,tone,mark}:
        もり 13時,info,cursor
        さとう 15時,info,
        ほかの空き,neutral,
~~~

---

**💅 ネイルのデザイン選び**
指先の線画が仕上がりの見本。形と長さを切り替え、柄はカードから選ぶ

~~~toon
ui-mock:
  title: ネイルのデザイン選び
  chrome: phone
  window_title: つめの店 しずく（見本）
  parts[7]:
    - kind: image
      text: 左手の仕上がり　薬指だけ柄を変える
      lines[9]:
        - [16]: 0,0,0,7,1,10,3,11,5,10,6,7,6,0,0,0
        - [16]: 9,2,9,11,10,14,12,15,14,14,15,11,15,2,9,2
        - [16]: 18,3,18,13,19,16,21,17,23,16,24,13,24,3,18,3
        - [16]: 27,2,27,11,28,14,30,15,32,14,33,11,33,2,27,2
        - [16]: 38,-3,38,4,39,7,42,8,45,7,46,4,46,-3,38,-3
        - [10]: 18,13,19,12,21,11,23,12,24,13
        - [10]: 27,11,28,10,30,9,32,10,33,11
        - [10]: 0,7,1,6,3,5,5,6,6,7
        - [10]: 38,4,39,3,42,2,45,3,46,4
      dots[3]:
        - [3]: 11,9,1
        - [3]: 13,7,1
        - [3]: 11,5,1
      labels[5]{x,y,text}:
        3,-4,小指
        12,-4,薬指
        21,-4,中指
        29.5,-4,人さし
        42,-7,親指
    - kind: tabs
      look: segments
      items[3]: 丸,四角,とがり
      selected: 1
    - kind: slider
      text: 長さ
      value: 30
    - kind: gallery
      columns: 3
      items[6]{title,note,art,tone}:
        一色ぬり,基本,●,
        先だけ白,＋600円,◓,accent
        水玉,1本 200円,⁘,accent
        マーブル,1本 300円,≋,
        小さな花,1本 400円,✿,
        石をのせる,1つ 100円,◇,
    - kind: pairs
      items[4]{label,value,look}:
        一色ぬり 10本,"5,500 円",
        先だけ白,600 円,
        水玉 左右の薬指,400 円,
        合計（約90分）,"6,500 円",total
    - kind: chip
      text: ♡ とっておく
    - kind: buttons
      items[1]{label,tone,mark}:
        この柄で空きを見る,accent,cursor
~~~

---

**🏋️ 筋トレの記録**
セットごとの重りと回数の表。間に休けいの残り秒が大きく出る

~~~toon
ui-mock:
  title: 筋トレのセット記録
  chrome: phone
  theme: dark
  window_title: トレーニング　1月19日（火）
  parts[8]:
    - kind: breadcrumb
      items[3]: 上半身の日,3種目め,ベンチプレス
    - kind: cells
      look: grid
      header: true
      rows[5]:
        - [4]: セット,重り,回数,印
        - [4]: 1,40 kg,10 回,✓
        - [4]: 2,40 kg,10 回,✓
        - [4]: 3,45 kg,8 回,つぎ
        - [4]: 4,45 kg,8 回,・
      chosen[1]: つぎ
    - kind: text
      text: "休けい 0:45"
      look: display
    - kind: progress
      text: 90秒の休けい
      value: 50
    - kind: buttons
      items[3]{label,tone,mark}:
        −15秒,neutral,
        ＋15秒,neutral,
        もう始める,success,cursor
    - kind: divider
      text: 重り×回数
    - kind: stats
      items[3]{label,value}:
        ここまで,800 kg
        4セットで,"1,520 kg"
        前回,"1,440 kg"
    - kind: input
      leading: ✎
      text: ひとこと（肩を下げる）
~~~

---

**⌚ ランニングの腕時計**
走りながら読む数字は1つだけ大きく、残りは小さな明細にする

~~~toon
ui-mock:
  title: ランニング中の腕時計
  chrome: watch
  theme: dark
  parts[5]:
    - kind: text
      text: 公園 1周650m・8周目おわり
      look: muted
    - kind: text
      text: 5.20 km
      look: display
    - kind: pairs
      items[3]{label,value}:
        時間,"31:12"
        1kmあたり,"6:00"
        歩数／分,"172"
    - kind: progress
      text: 10周まで
      value: 80
    - kind: buttons
      items[2]{label,tone}:
        ⏸,warning
        ⚑ 周,info
~~~

---

**🌙 睡眠の記録**

昨夜の就寝と起床、眠りの深さの帯、1週間の寝た時間の帯、早い日と遅い日、目ざめの評価、通知を止める切り替え

~~~toon
ui-mock:
  title: 睡眠の記録
  chrome: phone
  theme: dark
  window_title: ねむりの記録
  parts[9]:
    - kind: appbar
      title: 昨夜の睡眠
      leading: ‹
      actions[1]: ⋯
    - kind: stats
      items[3]{label,value}:
        就寝,"23:40"
        起床,"06:35"
        時間,6時間55分
    - kind: text
      text: 眠りの深さ（左が就寝、右が起床）
      look: muted
    - kind: bars
      items[7]{label,note,from,value,tone}:
        浅い,"23:40",0,14,info
        深い,"00:40",14,22,accent
        浅い,"02:10",36,16,info
        夢を見る,"03:15",52,12,success
        深い,"04:05",64,10,accent
        浅い,"04:45",74,20,info
        目が覚めた,"06:10",94,6,warning
    - kind: text
      text: 1月11日〜17日　左はし 21時・まん中 3時・右はし 9時
      look: muted
    - kind: bars
      items[7]{label,note,from,value,tone}:
        月,"7:30",17,62,info
        火,"7:00",21,58,info
        水,"6:00",29,50,info
        木,"7:00",17,58,info
        金,"6:00",33,50,info
        土,"7:30",25,62,accent
        日,"8:00",12,67,accent
    - kind: pairs
      items[3]{label,value,look}:
        いちばん早く寝た日,"日 22:30",""
        いちばん遅く寝た日,"金 1:00",""
        7日の合計,49時間,total
    - kind: rating
      text: けさの目ざめ
      value: 4
    - kind: toggle
      text: 22時から通知を止める
      on: true
~~~
---
**👆 睡眠の記録**

動くところ: スイッチで出し分ける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: ☾ 睡眠の記録
    blocks[6]:
      - type: stats
        items[3]:
          - [2]: 就寝,"23:40"
          - [2]: 起床,"06:35"
          - [2]: 時間,6時間55分
      - type: progress
        label: 深い眠り 2時間13分
        value: 32
        maximum: 100
      - type: progress
        label: 浅い眠り 3時間27分
        value: 50
        maximum: 100
      - type: progress
        label: 夢を見る眠り 50分
        value: 12
        maximum: 100
      - type: table
        caption: 最近の記録
        headers[3]: 日付,就寝,時間
        rows[3]:
          - [3]: 12/27,"23:40",6時間55分
          - [3]: 12/26,"00:10",6時間20分
          - [3]: 12/25,"23:05",7時間30分
      - type: switch
        label: ⏰ めざまし
        blocks[1]{type,text}:
          text,あす 06:30 に鳴ります。
        off[1]{type,text,muted}:
          text,めざましはオフです。,true
~~~

---

**📔 気分の日記**
ひと月の暦がそのまま顔で埋まる。きょうの顔を押すと1ます増える

~~~toon
ui-mock:
  title: 気分の日記の暦
  chrome: window
  window_title: 気分の日記　2026年11月
  parts[6]:
    - kind: cells
      header: true
      rows[6]:
        - [7]: 日,月,火,水,木,金,土
        - [7]: 1 😊,2 😐,3 😊,4 😴,5 😐,6 😊,7 😊
        - [7]: 8 😊,9 😢,10 😐,11 😊,12 😊,13 😴,14 😊
        - [7]: 15 😐,16 😐,17 😊,18 😊,19 😢,20 😊,21 😊
        - [7]: 22 😊,23 😊,24 😴,25 😐,26 ✎,27,28
        - [7]: 29,30,"","","","",""
      chosen[1]: 26 ✎
      off[4]: 27,28,29,30
    - kind: text
      text: 26日（木）は、どんな日でしたか
      look: heading
    - kind: cells
      look: keys
      rows[1]:
        - [4]: 😊,😐,😴,😢
    - kind: field
      label: ひとこと（書かなくてもよい）
      text: 帰り道の落ち葉がいい音だった
    - kind: divider
      text: 25日ぶんの顔
    - kind: stats
      items[4]{label,value}:
        😊,"14"
        😐,"6"
        😴,"3"
        😢,"2"
~~~

---

**🐈 ペット手帳**
顔の線画と札で「どの子か」を示し、予防接種や手入れは縦の経過で追う

~~~toon
ui-mock:
  title: ペット手帳
  chrome: phone
  theme: light
  window_title: うちの子手帳（見本）
  parts[8]:
    - kind: image
      text: こむぎ（ねこ・3歳）
      lines[9]:
        - [26]: 4,4,2,10,3,20,7,15,10,16,14,16,17,15,21,20,22,10,20,4,16,1,8,1,4,4
        - [6]: 11,8,13,8,12,7
        - [4]: 12,7,12,5
        - [8]: 9,5,10,4,11,4,12,5
        - [8]: 12,5,13,4,14,4,15,5
        - [4]: 5,7,-2,8
        - [4]: 5,6,-2,5
        - [4]: 19,6,26,5
        - [4]: 19,7,26,8
      dots[2]:
        - [3]: 8,11,1
        - [3]: 16,11,1
    - kind: chip
      text: 茶トラ
    - kind: chip
      text: 室内
    - kind: chip
      text: 袋の音に弱い
    - kind: divider
      text: これまでと、これから
    - kind: timeline
      items[5]{time,text,note,state}:
        2026-04-11,予防接種,見本ワクチン,done
        2026-10-03,健康診断,次は来年の秋,done
        2027-01-23,爪切り,土曜に家で,now
        2027-02-06,フードを買い足す,いつもの袋,todo
        2027-04-10,予防接種,はがきが届いたら予約,todo
    - kind: divider
      text: きょうのお世話
    - kind: checklist
      items[4]{text,checked}:
        朝ごはん,true
        水をかえる,true
        トイレの砂,false
        ブラシ,false
~~~

---

**🧘 ヨガ教室の時間割**
週の時間割がそのまま予約の入口。教室の説明は下で開く

~~~toon
ui-mock:
  title: ヨガ教室の時間割
  chrome: browser
  window_title: ヨガ教室 こもれび（見本）
  parts[7]:
    - kind: select
      text: 部屋
      items[2]: 青葉台教室,すべての先生
    - kind: cells
      header: true
      rows[6]:
        - [8]: "",月,火,水,木,金,土,日
        - [8]: "7:00",朝,"",朝,"",朝,"",""
        - [8]: "10:00",いす,はじめ,いす,休,いす,親子,はじめ
        - [8]: "13:00","",ほぐし,"",休,ほぐし,ながれ,ほぐし
        - [8]: "19:00",ながれ,夜,夜,休,夜,"",""
        - [8]: "20:30",夜,"",ながれ,休,ながれ,"",""
      chosen[1]: r5c4
      off[1]: 休
      tones[3]{cell,tone}:
        はじめ,success
        いす,info
        ながれ,warning
    - kind: card
      title: "水 19:00 夜のヨガ（60分）"
      text: 照明を落として、ゆっくり伸ばす回
      note: 定員12人・残り3人
      action: 予約する
      tone: accent
    - kind: progress
      text: 申しこみ 9 / 12人
      value: 75
    - kind: accordion
      items[4]{text,open}:
        はじめ … 体が硬い人・初めての人,true
        いす … 座ったまま。ひざをつかない,false
        ながれ … 休まず続けて動く,false
        親子 … 3歳から。マットは1枚でよい,false
    - kind: checklist
      items[3]{text,checked}:
        動きやすい服,true
        飲みもの,true
        マットを借りる（無料）,false
    - kind: text
      text: 木曜は休みです。10分前から部屋に入れます
      look: muted
~~~

---

**🤝 介護の連絡帳**
左に施設での1日、右に家からの返事。1枚のノートを両方で書く

~~~toon
ui-mock:
  title: 介護の連絡帳
  chrome: window
  theme: light
  window_title: デイサービス ひなた（見本）　1月21日（木）
  parts[3]:
    - kind: columns
      items[2]:
        - title: 施設から
          wide: true
          parts[2]:
            - kind: timeline
              items[7]{time,text,note,state}:
                "9:20",お迎え,笑顔であいさつ,done
                "10:00",体操,足の運動まで参加,done
                "11:00",お風呂,さっぱりしたとのこと,done
                "12:00",昼ごはん,煮魚・ほぼ全部,done
                "13:30",折り紙,鶴を3羽,done
                "15:00",おやつ,みんなでお茶,done
                "16:10",お送り,玄関でご家族へ,done
            - kind: bubble
              text: 鶴の折り方を隣の方に教えていました
              reaction: 🌸
        - title: 家から
          parts[3]:
            - kind: bubble
              tone: info
              text: ゆうべはよく眠れたようです
            - kind: bubble
              tone: info
              text: 新しい上着です。名前を書きました
            - kind: checklist
              items[4]{text,checked}:
                着がえ,true
                タオル,true
                連絡帳,true
                上ばき,false
    - kind: toast
      icon: 👟
      tone: warning
      text: 上ばきが入っていませんでした。施設のものをお貸ししました
    - kind: input
      leading: ✎
      text: 返事を書く（次は 1月25日 月曜）
~~~
---
**💇 美容院の予約**

メニュー、日、担当者の空いている時間を順に選ぶ

~~~toon
ui-mock:
  title: 美容院の予約
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ‹
      title: ヘアサロンこもれび
      actions[1]: ☎
    - kind: stepper
      selected: 2
      items[3]: メニュー,日時,確認
    - kind: checklist
      items[3]{text,checked}:
        "カット 4,400円",true
        "カラー 6,600円",true
        "トリートメント 2,200円",false
    - kind: tabs
      look: segments
      selected: 2
      items[4]: 16金,17土,18日,19月
    - kind: cells
      look: keys
      rows[4]:
        - [4]: "10:00","10:30","11:00","11:30"
        - [4]: "13:00","13:30","14:00","14:30"
        - [4]: "15:00","15:30","16:00","16:30"
        - [4]: "17:00","17:30","18:00","18:30"
      chosen[1]: "13:30"
      off[6]: "10:00","10:30","14:00","14:30","16:30","17:00"
    - kind: card
      title: 担当 佐藤さん
      text: ショートとカラーが得意です
      note: 線で消した時間は満席
      action: 変える
    - kind: pairs
      items[4]{label,value,look}:
        カットとカラー,"11,000円",
        指名料,550円,
        所要時間,2時間,muted
        合計,"11,550円",total
    - kind: buttons
      items[1]{label,tone,mark}:
        確認へ進む,accent,cursor
~~~
---
**👆 美容院の予約**

動くところ: 選ぶと数と合計が変わる・タブで切り替える・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 💇 美容院の予約
    blocks[3]:
      - type: stepper
        label: 予約の流れ
        current: 2
        steps[3]{label,note}:
          メニュー,カットとカラー
          日時,空いている時間を選ぶ
          確認,
      - type: tally
        label: 💇 メニュー
        unit: 円
        note: 店も値段も架空の見本です。予約は送られません
        items[5]{icon,text,note,value,count,off}:
          ✂️,カット,約60分,4400,1,
          🎨,カラー,約60分,6600,1,
          🧴,トリートメント,約20分,2200,,
          🌀,パーマ,きょうは受け付けていません,8800,,true
          🙋,佐藤さんを指名,指名料,550,1,
      - type: tabs
        look: segments
        tabs[3]:
          - label: 16 金
            blocks[1]:
              - type: tally
                label: 🕐 16日の時間
                look: cells
                columns: 4
                note: 薄い時間は満席
                items[8]{text,count,off}:
                  "10:00",,true
                  "11:00",,
                  "13:00",,true
                  "14:00",,true
                  "15:00",,true
                  "16:00",,true
                  "17:30",,
                  "18:30",,true
          - label: 17 土
            blocks[1]:
              - type: tally
                label: 🕐 17日の時間
                look: cells
                columns: 4
                note: 薄い時間は満席
                items[16]{text,count,off}:
                  "10:00",,true
                  "10:30",,true
                  "11:00",,
                  "11:30",,
                  "13:00",,
                  "13:30",1,
                  "14:00",,true
                  "14:30",,true
                  "15:00",,
                  "15:30",,
                  "16:00",,
                  "16:30",,true
                  "17:00",,true
                  "17:30",,
                  "18:00",,
                  "18:30",,
          - label: 18 日
            blocks[1]:
              - type: notice
                tone: warn
                title: 満席
                text: この日は空きがありません。
~~~
---
**🪪 デジタル診察券**

バーコード、受付番号、前に待っている人数

~~~toon
ui-mock:
  title: デジタル診察券
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ☰
      title: 診察券
      actions[1]: 🔔
    - kind: card
      title: こもれびクリニック
      text: 診察券番号 000-0000・山田 太郎 様
      note: 内科
      tone: info
    - kind: barcode
      text: 受付機にかざしてください（見本）
    - kind: text
      text: 42番
      look: display
    - kind: stats
      items[3]{label,value}:
        診察中,38番
        あと,4人
        目安,約20分
    - kind: progress
      text: 順番まで
      value: 70
    - kind: rows
      items[3]{text,icon,note}:
        次の予約,📅,"1/30 9:30"
        会計の履歴,🧾,3件
        問診票を書く,✎,未記入
    - kind: nav
      selected: 1
      items[4]{label,icon}:
        診察券,🪪
        予約,📅
        順番,⏳
        設定,⚙
~~~
---
**👆 デジタル診察券**

本物の部品で並べた画面

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🪪 デジタル診察券
    blocks[4]:
      - type: card
        title: こもれびクリニック
        text: 診察券番号 000-0000・山田 太郎 様
        note: 内科
      - type: stats
        items[3]:
          - [2]: 受付番号,"42"
          - [2]: 診察中,"38"
          - [2]: あと,4人
      - type: progress
        shape: ticks
        label: 順番まで
        value: 38
        maximum: 42
      - type: list
        items[3]{icon,text,note,href}:
          📅,次の予約,"1/30 9:30",
          🧾,会計の履歴,3件,
          ✎,問診票を書く,未記入,
~~~
---
**💊 おくすり手帳**

記録などのタブ、日付と薬局、薬のカード、1週間の飲んだ印の升目とここまでの数、今日のチェック、薬局からのお知らせ

~~~toon
ui-mock:
  title: おくすり手帳
  chrome: phone
  theme: light
  parts[10]:
    - kind: appbar
      title: おくすり手帳
      leading: ☰
      actions[2]: 🔍,⋯
    - kind: tabs
      items[3]: 記録,きょう,薬局
      selected: 1
    - kind: divider
      text: 2027年1月9日・こもれび薬局
    - kind: card
      text: 14日分
      note: 内科
      title: ミカリン錠（架空）
      tone: neutral
    - kind: card
      text: 1本
      note: 眼科
      title: ソラミント点眼液（架空）
      tone: neutral
    - kind: cells
      rows[5]:
        - [8]: "",月,火,水,木,金,土,日
        - [8]: 朝,✓,✓,✓,✓,・,・,・
        - [8]: 昼,✓,✓,✓,✓,・,・,・
        - [8]: 夕,✓,抜け,✓,いま,・,・,・
        - [8]: 夜,✓,✓,✓,・,・,・,・
      header: true
      chosen[1]: いま
      off: []
      tones[2]{cell,tone}:
        ✓,success
        抜け,danger
    - kind: progress
      text: ここまで 14回のうち 13回
      value: 93
    - kind: checklist
      items[3]{text,checked}:
        朝の分を記録,true
        昼の分を記録,true
        夜の分を記録,false
    - kind: accordion
      items[2]{text,open}:
        薬局からのお知らせ,false
        アレルギーの記録,false
    - kind: fab
      icon: ▣
      label: 読み取る
      tone: accent
~~~
---
**👆 おくすり手帳**

動くところ: タブで切り替える・印を付ける・開け閉めする

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 💊 おくすり手帳
    blocks[1]:
      - type: tabs
        tabs[3]:
          - label: 📖 記録
            blocks[2]:
              - type: table
                caption: もらった薬（名前は架空）
                headers[3]: 日付,名前,日数
                rows[3]:
                  - [3]: 1/9,ミカリン錠,14日分
                  - [3]: 1/9,ソラミント点眼液,1本
                  - [3]: 12/12,ユズノール顆粒,7日分
              - type: accordion
                items[2]{text,note,open}:
                  薬局からのお知らせ,年始は1月4日から開きます。,
                  アレルギーの記録,記録はありません。,
          - label: ☑ きょう
            blocks[1]:
              - type: checklist
                title: きょうの記録
                items[3]{text,checked,note}:
                  朝の分を記録,true,"7:30"
                  昼の分を記録,true,"12:40"
                  夜の分を記録,,
          - label: 🏪 薬局
            blocks[1]:
              - type: kv
                rows[3]:
                  - [2]: かかりつけ,こもれび薬局
                  - [2]: 電話,000-0000-0000
                  - [2]: 営業,"9:00 から 18:30"
~~~
---
**👣 歩数の記録**

数字のタイル、週の棒グラフ、日・週・月の切り替え

~~~toon
ui-mock:
  title: 歩数の記録
  chrome: phone
  theme: light
  parts[7]:
    - kind: statusbar
      time: "07:42"
      icons[3]: 📶,🛜,🔋
    - kind: appbar
      leading: ☰
      title: 歩数
      actions[1]: 📅
    - kind: tabs
      look: segments
      selected: 2
      items[3]: 日,週,月
    - kind: stats
      items[3]{label,value}:
        今日,"6,214"
        距離,4.1km
        階段,"8"
    - kind: bars
      items[6]{label,value,note,tone}:
        月,81,"8,120",
        火,65,"6,480",
        水,100,"10,032",success
        木,84,"8,406",
        金,50,"4,950",warning
        土（今日）,62,"6,214",accent
    - kind: rows
      items[3]{text,icon,note}:
        朝の散歩,🚶,"2,104歩"
        通勤,🚉,"3,020歩"
        買い物,🛒,"1,090歩"
    - kind: nav
      selected: 1
      items[4]{label,icon}:
        歩数,👣
        記録,☰
        なかま,웃
        設定,⚙
~~~
---
**👆 歩数の記録**

動くところ: タブで切り替える

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 👣 歩数の記録
    blocks[1]:
      - type: tabs
        look: segments
        tabs[3]:
          - label: 日
            blocks[2]:
              - type: stats
                items[3]:
                  - [2]: 今日,"6,214"
                  - [2]: 距離,4.1km
                  - [2]: 階段,8
              - type: list
                items[3]{icon,text,note}:
                  🚶,朝の散歩,"2,104歩"
                  🚉,通勤,"3,020歩"
                  🛒,買い物,"1,090歩"
          - label: 週
            blocks[6]:
              - type: progress
                label: 月 8,120歩
                value: 8120
                maximum: 10000
              - type: progress
                label: 火 6,480歩
                value: 6480
                maximum: 10000
              - type: progress
                label: 水 10,032歩（目標に届いた）
                value: 10000
                maximum: 10000
              - type: progress
                label: 木 8,406歩
                value: 8406
                maximum: 10000
              - type: progress
                label: 金 4,950歩
                value: 4950
                maximum: 10000
              - type: progress
                label: 土 6,214歩（今日）
                value: 6214
                maximum: 10000
          - label: 月
            blocks[1]:
              - type: stats
                items[2]:
                  - [2]: 今月の合計,"186,420"
                  - [2]: 記録した日,26
~~~
---
**🧘 瞑想タイマー**

落ち着いた絵、長さのスライダー、音の選択、始めるボタン

~~~toon
ui-mock:
  title: 瞑想タイマー
  chrome: phone
  theme: dark
  parts[7]:
    - kind: appbar
      leading: ‹
      title: しずかな時間
      actions[1]: ♪
    - kind: image
      art: ◯
      text: 息を吸って、ゆっくり吐く
    - kind: text
      text: "10:00"
      look: display
    - kind: slider
      text: 長さ（分）
      value: 10
    - kind: radio
      selected: 2
      items[4]: 無音,雨,波,鈴
    - kind: buttons
      items[2]{label,tone,mark}:
        ▶ はじめる,accent,cursor
        ↺ リセット,neutral,
    - kind: toast
      icon: ☾
      tone: info
      text: 終わりに鈴が1回鳴ります
~~~
---
**🍱 食事の記録一覧**

食事ごとに食べたものを並べ、写真と追加の欄を添える

~~~toon
ui-mock:
  title: 食事の記録一覧
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ‹
      title: 12月28日（月）
      actions[2]: 📅,🔍
    - kind: tabs
      look: segments
      selected: 1
      items[4]: 朝,昼,夜,間食
    - kind: rows
      items[3]{text,icon,note}:
        トーストと目玉焼き,🍞,"07:10"
        ヨーグルト,🥛,"07:15"
        コーヒー,☕,"07:20"
    - kind: gallery
      columns: 3
      items[3]{title,note,art,tone}:
        朝,3品,🍳,info
        昼,2品,🍱,success
        夜,未記録,🍽,neutral
    - kind: input
      leading: ＋
      text: 食べたものを書く
      trailing: 📷
    - kind: divider
      text: きのうの記録
    - kind: rows
      items[2]{text,icon,note}:
        焼き魚定食,🐟,夜
        みかん,🍊,間食
~~~
---
**👆 食事の記録一覧**

動くところ: タブで切り替える

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🍽 食事の記録一覧
    blocks[1]:
      - type: tabs
        look: segments
        tabs[4]:
          - label: 朝
            blocks[1]:
              - type: list
                items[3]{icon,text,note}:
                  🍞,トーストと目玉焼き,"07:10"
                  🥛,ヨーグルト,"07:15"
                  ☕,コーヒー,"07:20"
          - label: 昼
            blocks[1]:
              - type: list
                items[2]{icon,text,note}:
                  🍱,のり弁当,"12:20"
                  🍵,緑茶,"12:25"
          - label: 夜
            blocks[1]:
              - type: text
                text: まだ記録がありません。
                muted: true
          - label: 間食
            blocks[1]:
              - type: list
                items[1]{icon,text,note}:
                  🍊,みかん,"15:30"
~~~
---
**✅ 習慣トラッカー**

1 週間の印の升目、今日のチェック、続いた日数

~~~toon
ui-mock:
  title: 習慣トラッカー
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ☰
      title: 今日の習慣
      actions[1]: ＋
    - kind: cells
      look: grid
      header: true
      rows[5]:
        - [8]: 今週,月,火,水,木,金,土,日
        - [8]: ストレッチ,●,●,●,○,●,●,""
        - [8]: 読書,●,○,●,●,●,○,""
        - [8]: 水を飲む,●,●,●,●,●,●,""
        - [8]: 片づけ,○,●,○,●,○,●,""
      chosen[3]: r2c7,r4c7,r5c7
      tones[1]{cell,tone}:
        ●,success
    - kind: checklist
      items[4]{text,checked}:
        ストレッチ 5分,true
        読書 10ページ,false
        水を飲む,true
        机を片づける,true
    - kind: progress
      text: 今日 3 / 4
      value: 75
    - kind: chip
      text: 🔥 12日つづいています
    - kind: chip
      text: ⏰ 21時に知らせる
    - kind: nav
      selected: 1
      items[3]{label,icon}:
        今日,☑
        ふりかえり,▦
        設定,⚙
~~~
---
**👆 習慣トラッカー**

動くところ: 印を付ける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: ☑ 習慣トラッカー
    blocks[4]:
      - type: checklist
        title: 今日の習慣
        items[4]{text,checked,note}:
          ストレッチ 5分,true,朝
          読書 10ページ,,夜
          水を飲む,true,
          机を片づける,true,
      - type: progress
        shape: waffle
        label: 今週つけたしるし
        value: 17
        maximum: 24
      - type: badges
        items[2]:
          - 🔥 12日つづいています
          - ⏰ 21時に知らせる
      - type: table
        caption: 今週のしるし
        headers[4]: 習慣,月〜水,木〜土,数
        rows[4]:
          - [4]: ストレッチ,●●●,○●●,5
          - [4]: 読書,●○●,●●○,4
          - [4]: 水を飲む,●●●,●●●,6
          - [4]: 片づけ,○●○,●○●,3
~~~
---
**🐕 ペットの世話当番**

ペットのカード、今日の世話のチェック、だれが何をしたか

~~~toon
ui-mock:
  title: ペットの世話当番
  chrome: phone
  theme: light
  parts[6]:
    - kind: appbar
      leading: ☰
      title: むぎ（柴・3歳）
      avatar: 🐕
      actions[1]: 🔔
    - kind: card
      title: 次の予定
      text: 夕方の散歩 17:00 ごろ
      note: 当番 はると
      action: 交代する
      tone: info
    - kind: checklist
      items[5]{text,checked}:
        朝ごはん,true
        朝の散歩,true
        水の交換,true
        夕方の散歩,false
        ブラッシング,false
    - kind: timeline
      items[5]{time,text,note,state}:
        "07:05",朝ごはんをあげた,母,done
        "07:40",朝の散歩 25分,父,done
        "12:10",水を替えた,はると,done
        "17:00",夕方の散歩,はると,now
        "20:00",ブラッシング,まだ決まっていない,todo
    - kind: toast
      icon: 🦴
      tone: success
      text: 水の交換を記録しました
    - kind: nav
      selected: 1
      items[4]{label,icon}:
        今日,🐾
        記録,☰
        当番表,📅
        家族,웃
~~~
---
**👆 ペットの世話当番**

動くところ: 印を付ける・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🐕 ペットの世話当番
    blocks[4]:
      - type: card
        title: 次の予定
        text: 夕方の散歩 17:00 ごろ
        note: 当番 はると
      - type: checklist
        title: 今日の世話
        items[5]{text,checked,note}:
          朝ごはん,true,母
          朝の散歩,true,父
          水の交換,true,はると
          夕方の散歩,,はると
          ブラッシング,,
      - type: stepper
        look: timeline
        label: きょうの流れ
        current: 4
        steps[5]{time,label,note}:
          "07:05",🍚 朝ごはんをあげた,母
          "07:40",🐾 朝の散歩 25分,父
          "12:10",💧 水を替えた,はると
          "17:00",🐾 夕方の散歩,はると
          "20:00",🪮 ブラッシング,まだ決まっていない
      - type: notice
        tone: info
        title: 記録しました
        text: 水の交換を記録しました。
~~~
:::
::::

## 🏛 役所・防災・地域の暮らし

- 👆 持ち出し袋の重さ・ごみの分け方を絞る・引っ越しの手続き 時期べつ・行政手続きのオンライン申請・防災速報・粗大ごみの申込確認・町内会の回覧板
- 🖼 ごみの収集カレンダー・ごみの分別検索・避難所の混み具合・緊急のお知らせ（訓練）・停電・断水の状況・川の水位・持ち出し袋のチェック・窓口の番号発券機・窓口の呼び出し表示・申請の進み具合・必要な書類の案内・公共施設の予約・図書館の検索結果・図書館の利用カード・回覧板・引っ越しの手続き一覧・水道メーターの検針票・投票所の混雑・保育園の空き状況・行政手続きのオンライン申請・防災速報・粗大ごみの申込確認・町内会の回覧板

::::details 🏛 役所・防災・地域の暮らし（絵 23・動く版 7）
:::samples 🏛 役所・防災・地域の暮らし（絵 23・動く版 7）
**👆 持ち出し袋の重さ**

入れる物と数を選ぶと、個数と袋の重さ（g）が変わる

~~~toon
blocks[2]:
  - type: tally
    label: 🎒 袋に入れる物
    unit: g
    note: 重さは見本。家にある物を量って見くらべる
    items[11]{icon,text,note,value,most,count}:
      💧,水 500 ml,1本,520,9,3
      🥫,缶づめパン,1缶,150,6,2
      🍫,ようかん,1本,60,9,4
      🚽,携帯トイレ,1回分,40,9,5
      🔦,手回しライト,ラジオつき,300,,1
      🔋,充電用の電池,線もいっしょに,200,,1
      🧤,軍手,1組,50,4,1
      🧥,雨具,上下,400,2,1
      🧻,ぬれタオル,1袋,180,3,1
      🩹,ばんそうこう・マスク,小袋に,80,,
      🧸,子どもの気晴らし,本や小さなおもちゃ,250,,
  - type: accordion
    items[2]:
      - text: ⚖️ 重すぎたら
        note: 減らす順の例
        blocks[1]:
          - type: list
            items[3]{icon,text,note}:
              💧,水を家族の袋に分ける,いちばん重いのはたいてい水
              🏠,すぐ使わない物は家に置く,落ち着いてから取りに戻る分
              🚶,背負って階段を歩いてみる,無理なく歩けるかを自分で決める
      - text: 📦 詰める順
        note: 背負いやすくする
        blocks[1]:
          - type: list
            items[3]{icon,text,note}:
              ⬇️,下 — 軽くてかさばる物,雨具・ぬれタオル
              🎒,背中側 — 重い物,水・缶づめ
              ⬆️,上と外側 — すぐ使う物,ライト・軍手
~~~

---

**👆 ごみの分け方を絞る**

分け方の札を選ぶと、その品物だけが残って件数が変わる

~~~toon
blocks[2]:
  - type: filter
    label: 🗑️ 青葉市の分け方（見本）
    tags[6]: 🔥 燃やす,♻️ 資源,🧴 プラ,🔩 燃やさない,⚠️ 危険,🛋️ 粗大
    items[16]{icon,text,note,value,tags}:
      🪟,カーテン,50 cm 以下に切る,月・木,🔥 燃やす
      🍕,油のついた紙箱,小さくたたむ,月・木,🔥 燃やす
      🧸,ぬいぐるみ,電池は先に外す,月・木,🔥 燃やす
      🥛,紙パック,洗って開いて乾かす,第2・4金,♻️ 資源
      📰,新聞・雑誌,ひもで十字にしばる,第2・4金,♻️ 資源
      🍾,ジャムのびん,ふたを外してすすぐ。金属のふたは燃やさない,第2・4金,♻️ 資源|🔩 燃やさない
      🥤,ペットボトル,本体は資源。ふたとラベルはプラ,第2・4金,♻️ 資源|🧴 プラ
      🥡,弁当の容器,軽くすすぐ,水,🧴 プラ
      🛍️,お菓子の袋,くずを落とす,水,🧴 プラ
      🍳,フライパン,袋に入れる,第1火,🔩 燃やさない
      ☂️,傘,はみ出しても1本なら可,第1火,🔩 燃やさない
      🍽️,割れた皿,紙で包んで「われもの」と書く,第1火,🔩 燃やさない
      🔋,乾電池,透明の袋に入れる,第1火に別の袋で,⚠️ 危険
      🧯,カセットボンベ,必ず使い切る,第1火に別の袋で,⚠️ 危険
      🚲,自転車,申し込みが必要,申し込み制,🛋️ 粗大
      🗄️,カラーボックス,申し込みが必要,申し込み制,🛋️ 粗大
  - type: notice
    tone: warn
    title: 見本の決まり
    text: 青葉市は架空の町です。分け方と曜日は町ごとに違います
~~~

---

**👆 引っ越しの手続き 時期べつ**

時期を押すとその頃の手続きに切り替わり、済んだ物に印を付けると数が増える

~~~toon
blocks[2]:
  - type: tabs
    id: moving-when
    look: segments
    tabs[4]:
      - label: 1か月前
        blocks[1]:
          - type: checklist
            title: 📦 1か月前まで
            items[5]{text,note,checked}:
              いまの部屋の解約を伝える,契約書で期限を見る,true
              運ぶ会社を決める,見積もりを見くらべる,true
              ネット回線の移転,工事の日が要ることがある,
              転校の相談,学校と新しい町の両方へ,
              粗大ごみの申し込み,日にちが埋まりやすい,
      - label: 1週間前
        blocks[1]:
          - type: checklist
            title: 📮 1週間前まで
            items[5]{text,note}:
              転出届,同じ市の中の引っ越しなら要らない
              電気・ガス・水道の連絡,止める日と始める日
              郵便の転送,前の住所に届く分を新しい家へ
              図書館の本を返す,貸出カードも忘れずに
              冷蔵庫の中を減らす,前の日には空にする
      - label: 当日
        blocks[1]:
          - type: checklist
            title: 🚚 当日
            items[5]{text,note}:
              部屋の写真を撮る,前の家も新しい家も
              メーターの数字をひかえる,電気・ガス・水道
              鍵を返す,本数を数える
              ガスの立ち会い,新しい家で待つ人を決めておく
              すぐ使う箱を開ける,カーテン・寝具・手ふき紙
      - label: 引っ越したあと
        blocks[1]:
          - type: checklist
            title: 🏠 引っ越したあと
            items[5]{text,note}:
              転入届,本人確認の書類を持って窓口へ
              免許証などの住所,転入届のあとに
              銀行・保険・勤め先の住所,届いた郵便を見て抜けを探す
              ごみの日の表をもらう,町ごとに分け方が違う
              近所の避難所を見ておく,歩いて行ってみる
  - type: notice
    text: 見本の一覧です。実際の期限と持ち物は、役所や契約書で確かめてください
~~~

---

**🗓 ごみの収集カレンダー**
月の暦のますに収集の種類を1文字で書き込み、下に1文字の意味を並べる。

~~~toon
ui-mock:
  title: ごみの収集カレンダー
  chrome: phone
  window_title: 青葉市 ごみ収集（見本）
  parts[9]:
    - kind: select
      text: 2027年2月
      items[1]: ひかり台3丁目
    - kind: cells
      header: true
      rows[6]:
        - [7]: 日,月,火,水,木,金,土
        - [7]: "","1燃","2不","3プ","4燃",5,6
        - [7]: 7,"8燃",9,"10プ","11燃","12資",13
        - [7]: 14,"15燃",16,"17プ","18燃",19,20
        - [7]: 21,"22燃",23,"24プ","25燃","26資",27
        - [7]: 28,"","","","","",""
      chosen[1]: r3c4
      tones[15]{cell,tone}:
        r2c2,accent
        r2c5,accent
        r3c2,accent
        r3c5,accent
        r4c2,accent
        r4c5,accent
        r5c2,accent
        r5c5,accent
        r2c4,info
        r3c4,info
        r4c4,info
        r5c4,info
        r3c6,success
        r5c6,success
        r2c3,warning
    - kind: chip
      text: 燃 燃やすごみ 月・木
    - kind: chip
      text: プ プラスチック 水
    - kind: chip
      text: 資 びん・缶・古紙 第2・4金
    - kind: chip
      text: 不 燃やさないごみ 第1火
    - kind: card
      title: きょう 10日（水）はプラスチック
      text: 朝8時までに出してください。軽くすすいでから
      note: 11日（木・祝）も収集します
      tone: info
    - kind: toggle
      text: 前の日の夜8時に知らせる
      on: true
    - kind: text
      text: 見本の日程です。実際の収集日ではありません
      look: muted
~~~

---

**🔍 ごみの分別検索**
五十音のボタンで頭文字を選び、出し方を「品物・分け方・ひとこと」の表で引く。

~~~toon
ui-mock:
  title: ごみの分別検索
  chrome: browser
  window_title: 青葉市 分別辞典（見本）
  parts[6]:
    - kind: input
      leading: 🔍
      text: 品物の名前（例 フライパン）
      trailing: ✕
    - kind: cells
      look: keys
      rows[2]:
        - [5]: あ,か,さ,た,な
        - [5]: は,ま,や,ら,わ
      chosen[1]: か
    - kind: text
      text: 「か」で始まる品物 6件
      look: heading
    - kind: table
      rows[7]:
        - [3]: 品物,分け方,出し方のひとこと
        - [3]: カーテン,燃やす,50 cm 以下に切る
        - [3]: 傘,燃やさない,はみ出しても1本なら可
        - [3]: カセットボンベ,危険,必ず使い切る・別の袋で
        - [3]: 紙パック,資源,洗って開いて乾かす
        - [3]: カラーボックス,粗大,申し込みが必要
        - [3]: 乾電池,危険,透明の袋に入れる
    - kind: toast
      icon: 🔋
      tone: warning
      text: 充電できる電池は袋に入れず、回収箱へ
    - kind: text
      text: 見本の決まりです。分け方は町ごとに違います
      look: muted
~~~

---

**🏫 避難所の混み具合**
避難所ごとの埋まり具合を横棒で比べ、下の ○− の表で使える設備を見くらべる。

~~~toon
ui-mock:
  title: 避難所の混み具合
  chrome: phone
  theme: dark
  window_title: 【訓練】避難所
  parts[6]:
    - kind: toast
      icon: ⚠
      tone: warning
      text: これは訓練の画面です。避難所は開いていません
    - kind: stats
      items[3]{label,value}:
        開設,5か所
        避難した人,431人
        入れる残り,419人
    - kind: bars
      items[5]{label,from,value,note,tone}:
        北公民館,0,100,40/40人 満員,danger
        中央小 体育館,0,93,186/200人,warning
        福祉会館,0,55,33/60人,info
        青葉中 体育館,0,40,120/300人,success
        南小 体育館,0,21,52/250人,success
    - kind: cells
      look: grid
      header: true
      rows[6]:
        - [5]: 避難所,ペット,車いす,授乳室,充電
        - [5]: 北公民館,−,○,−,○
        - [5]: 中央小,○,○,−,○
        - [5]: 福祉会館,−,○,○,○
        - [5]: 青葉中,○,○,−,−
        - [5]: 南小,○,−,○,○
      tones[1]{cell,tone}:
        ○,success
    - kind: buttons
      items[2]{label,tone,mark}:
        空きの多い順,neutral,
        近い所へ案内,accent,cursor
    - kind: text
      text: 10:20 現在（10分ごとに更新）
      look: muted
~~~

---

**🚨 緊急のお知らせ（訓練）**
鍵のかかった画面いっぱいに届く知らせ。大きな時刻の下に、訓練だと繰り返す札が1枚だけ。

~~~toon
ui-mock:
  title: 緊急のお知らせ（訓練）
  chrome: phone
  theme: dark
  window_title: 【訓練】
  parts[7]:
    - kind: statusbar
      time: 青葉市 防災訓練
      icons[3]: 📶,🔒,🔋
    - kind: text
      text: "10:00"
      look: display
    - kind: text
      text: 3月7日（日）
      look: muted
    - kind: card
      title: 【訓練】緊急のお知らせ
      text: これは訓練です。実際の災害ではありません。高い所へ逃げる練習をします
      note: 青葉市（架空の町） いま
      tone: danger
    - kind: buttons
      items[2]{label,tone,mark}:
        訓練だと分かった,accent,cursor
        避難先を見る,neutral,
    - kind: divider
      text: ほかの通知 1件
    - kind: rows
      items[1]{text,icon,note}:
        きょうは防災訓練の日です,🏫,9:30
~~~

---

**🔌 停電・断水の状況**
町の並びをそのまま、ますの地図にする。止まっている町は赤で ✕、直している町は黄で 🔧 が付く。

~~~toon
ui-mock:
  title: 停電・断水の状況
  chrome: browser
  window_title: 青葉市 ライフライン（訓練）
  parts[7]:
    - kind: tabs
      items[3]: 🔌 停電,🚰 断水,🔥 ガス
    - kind: text
      text: 停電 730 軒
      look: display
    - kind: cells
      rows[3]:
        - [4]: 山手,北町,ひかり台,東原
        - [4]: 西町,🔧 本町,✕ 川端,青葉台
        - [4]: 緑町,🔧 港南,✕ 浜町,新田
      tones[4]{cell,tone}:
        🔧 本町,warning
        🔧 港南,warning
        ✕ 川端,danger
        ✕ 浜町,danger
    - kind: text
      text: 🔧 停電・作業中 ／ ✕ 停電・調査中 ／ 印なし 電気が来ている
      look: muted
    - kind: table
      rows[5]:
        - [4]: 町,軒数,いま,直る見込み
        - [4]: 川端,"310",調査中,まだ不明
        - [4]: 本町,"220",作業中,"14:30 ごろ"
        - [4]: 浜町,"120",調査中,まだ不明
        - [4]: 港南,"80",作業中,"13:00 ごろ"
    - kind: toast
      icon: 🧪
      tone: warning
      text: 訓練用の数字です。実際の停電ではありません
    - kind: text
      text: 切れて垂れた電線には近づかないでください
~~~

---

**🌊 川の水位**
水位計を縦に立てた図に、いまの水面と4つの基準の高さを書き込み、下に6時間の動きを線で描く。

~~~toon
ui-mock:
  title: 川の水位
  chrome: phone
  window_title: 青葉川 みなと橋（訓練）
  parts[6]:
    - kind: canvas
      tone: info
      lines[8]:
        - "4.5 |      |"
        - "4.0 |------| < はんらん危険"
        - "3.5 |------| < 避難判断"
        - "3.0 |~~~~~~| < いまの水面"
        - "2.5 |######| < はんらん注意"
        - "2.0 |######|"
        - "1.5 |######| < 水防団待機"
        - "1.0 |######|"
      text: 目盛りは m（基準の高さは見本）
    - kind: stats
      items[3]{label,value}:
        いま,3.0 m
        1時間で,＋0.4 m
        避難判断まで,0.5 m
    - kind: image
      lines[3]:
        - [14]: 0,1.2,1.5,1.3,3,1.5,4.5,1.8,6,2.2,7.5,2.6,9,3
        - [4]: 0,3.5,9,3.5
        - [4]: 0,0.8,9,0.8
      dots[1]:
        - [3]: 9,3,0.12
      labels[5]{x,y,text}:
        1.3,3.85,避難判断 3.5
        7.7,3.1,いま 3.0
        0.3,1.6,"1.2"
        0.3,0.4,"6時"
        8.7,0.4,"12時"
      text: "6:00 から 12:00 の動き（m）"
    - kind: toast
      icon: ⚠
      tone: warning
      text: 注意の高さをこえています。川に近づかないで
    - kind: tabs
      look: segments
      items[3]: 上流 山手橋,みなと橋,下流 浜橋
      selected: 2
    - kind: text
      text: 訓練用の数字です。実際の川の水位ではありません
      look: muted
~~~

---

**🎒 持ち出し袋のチェック**
袋の中身を「食べる・清潔・あかり」の3列のチェック表に分け、足りない物だけを次に買う。

~~~toon
ui-mock:
  title: 持ち出し袋のチェック
  chrome: window
  window_title: 持ち出し袋（2人分）
  parts[4]:
    - kind: progress
      text: 12個のうち 9個そろった
      value: 75
    - kind: columns
      items[3]:
        - title: 🍙 食べる・飲む
          parts[1]:
            - kind: checklist
              items[4]{text,checked}:
                水 500 ml ×6,true
                缶づめパン ×4,true
                ようかん ×4,true
                割りばし,false
        - title: 🧻 清潔
          parts[1]:
            - kind: checklist
              items[4]{text,checked}:
                携帯トイレ,true
                マスク,true
                歯ブラシ,false
                ぬれタオル,true
        - title: 🔦 あかり・電気
          parts[1]:
            - kind: checklist
              items[4]{text,checked}:
                手回しライト,true
                充電の電池,true
                乾電池 単3,false
                ラジオ,true
    - kind: divider
      text: 期限が近い順
    - kind: pairs
      items[3]{label,value,look}:
        ⚠ 缶づめパン,あと 2か月,
        ようかん,あと 1年2か月,
        水 500 ml,あと 3年,muted
~~~

---

**🎫 窓口の番号発券機**
用件の大きなボタンを押すと番号が出る機械。ボタン6つ、番号、前の人数の順。

~~~toon
ui-mock:
  title: 窓口の番号発券機
  chrome: panel
  window_title: 青葉市役所 受付（見本）
  parts[8]:
    - kind: text
      text: ご用件のボタンを押してください
      look: heading
    - kind: cells
      look: keys
      rows[3]:
        - [2]: 1 住民票,2 戸籍
        - [2]: 3 引っ越し,4 税金
        - [2]: 5 保険・年金,6 子育て
      chosen[1]: 1 住民票
    - kind: divider
      text: あなたの番号
    - kind: text
      text: "141"
      look: display
    - kind: stats
      items[2]{label,value}:
        前の人,12人
        待ち時間,約24分
    - kind: barcode
      look: qr
      text: 順番を手元で見る（見本・読めません）
    - kind: chip
      text: やさしい日本語
    - kind: chip
      text: English
~~~

---

**📺 窓口の呼び出し表示**
待合の上のモニター。左に今呼んだ番号を大きく、右に窓口ごとの状況、下に流れるお知らせ。

~~~toon
ui-mock:
  title: 窓口の呼び出し表示
  chrome: tv
  theme: dark
  parts[3]:
    - kind: columns
      items[2]:
        - title: お呼び出し中
          parts[4]:
            - kind: text
              text: "128"
              look: display
            - kind: text
              text: → 3番の窓口へ
              look: heading
            - kind: text
              text: 住民票
              look: muted
            - kind: chip
              text: 🔔 ピンポーン
        - title: "窓口のようす 10:42"
          wide: true
          parts[1]:
            - kind: cells
              look: grid
              header: true
              rows[5]:
                - [4]: 窓口,用件,番号,待ち
                - [4]: 1番,戸籍,207,2人
                - [4]: 3番,住民票,128,13人
                - [4]: 5番,税金,415,0人
                - [4]: 7番,子育て,休止中,−
              chosen[1]: 128
              off[1]: 休止中
              tones[2]{cell,tone}:
                13人,warning
                0人,success
    - kind: toast
      icon: 📢
      tone: info
      text: 過ぎた番号の人　126・204　は総合案内へお声がけください
    - kind: text
      text: 青葉市役所（見本の表示です）
      look: muted
~~~

---

**📮 申請の進み具合**
出した申請が今どこにいるかを縦の経過で追う。止まった理由と、返事の期限が真ん中に出る。

~~~toon
ui-mock:
  title: 申請の進み具合
  chrome: phone
  window_title: 申請の状況（見本）
  parts[5]:
    - kind: text
      text: 児童館の利用登録
      look: heading
    - kind: text
      text: 受付番号 見本-0000 ／ 見本 花子
      look: muted
    - kind: timeline
      items[6]{time,text,note,state}:
        2/1（月）,受け付けました,オンライン・書類3点,done
        2/3（水）,書類を確かめました,写真がぼやけていました,done
        2/9（火）,写真の出し直しを待っています,2/16（火）まで,now
        3日ほど,審査,,todo
        2/22（月）ごろ,結果のお知らせ,メールと郵便,todo
        2/26（金）ごろ,利用証を送ります,,todo
    - kind: buttons
      items[2]{label,tone,mark}:
        写真を出し直す,accent,cursor
        取り下げる,neutral,
    - kind: accordion
      items[2]{text,open}:
        出した書類を見る（3点）,false
        担当に質問する,false
~~~

---

**🧭 必要な書類の案内**
1問ずつ答えると、下の「要るもの」が答えに合わせて変わる。前の答えは明細として残る。

~~~toon
ui-mock:
  title: 必要な書類の案内
  chrome: browser
  window_title: 青葉市 もちものナビ（見本）
  parts[8]:
    - kind: breadcrumb
      items[3]: 手続き,住民票の写し,もちもの
    - kind: pairs
      items[2]{label,value,look}:
        ① だれの分ですか,同じ家の家族,
        ② どこで受け取りますか,窓口,
    - kind: text
      text: ③ 窓口に来るのはだれですか
      look: heading
    - kind: radio
      items[3]: 本人,同じ家の家族,頼まれた人（代理）
      selected: 3
    - kind: divider
      text: いまの答えで要るもの 4点
    - kind: checklist
      items[4]{text,checked}:
        来る人の本人確認の書類,true
        頼んだ人が書いた委任状,false
        手数料（見本 300 円）,false
        申請書（窓口にもあります）,false
    - kind: buttons
      items[3]{label,tone,mark}:
        ‹ 前の質問,neutral,
        次の質問 ›,accent,cursor
        ⎙ 印刷,neutral,
    - kind: text
      text: 質問 3 / 4 ・ 見本の案内です。実際の持ち物は窓口で確かめてください
      look: muted
~~~

---

**🏢 公共施設の予約**
部屋×時間帯のます目で ○ を選び、右の列で料金がすぐ足される。

~~~toon
ui-mock:
  title: 公共施設の予約
  chrome: browser
  window_title: 青葉文化センター（見本）
  parts[4]:
    - kind: tabs
      items[4]: 2/19 金,2/20 土,2/21 日,2/22 月
      selected: 2
    - kind: cells
      look: grid
      header: true
      rows[6]:
        - [5]: 部屋,9〜12,13〜15,15〜17,18〜21
        - [5]: 会議室A,満,○,○,○
        - [5]: 会議室B,○,満,満,○
        - [5]: 和室,○,○,満,休
        - [5]: 音楽室,満,満,満,○
        - [5]: 調理室,○,満,○,休
      chosen[2]: r2c3,r2c4
      off[2]: 満,休
      tones[1]{cell,tone}:
        ○,success
    - kind: columns
      items[2]:
        - title: 使い方
          parts[2]:
            - kind: field
              label: 人数
              text: 8人（定員 12人）
            - kind: toggle
              text: プロジェクターを借りる
              on: true
        - title: 2/20（土）会議室A
          parts[2]:
            - kind: pairs
              items[4]{label,value,look}:
                13〜15時,400 円,
                15〜17時,400 円,
                プロジェクター,300 円,
                合計,"1,100 円",total
            - kind: buttons
              items[1]{label,tone,mark}:
                この内容で仮予約,accent,cursor
    - kind: text
      text: ○ 空き ／ 太い枠 選んだところ ／ 満 予約ずみ ／ 休 夜は休み
      look: muted
~~~

---

**📚 図書館の検索結果**
左で館と種類を絞り、右に本の題・棚の番号・借りられるかが並ぶ。

~~~toon
ui-mock:
  title: 図書館の検索結果
  chrome: window
  window_title: 青葉市立図書館 蔵書検索（見本）
  parts[4]:
    - kind: input
      leading: 🔍
      text: 星の見方
      trailing: ✕
    - kind: text
      text: 20件のうち 1〜4件（関係の深い順）
      look: muted
    - kind: columns
      items[2]:
        - title: 絞りこむ
          parts[3]:
            - kind: checklist
              items[3]{text,checked}:
                中央館 14,true
                みなと館 6,true
                山手館 3,false
            - kind: radio
              items[3]: すべて,一般書,児童書
              selected: 1
            - kind: toggle
              text: いま借りられる
        - title: 本
          wide: true
          parts[4]:
            - kind: card
              title: はじめての星の見方
              text: 見本 太郎 ／ 440 ミ ／ 中央館 2階
              note: 📗 棚にあります
              action: 取り置き
              tone: success
            - kind: card
              title: ベランダ天文ノート
              text: 青葉 そら ／ 442 ア ／ 中央館 2階
              note: 📕 貸出中（2/24 まで）・予約 1人
              action: 予約
              tone: warning
            - kind: card
              title: 星座をさがすえほん
              text: 山手 ひなた ／ E 44 ヤ ／ みなと館
              note: 📗 棚にあります
              action: 取り置き
              tone: success
            - kind: card
              title: 月と暦の事典
              text: 見本編集室 ／ R 449 ／ 中央館
              note: 🔒 館内で読むだけ
    - kind: pagination
      count: 5
      selected: 1
~~~

---

**📚 図書館の利用カード**

かざすバーコード、借りている数、返す日までの棒、届いた予約の本、延長のボタン、下に行き先

~~~toon
ui-mock:
  title: 図書館の利用カード
  chrome: phone
  theme: dark
  window_title: 利用カード（見本）
  parts[9]:
    - kind: barcode
      text: 見本 ＊＊＊＊ ＊＊＊＊
      look: bar
    - kind: text
      text: 見本 花子 さん
      look: heading
    - kind: stats
      items[3]{label,value}:
        借りている,4冊
        あと借りられる,6冊
        予約の本,1冊 届いた
    - kind: divider
      text: 返す日まで（貸出は14日）
    - kind: bars
      items[4]{label,note,from,value,tone}:
        台所の化学,きのうまで,0,100,danger
        港町の写真集,あと 2日,0,86,warning
        ねこの折り紙,あと 7日,0,50,info
        遠い灯台,あと 7日,0,50,info
    - kind: card
      text: 月夜の図鑑・中央館カウンター
      note: 1/23 まで取り置き
      title: 予約の本が届きました
      action: 場所を見る
      tone: success
    - kind: buttons
      items[2]{label,tone,mark}:
        3冊をのばす,accent,cursor
        返した本,neutral,""
    - kind: text
      text: おくれている本は のばせません
      look: muted
    - kind: nav
      items[4]{label,icon}:
        さがす,🔍
        マイ本棚,📚
        お知らせ,🔔
        設定,⚙
      selected: 2
~~~

---

**📋 回覧板**
紙の回覧。お知らせ本文の下に、班の家が順に「済」を書く表がつく。

~~~toon
ui-mock:
  title: 回覧板
  chrome: paper
  parts[8]:
    - kind: text
      text: 回覧　公園の草取り のお知らせ
      look: heading
    - kind: text
      text: ひかり台町内会（見本） ／ 2月10日
      look: muted
    - kind: pairs
      items[4]{label,value,look}:
        とき,2月21日（日） 9時〜10時半,
        ところ,ひかり台 第2公園,
        持ち物,軍手・飲み物,
        雨のとき,28日（日）に延期,
    - kind: text
      text: 鎌とごみ袋は町内会で用意します。出られる時間だけで大丈夫です。
    - kind: divider
      text: 読んだら「済」を書いて次の家へ
    - kind: cells
      look: grid
      header: true
      rows[3]:
        - [6]: 青木,石田,上野,江川,大西,加藤
        - [6]: 済,済,済,いま,"",""
        - [6]: 2/10,2/10,2/12,2/13〜,"",""
      chosen[1]: いま
      tones[1]{cell,tone}:
        済,success
    - kind: text
      text: 2月19日（金）までに 班長（加藤）へ戻してください
    - kind: text
      text: ✎ 上野　2日ほど留守でした、すみません
      look: muted
~~~

---

**🚛 引っ越しの手続き一覧**

時期の段、手続きごとの期間の棒、いまの進み、いまやることのカードとチェック、役所でいるもののメモ

~~~toon
ui-mock:
  title: 引っ越しの手続き一覧
  chrome: window
  window_title: 引っ越し 3月21日（日）（見本）
  parts[9]:
    - kind: stepper
      items[4]: 1か月前,2週間前,前日,当日
      selected: 2
    - kind: text
      text: 3/1 から 4/9 まで ・ 棒の真ん中が引っ越しの日
      look: muted
    - kind: bars
      items[7]{label,note,from,value,tone}:
        ✓ ネット回線の移転,3/1〜3/8,0,20,success
        ✓ 電気・ガス・水道,3/9〜3/16,20,20,success
        ◉ 転出届（前の町）,3/7〜3/20,15,35,accent
        ○ 郵便の転送,3/13〜3/20,30,20,info
        🚚 引っ越し,3/21,50,3,danger
        ○ 転入届（新しい町）,3/21〜4/3,50,35,warning
        ○ 免許証の住所,3/23〜4/9,55,45,neutral
    - kind: progress
      text: 2週間前のやること 3 / 6
      value: 50
    - kind: divider
      text: いまやること
    - kind: card
      text: オンラインか、いまの町の窓口で。同じ市の中の引っ越しなら要りません
      note: あと 6日（3/20 まで）
      title: 転出届を出す
      action: 書き方
      tone: accent
    - kind: checklist
      items[3]{text,checked}:
        子どもの転校の書類,true
        図書館の本を返す,false
        ごみの日の表をもらう,false
    - kind: accordion
      items[3]{text,open}:
        役所でいるもの,true
        新居の採寸,false
        業者の見積もり,false
    - kind: text
      text: 見本の予定表です。実際の期限は役所で確かめてください
      look: muted
~~~

---

**🚰 水道メーターの検針票**
細長い紙。メーターの数字を1けたずつのますで見せ、引き算で使った量、足し算で料金を出す。

~~~toon
ui-mock:
  title: 水道メーターの検針票
  chrome: paper
  parts[9]:
    - kind: text
      text: 水道使用量のお知らせ（見本）
      look: heading
    - kind: text
      text: 見本 花子 様 ／ 12月・1月分 ／ 検針 2月3日
      look: muted
    - kind: cells
      rows[1]:
        - [5]: 0,1,8,4,m³
    - kind: pairs
      items[3]{label,value,look}:
        今回の指針,"184",
        前回の指針,"166",
        使った量,18 m³,total
    - kind: bars
      items[3]{label,from,value,note,tone}:
        今回,0,90,18 m³,info
        前回,0,75,15 m³,neutral
        去年の同じ月,0,100,20 m³,neutral
    - kind: pairs
      items[5]{label,value,look}:
        基本料金（10 m³ まで）,"1,600 円",
        超えた分 8 m³ × 150 円,"1,200 円",
        下水道,"1,000 円",
        消費税 10%,380 円,muted
        請求の予定,"4,180 円",total
    - kind: text
      text: 口座から 2月26日（金）に引き落とします　口座 ＊＊＊＊
    - kind: barcode
      text: 見本 ・ 支払いには使えません
    - kind: text
      text: 単価と金額は見本です
      look: muted
~~~

---

**🗳 投票所の混雑**
1日の混み具合を山の形のグラフで見せ、いまの待ち時間を大きな数字で答える。

~~~toon
ui-mock:
  title: 投票所の混雑
  chrome: phone
  window_title: 青葉市 投票所（見本）
  parts[7]:
    - kind: select
      items[1]: 第4投票所 中央小 体育館
    - kind: text
      text: 待ち 約12分
      look: display
    - kind: image
      lines[14]:
        - [8]: 0,0,0,3,1.6,3,1.6,0
        - [8]: 2,0,2,5,3.6,5,3.6,0
        - [8]: 4,0,4,7,5.6,7,5.6,0
        - [8]: 6,0,6,9,7.6,9,7.6,0
        - [8]: 8,0,8,8,9.6,8,9.6,0
        - [8]: 10,0,10,5,11.6,5,11.6,0
        - [8]: 12,0,12,4,13.6,4,13.6,0
        - [8]: 14,0,14,4,15.6,4,15.6,0
        - [8]: 16,0,16,5,17.6,5,17.6,0
        - [8]: 18,0,18,6,19.6,6,19.6,0
        - [8]: 20,0,20,6,21.6,6,21.6,0
        - [8]: 22,0,22,3,23.6,3,23.6,0
        - [8]: 24,0,24,2,25.6,2,25.6,0
        - [4]: -0.6,0,26.2,0
      dots[1]:
        - [3]: 6.8,9.9,0.4
      labels[6]{x,y,text}:
        0.8,-1.3,"7時"
        6.8,-1.3,"10時"
        12.8,-1.3,"13時"
        18.8,-1.3,"16時"
        24.8,-1.3,"19時"
        10.6,9.9,いま 12分
      text: 1時間ごとの混み具合 ・ ● 10時台がいちばん混む
    - kind: toast
      icon: 💡
      tone: success
      text: すいているのは 13〜15時 と 18時からあと
    - kind: divider
      text: 期日前なら どこでも
    - kind: rows
      items[3]{text,icon,note}:
        市役所 1階,🏢,待ち 3分
        みなと駅 自由通路,🚉,待ち 8分
        文化センター,🎭,待ちなし
    - kind: text
      text: 見本の画面です。実際の選挙の案内ではありません
      look: muted
~~~

---

**🧸 保育園の空き状況**
気になる園を横に3つ並べ、年齢ごとの空きの人数・歩く時間・一時預かりを同じ高さで見くらべる。

~~~toon
ui-mock:
  title: 保育園の空き状況
  chrome: browser
  window_title: 青葉市 保育園くらべ（見本）
  parts[4]:
    - kind: tabs
      look: segments
      items[4]: 0歳,1歳,2歳,3歳から
      selected: 2
    - kind: columns
      items[3]:
        - title: 🌻 ひまわり園
          parts[4]:
            - kind: text
              text: 1歳 空き 2人
              look: heading
            - kind: pairs
              items[4]{label,value,look}:
                0歳,1人,
                2歳,0人,muted
                3歳から,4人,
                定員,90人,
            - kind: chip
              text: 🚶 8分
            - kind: chip
              text: 一時預かり ○
        - title: 🌰 どんぐり園
          parts[4]:
            - kind: text
              text: 1歳 待ち 3人
              look: heading
            - kind: pairs
              items[4]{label,value,look}:
                0歳,2人,
                2歳,1人,
                3歳から,0人,muted
                定員,60人,
            - kind: chip
              text: 🚶 4分
            - kind: chip
              text: 一時預かり −
        - title: 🐟 みなと園
          parts[4]:
            - kind: text
              text: 1歳 空き 1人
              look: heading
            - kind: pairs
              items[4]{label,value,look}:
                0歳,0人,muted
                2歳,3人,
                3歳から,2人,
                定員,120人,
            - kind: chip
              text: 🚲 11分
            - kind: chip
              text: 一時預かり ○
    - kind: buttons
      items[2]{label,tone,mark}:
        見学を申し込む,accent,cursor
        ＋ 園を足す,neutral,
    - kind: text
      text: 2月1日現在・4月入園の見本です。空きがあっても入園は選考で決まります
      look: muted
~~~
---
**🏛 行政手続きのオンライン申請**

手続きの段と進み、住所や日付の欄とまちがいの示し方、世帯、出す書類のチェック、書き方の手引き、一時保存の知らせ

~~~toon
ui-mock:
  title: 行政手続きのオンライン申請
  chrome: browser
  theme: light
  window_title: shinsei.example.com/tenkyo
  parts[10]:
    - kind: breadcrumb
      items[3]: 手続き一覧,引っ越し,転入の届出
    - kind: stepper
      items[4]: 本人確認,入力,書類,送信
      selected: 2
    - kind: progress
      text: 入力の進み具合
      value: 50
    - kind: field
      text: みなと市みどり町 0-0-0
      label: 新しい住所（必須）
      invalid: false
    - kind: field
      text: 2027/13/01
      label: 引っ越した日（必須）
      note: 日付を正しく入力してください
      invalid: true
    - kind: select
      text: 世帯
      items[2]: 世帯主,2人
    - kind: checklist
      items[3]{text,checked}:
        本人確認書類の写真,true
        転出証明書,false
        委任状（代理のとき）,false
    - kind: accordion
      items[2]{text,open}:
        本人確認に使える書類,false
        日付の欄の書き方,false
    - kind: toast
      text: 入力内容を一時保存しました
      icon: 💾
      tone: success
    - kind: buttons
      items[3]{label,tone,mark}:
        戻る,neutral,""
        一時保存,neutral,""
        次へ,accent,cursor
~~~
---
**👆 行政手続きのオンライン申請**

動くところ: 印を付ける・開け閉めする・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: 🏛 行政手続きのオンライン申請
    blocks[6]:
      - type: breadcrumb
        items[3]{label,href}:
          手続き一覧,"#"
          引っ越し,"#"
          転入の届出,""
      - type: stepper
        label: 申請の流れ
        current: 2
        steps[4]{label,note}:
          本人確認,済み
          入力,住所と日付
          書類,写真を添える
          送信,
      - type: notice
        tone: warn
        title: 入力を確かめてください
        text: 引っ越した日の日付が正しくありません。
      - type: checklist
        title: 用意する書類
        items[3]{text,checked,note}:
          本人確認書類の写真,true,
          転出証明書,,前の市区町村でもらう
          委任状,,代理のときだけ
      - type: accordion
        one: true
        items[3]{text,note,open}:
          いつまでに届け出ますか？,引っ越した日から14日以内です。,true
          窓口でも手続きできますか？,市民課の窓口で平日に受け付けます。,
          途中でやめたら？,一時保存した内容は30日間残ります。,
      - type: pager
        prev: 本人確認
        prev_href: "#"
        next: 書類
        next_href: "#"
~~~
---
**🚨 防災速報**

警報の帯、対象の地域、避難所、通知の切り替え

~~~toon
ui-mock:
  title: 防災速報
  chrome: phone
  theme: dark
  parts[8]:
    - kind: statusbar
      time: "5:12"
      icons[3]: 🔔,📶,🔋
    - kind: toast
      icon: ⚠
      tone: danger
      text: 大雨警報・みなと市（5時10分発表）
    - kind: card
      title: 警戒レベル 3
      text: 高齢の方などは避難を始めてください
      note: これは訓練用の見本です
      tone: warning
    - kind: canvas
      text: いまの雨（░ 弱い ▒ 強い ▓ 非常に強い）
      lines[5]:
        - "┌──────────────────────────┐"
        - "│ ░░░▒▒▒▓▓▓▒▒░░            │"
        - "│  ░░▒▒▓▓▓◉▓▒▒░░   みなと市 │"
        - "│    ░░▒▒▒▒▒░░░            │"
        - "└──────────────────────────┘"
    - kind: bars
      items[3]{label,value,note,tone}:
        いま,53,42 mm,warning
        1時間後,69,55 mm,danger
        3時間後,15,12 mm,info
    - kind: rows
      items[3]{text,icon,note}:
        みどり小学校,🏫,400m・開設
        市民ホール,🏛,1.2km・開設
        海岸公園,🌳,使えません
    - kind: toggle
      text: この地域の通知
      on: true
    - kind: buttons
      items[2]{label,tone,mark}:
        避難所への道,accent,cursor
        家族に知らせる,neutral,
~~~
---
**👆 防災速報**

動くところ: タブで切り替える・札で絞り込む・印を付ける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🚨 防災速報
    blocks[4]:
      - type: notice
        tone: block
        title: 大雨警報・みなと市
        text: 警戒レベル 3。これは訓練用の見本です。
      - type: tabs
        look: segments
        tabs[3]:
          - label: いま
            blocks[1]:
              - type: stats
                items[2]:
                  - [2]: 1時間の雨量,42 mm
                  - [2]: 川の水位,3.1 m
          - label: 1時間後
            blocks[1]:
              - type: stats
                items[2]:
                  - [2]: 1時間の雨量,55 mm
                  - [2]: 川の水位,3.6 m
          - label: 3時間後
            blocks[1]:
              - type: stats
                items[2]:
                  - [2]: 1時間の雨量,12 mm
                  - [2]: 川の水位,3.2 m
      - type: filter
        one: true
        label: 避難所
        tags[2]: 開設,使えません
        items[3]{icon,text,tags,href}:
          🏫,みどり小学校 400m,開設,
          🏛,市民ホール 1.2km,開設,
          🌳,海岸公園,使えません,
      - type: checklist
        title: 持ち出すもの
        items[4]{text,checked,note}:
          飲み水,true,
          懐中電灯,true,
          モバイルバッテリー,,
          常備している薬と手帳,,
~~~
---
**🛋 粗大ごみの申込確認**

出す品、手数料、収集日を確かめて申し込む

~~~toon
ui-mock:
  title: 粗大ごみの申込確認
  chrome: dialog
  window_title: 申込内容の確認
  theme: light
  parts[6]:
    - kind: table
      rows[4]:
        - [3]: 品目,数,手数料
        - [3]: いす,"2",400円
        - [3]: 本棚（高さ180cmまで）,"1",800円
        - [3]: 電子レンジ,"1",400円
    - kind: pairs
      items[3]{label,value,look}:
        収集日,1/21 水,
        受付番号,"0000",
        合計 4点,"1,600円",total
    - kind: field
      label: 出す場所
      text: 玄関先（道路に面した所）
    - kind: toast
      icon: 🏷
      tone: info
      text: 処理券を買い、受付番号を書いて貼ってください
    - kind: checklist
      items[2]{text,checked}:
        朝8時までに出します,true
        立ち会いは不要です,true
    - kind: buttons
      items[2]{label,tone,mark}:
        直す,neutral,
        この内容で申し込む,accent,cursor
~~~
---
**👆 粗大ごみの申込確認**

動くところ: 選ぶと数と合計が変わる・印を付ける・確認を開く・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: 🛋 粗大ごみの申込
    blocks[4]:
      - type: stepper
        label: 申込の流れ
        current: 3
        steps[4]{label,note}:
          品目,数を決める
          収集日,1/21 水
          確認,
          処理券を貼る,
      - type: tally
        label: 🛋 申し込む品目
        unit: 円
        note: 品目も手数料も架空の見本です。申込は送られません
        items[5]{icon,text,note,value,most,count}:
          🪑,いす,1点 200円,200,5,2
          📚,本棚,高さ180cmまで,800,5,1
          🍱,電子レンジ,,400,5,1
          🛏,ふとん,1点 200円,200,5,
          🚲,自転車,,400,5,
      - type: checklist
        title: 出すときの約束
        items[2]{text,checked,note}:
          朝8時までに出します,true,
          処理券に受付番号を書いて貼ります,,
      - type: dialog
        label: 📮 この内容で申し込む
        title: 申込内容の確認
        note: 収集日は 1月21日（水）です。合計の額の処理券を買い、受付番号 0000 を書いて貼ってください。
~~~
---
**📋 町内会の回覧板**

お知らせ、添付、見た人の一覧、返事の選択

~~~toon
ui-mock:
  title: 町内会の回覧板
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ‹
      title: 回覧 12月号
      actions[1]: 📎
    - kind: card
      title: 年末のごみ収集について
      text: 燃やすごみは 12/30（水）が最終です。年始は 1/4（月）から。
      note: みどり町3丁目町内会 ・ 12/20
      tone: info
    - kind: image
      art: 📄
      text: 収集日の表.pdf（見本）
    - kind: divider
      text: 3班の回覧 4 / 6 軒
    - kind: checklist
      items[6]{text,checked}:
        1 山田,true
        2 佐藤,true
        3 鈴木,true
        4 高橋,true
        5 田中,false
        6 伊藤,false
    - kind: radio
      selected: 1
      items[3]: 見ました,質問あり,不在
    - kind: field
      label: ひとこと（任意）
      text: 了解しました
    - kind: buttons
      items[2]{label,tone,mark}:
        👀 見ました,accent,cursor
        次の家へ回す,neutral,
~~~
---
**👆 町内会の回覧板**

動くところ: 印を付ける・開け閉めする

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 📋 町内会の回覧板
    blocks[4]:
      - type: card
        title: 年末のごみ収集について
        text: 燃やすごみは 12/30（水）が最終です。年始は 1/4（月）から。
        note: みどり町3丁目町内会 ・ 12/20
      - type: progress
        shape: ticks
        label: 3班の回覧
        value: 4
        maximum: 6
      - type: checklist
        title: 見た家
        items[6]{text,checked,note}:
          1 山田,true,12/21
          2 佐藤,true,12/22
          3 鈴木,true,12/24
          4 高橋,true,12/26
          5 田中,,
          6 伊藤,,
      - type: accordion
        items[2]{text,note,open}:
          収集日の表,燃やすごみ 12/30 まで ・ 資源 12/28 まで ・ 年始は 1/4 から。,true
          前の号（11月号）,落ち葉そうじは 11/29 の朝8時から。,
~~~
:::
::::

## 💼 仕事・業務

- 👆 見積書の数量・展示会準備のかんばん・稟議の経過と資料・請求書・権限設定・経費の承認待ち・顧客管理の顧客詳細・社内Wikiの記事・チャットのスレッド・ファイル管理・求人検索
- 🖼 シフト表・経費精算・稟議の回覧・請求書・給与明細・在庫と発注点・倉庫の棚の位置・問い合わせ票・タスクのかんばん・工程表（ガントチャート）・表計算・会議室の入口の表示・組織図・工場のライン監視・名刺・メールソフトの3列表示・スライド編集・議事録・電子署名の依頼・顧客の一覧・レジ（POS）・メンバーと権限・メモ帳・クラウドストレージ・権限設定・打刻・経費の承認待ち・顧客管理の顧客詳細・社内Wikiの記事・チャットのスレッド・AIチャット・ファイル管理・求人検索

::::details 💼 仕事・業務（絵 33・動く版 11）
:::samples 💼 仕事・業務（絵 33・動く版 11）
**👆 見積書の数量**

作業の数を選ぶと、件数と税別の合計がその場で変わる

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 📃 お見積もり（見本）
    blocks[2]:
      - type: tally
        label: 画面づくりの見積もり（税別）
        unit: 円
        note: 消費税は入っていません
        items[7]{icon,text,note,value,most,count}:
          📐,画面の設計,一式,150000,,1
          🖥️,画面の実装,1画面,40000,9,2
          📱,スマホ対応,1画面,8000,9,2
          🔍,動作の確認,1日,30000,5,1
          🛠️,保守,1か月,20000,9,
          ⚡,お急ぎ,2週間より短いとき,50000,,
          🤝,継続のお値引き,2回目から,-10000,,
      - type: accordion
        items[2]{text,note}:
          ✅ 金額に入っているもの,打ち合わせ 2回・直し 2回・素材の書き出し
          ➖ 入っていないもの,写真の撮影・文章の作成・サーバーの費用
~~~

---

**👆 展示会準備のかんばん**

段階ごとの札を横に送り、作業に印を付けると段階ごとの済んだ数が変わる

~~~toon
blocks[1]:
  - type: gallery
    look: wide shadow
    label: 🎪 展示会の準備
    items[4]:
      - title: 📝 1か月前まで
        note: 決める
        blocks[1]:
          - type: checklist
            title: 決めること
            items[4]{text,note,checked}:
              展示する品を決める,3点まで,true
              ブースの図を描く,机 2台・椅子 3脚,true
              配る紙の部数を決める,余りは持ち帰れる数,
              当日の係を決める,受付・説明・交代,
      - title: 📦 1週間前まで
        note: そろえる
        blocks[1]:
          - type: checklist
            title: そろえる物
            items[5]{text,note,checked}:
              配る紙,折り目と誤字を見る,
              名札,予備を2枚,
              延長コード,口の数を数える,
              布と養生テープ,,
              荷物を送る,送り状の控えを撮る,
      - title: 🌅 当日の朝
        note: 並べる
        blocks[1]:
          - type: checklist
            title: 開場までに
            items[4]{text,note,checked}:
              電源が入る,全部つないで試す,
              画面が映る,音も出す,
              通路をふさいでいない,箱は机の下へ,
              集合写真を撮る,,
      - title: 🧹 終わった後
        note: 片づける
        blocks[1]:
          - type: checklist
            title: 3日以内に
            items[4]{text,note,checked}:
              借りた物を返す,数を合わせる,
              名刺を整理する,話した内容を一言,
              お礼を送る,,
              次に直す点を3つ書く,,
~~~

---

**👆 稟議の経過と資料**

どこで止まっているかを経過で見て、見出しを押すと理由・見積もりの比べ・質問の答えが開く

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: 🔏 稟議 R-0057（見本）
    blocks[3]:
      - type: notice
        tone: warn
        title: 部長の確認で止まっています
        text: 会議室のモニター 2台 ・ 256,000円 ・ 1/14 から返事待ち
      - type: stepper
        look: timeline
        label: 回覧の経過
        current: 3
        steps[5]{time,label,note}:
          "1/12 10:05",起案,青木
          "1/12 16:40",課長 承認,石田 ・ 見積もり 2社を確認
          "1/14 09:20",部長 確認中,上野 ・ 置き場所を質問
          "",経理 予算の確認,江口
          "",発注,承認の翌日に
      - type: accordion
        one: true
        items[4]:
          - text: 💡 買う理由
            open: true
            blocks[1]:
              - type: list
                items[3]{icon,text,note}:
                  🔌,いまの2台は端子が古い,変換の部品が毎回いる
                  👓,後ろの席から字が読めない,8人の部屋で43型
                  ⏱️,つなぐのに毎回5分かかる,1日 4回の会議
          - text: 💴 見積もりの比べ
            note: 差は 28,000円
            blocks[1]:
              - type: table
                headers[4]: 店,1台,2台,届く日
                rows[2]:
                  - [4]: みほん電器 ✓,"128,000円","256,000円",発注から 5日
                  - [4]: ひかり商店,"142,000円","284,000円",発注から 3日
          - text: ❓ 質問と答え
            blocks[1]:
              - type: bubbles
                items[2]{who,text,side}:
                  部長 上野,古い2台はどこに置きますか,left
                  青木,1台は受付の案内用、1台は予備にします,right
          - text: 📏 誰が決めるか
            note: この会社の決まり（見本）
            blocks[1]:
              - type: table
                headers[2]: 金額,決める人
                rows[3]:
                  - [2]: 10万円未満,課長
                  - [2]: 10万円から50万円未満,部長
                  - [2]: 50万円以上,社長
~~~

---

**📆 シフト表**
人×曜日のます目。早・遅・夜は色つき、休みは使えないます、多すぎる月曜の早番に太い枠。

~~~toon
ui-mock:
  title: シフト表
  chrome: window
  window_title: シフト 1/18〜1/24（案）
  parts[7]:
    - kind: chip
      text: 早 7〜16時
    - kind: chip
      text: 遅 13〜22時
    - kind: chip
      text: 夜 22〜7時
    - kind: cells
      look: grid
      header: true
      rows[8]:
        - [8]: "",月,火,水,木,金,土,日
        - [8]: 青木,早,早,休,早,早,遅,休
        - [8]: 石田,遅,遅,遅,休,休,早,早
        - [8]: 上野,夜,休,早,遅,遅,休,遅
        - [8]: 江口,休,夜,休,早,夜,休,夜
        - [8]: 小川,早,休,夜,休,早,早,早
        - [8]: 加藤,早,早,早,夜,休,夜,休
        - [8]: 人数,5,4,4,4,4,4,4
      chosen[3]: r2c2,r6c2,r7c2
      off[1]: 休
      tones[3]{cell,tone}:
        早,info
        遅,warning
        夜,accent
    - kind: toast
      icon: ⚠
      tone: warning
      text: 月曜は早番が3人（必要は2人）。太い枠のます
    - kind: checklist
      items[2]{text,checked}:
        夜勤の翌日は休み,true
        希望休をすべて反映,false
    - kind: buttons
      items[2]{label,tone,mark}:
        前の週を写す,neutral,
        📣 公開する,accent,
~~~

---

**🧾 経費精算**

申請の段、読み取った領収書、金額と参加者、科目、立て替えの切り替え、今回の申請のまとめ

~~~toon
ui-mock:
  title: 経費精算
  chrome: phone
  window_title: 経費を申請（見本）
  parts[9]:
    - kind: stepper
      items[4]: 入力,確認,承認,振込
      selected: 1
    - kind: image
      text: 領収書を読み取りました
      broken: false
      art: 🧾
    - kind: field
      text: "3,960 円"
      label: 金額
      note: 税込・10% の対象
      invalid: false
    - kind: field
      label: 参加者
      note: 会議費は人数と名前が要ります
      invalid: true
    - kind: select
      text: 科目
      items[1]: 会議費
    - kind: toggle
      text: 立て替え払い
      on: true
    - kind: divider
      text: 今回の申請 3件
    - kind: pairs
      items[4]{label,value,look}:
        電車 往復,940 円,""
        駐輪場,300 円,""
        打ち合わせの喫茶,"3,960 円",""
        合計,"5,200 円",total
    - kind: buttons
      items[2]{label,tone,mark}:
        📷 追加,neutral,""
        申請する,accent,""
~~~

---

**🔏 稟議の回覧**
小さな箱の中で、起案から決裁までを縦の経過で追う。

~~~toon
ui-mock:
  title: 稟議の回覧
  chrome: dialog
  window_title: 稟議 R-0042（見本）
  parts[4]:
    - kind: text
      text: ノートPC 3台の購入
      look: heading
    - kind: pairs
      items[2]{label,value,look}:
        "180,000 円 × 3台","540,000 円",
        買った後の予算,"760,000 円",muted
    - kind: timeline
      items[5]{time,text,note,state}:
        "1/12 10:05",起案 青木,古い3台の置き換え,done
        "1/12 16:40",課長 承認,相見積もり 2社を確認,done
        "1/14 09:20",部長 確認中,あなたの番です,now
        ,経理 予算の確認,,todo
        ,社長 決裁,50万円以上のため,todo
    - kind: buttons
      items[3]{label,tone,mark}:
        差し戻す,danger,
        質問,neutral,
        承認,accent,cursor
~~~

---

**🧾 請求書**

宛先、発行日と番号、大きな請求額、明細の表、小計・税・合計、支払い期限と振込先、未払いの印

~~~toon
ui-mock:
  title: 請求書
  chrome: paper
  parts[10]:
    - kind: text
      text: 請求書（見本）
      look: heading
    - kind: text
      text: ひかり商店 御中
    - kind: text
      text: 発行 2026年12月28日 ・ 番号 見本-0107 ・ みほん制作所
      look: muted
    - kind: text
      text: "¥275,000"
      look: display
    - kind: table
      rows[4]:
        - [4]: 品目,数量,単価,金額
        - [4]: 画面の設計,"1","150,000","150,000"
        - [4]: 画面の実装,"2","40,000","80,000"
        - [4]: 保守（12月）,"1","20,000","20,000"
    - kind: pairs
      items[3]{label,value,look}:
        小計,"250,000 円",""
        消費税 10%,"25,000 円",""
        ご請求額,"275,000 円",total
    - kind: divider
    - kind: pairs
      items[2]{label,value,look}:
        お支払い期限,1月29日（金）,""
        お振込先,見本銀行 ＊＊＊＊,""
    - kind: toast
      text: 未払い ・ 期限まで 34日
      icon: ⏳
      tone: warning
    - kind: text
      text: 振込手数料はご負担ください
      look: muted
~~~
---
**👆 請求書**

本物の部品で並べた画面

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 🧾 請求書
    blocks[5]:
      - type: kv
        rows[5]:
          - [2]: 請求書番号,2026-0042
          - [2]: 発行日,2026/12/28
          - [2]: 宛先,株式会社みかん商店 御中
          - [2]: 発行,こもれびデザイン室
          - [2]: お支払い期限,2027/01/31
      - type: stats
        items[2]:
          - [2]: ご請求金額（税込）,"¥132,000"
          - [2]: 状態,未払い
      - type: table
        caption: 明細
        headers[4]: 品目,数量,単価,金額
        rows[6]:
          - [4]: パンフレットのデザイン,"1","¥80,000","¥80,000"
          - [4]: 写真の撮影,"2","¥15,000","¥30,000"
          - [4]: 修正の対応,"2","¥5,000","¥10,000"
          - [4]: 小計,,,"¥120,000"
          - [4]: 消費税 10%,,,"¥12,000"
          - [4]: 合計,,,"¥132,000"
      - type: accordion
        items[1]:
          - text: 🏦 お振込先
            blocks[1]:
              - type: kv
                rows[3]:
                  - [2]: 銀行,みかん銀行 ひまわり支店
                  - [2]: 口座,普通 0000000
                  - [2]: 名義,コモレビデザインシツ
      - type: badges
        items[2]:
          - ⏳ 未払い
          - 期限まで 34日
~~~

---

**💴 給与明細**
紙を3列に割り、勤怠・支給・控除を並べて、下に差引支給額。

~~~toon
ui-mock:
  title: 給与明細
  chrome: paper
  parts[5]:
    - kind: text
      text: 給与明細 2026年12月分（見本）
      look: heading
    - kind: text
      text: 見本 花子 殿 ・ 社員番号 ＊＊＊＊
      look: muted
    - kind: columns
      items[3]:
        - title: 勤怠
          parts[1]:
            - kind: pairs
              items[4]{label,value,look}:
                出勤,19日,
                有休,1日,
                欠勤,0日,muted
                残業,8時間,
        - title: 支給
          parts[1]:
            - kind: pairs
              items[4]{label,value,look}:
                基本給,"280,000",
                残業手当,"17,500",
                通勤手当,"12,500",
                支給計,"310,000",total
        - title: 控除
          parts[1]:
            - kind: pairs
              items[6]{label,value,look}:
                健康保険,"15,000",
                厚生年金,"27,450",
                雇用保険,"1,550",
                所得税,"6,900",
                住民税,"12,500",
                控除計,"63,400",total
    - kind: pairs
      items[1]{label,value,look}:
        差引支給額（円）,"310,000 − 63,400",
    - kind: text
      text: "246,600 円"
      look: display
~~~

---

**📦 在庫と発注点**

倉庫の選択、検索、少ない品の絞り込み、発注点つきの在庫の棒、下回った知らせ、満杯までの発注案

~~~toon
ui-mock:
  title: 在庫と発注点
  chrome: browser
  window_title: zaiko.example/buhin
  parts[8]:
    - kind: select
      text: 倉庫
      items[2]: 第1倉庫,すべての分類
    - kind: input
      text: 品名・棚番号
      leading: 🔍
      trailing: ▥
    - kind: radio
      items[3]: すべて,少ないものだけ,切れたもの
      selected: 2
    - kind: bars
      items[5]{label,note,from,value,tone}:
        養生テープ,4巻（点 10）,0,10,danger
        コピー用紙,18箱（点 20）,0,36,warning
        軍手,20組（点 24）,0,25,warning
        段ボール中,120枚（点 60）,0,60,success
        結束バンド,75袋（点 30）,0,75,success
    - kind: toast
      text: 3品が発注点を下回っています
      icon: ⚠
      tone: warning
    - kind: divider
      text: 発注案 3件（満杯まで）
    - kind: table
      rows[4]:
        - [4]: 品,いま,満杯,発注
        - [4]: 養生テープ,"4","40","36"
        - [4]: コピー用紙,"18","50","32"
        - [4]: 軍手,"20","80","60"
    - kind: buttons
      items[2]{label,tone,mark}:
        数を直す,neutral,""
        3件を発注,accent,""
~~~

---

**🗺 倉庫の棚の位置**
棚番号を大きく出し、通路をはさんだ棚の並びで場所を示す。

~~~toon
ui-mock:
  title: 倉庫の棚の位置
  chrome: phone
  theme: dark
  window_title: ピッキング 3 / 5
  parts[6]:
    - kind: text
      text: C7-2
      look: display
    - kind: text
      text: 養生テープ（青）を 2巻
    - kind: cells
      rows[5]:
        - [7]: A5,"",B5,C5,"",D5,E5
        - [7]: A6,"",B6,C6,"",D6,E6
        - [7]: A7,"",B7,C7,"",D7,E7
        - [7]: A8,"",B8,C8,"",D8,E8
        - [7]: 入口,"",📍,"","",出口,""
      chosen[1]: C7
      off[2]: E5,E6
    - kind: pairs
      items[2]{label,value,look}:
        段,下から 2段目,
        次の棚,D8-1,muted
    - kind: barcode
      text: 棚のラベルを読み取る（見本）
    - kind: buttons
      items[2]{label,tone,mark}:
        在庫なし,danger,
        取った,success,
~~~

---

**🎫 問い合わせ票**
左の広い列でやり取り、右の細い列に状態と期限。社内メモは色違い。

~~~toon
ui-mock:
  title: 問い合わせ票
  chrome: browser
  window_title: support.example/ticket/1284
  parts[3]:
    - kind: breadcrumb
      items[3]: 問い合わせ,未解決,"#1284"
    - kind: text
      text: 届いた椅子のねじが1本足りません
      look: heading
    - kind: columns
      items[2]:
        - title: やり取り
          wide: true
          parts[5]:
            - kind: bubble
              text: 袋に5本しかありませんでした
            - kind: bubble
              side: right
              tone: info
              text: 申し訳ありません。1本お送りします
            - kind: bubble
              side: right
              tone: warning
              text: "🔒 社内メモ: 同じ箱で今月3件目"
            - kind: input
              leading: 📎
              text: 返信を書く
            - kind: buttons
              items[2]{label,tone,mark}:
                定型文,neutral,
                返信して解決,accent,
        - title: 票の情報
          parts[4]:
            - kind: select
              items[1]: 🟡 対応中
            - kind: pairs
              items[4]{label,value,look}:
                担当,石田,
                優先度,中,
                受付,1/18 9:12,
                回答期限,1/19 9:12,
            - kind: chip
              text: 部品不足
            - kind: progress
              text: 期限まで あと18時間
              value: 25
~~~

---

**🗂 タスクのかんばん**

表示の切り替え、担当とラベルのチップ、4列のカード、動いていないカードの知らせ、カードを足すボタン

~~~toon
ui-mock:
  title: タスクのかんばん
  chrome: window
  theme: dark
  window_title: 春のサイト改装
  parts[6]:
    - kind: tabs
      look: segments
      items[3]: ボード,一覧,バックログ
      selected: 1
    - kind: chip
      text: 👤 自分の担当
      on: false
    - kind: chip
      text: 🏷 不具合
      on: false
    - kind: columns
      items[4]:
        - title: 未着手 3
          wide: false
          parts[4]:
            - kind: card
              note: 江口 1/27
              title: 写真の差し替え
              tone: neutral
            - kind: card
              note: 未定
              title: 404の文言
              tone: neutral
            - kind: card
              note: 小川 1/29
              title: 色の見直し
              tone: neutral
            - kind: chip
              text: ＋ 追加
              on: false
        - title: 作業中 2/3
          wide: false
          parts[2]:
            - kind: card
              note: 青木 1/22
              title: 検索の窓
              tone: info
            - kind: card
              text: 文面の返事待ち
              note: 石田 1/20
              title: 問い合わせ欄
              tone: danger
        - title: 確認 1/2
          wide: false
          parts[2]:
            - kind: card
              note: 上野 1/21
              title: 上の案内
              tone: warning
            - kind: chip
              text: 👀 見て
              on: false
        - title: 完了 2
          wide: false
          parts[2]{kind,note,title,tone}:
            card,✓ 1/14,構成の案,success
            card,✓ 1/15,原稿の集約,success
    - kind: toast
      text: 「問い合わせ欄」は3日間動いていません
      icon: ⛔
      tone: danger
    - kind: fab
      icon: ＋
      label: カード
      tone: accent
~~~

---

**📅 工程表（ガントチャート）**

日・週・月の切り替え、期間、作業ごとの棒、今日の位置、全体の進み、済んだ数、次の節目

~~~toon
ui-mock:
  title: 工程表（ガントチャート）
  chrome: window
  window_title: 新しい受付画面の工程
  parts[7]:
    - kind: tabs
      look: segments
      items[3]: 日,週,月
      selected: 2
    - kind: divider
      text: 1/18（月）から 2/12（金） 4週間
    - kind: bars
      items[6]{label,note,from,value,tone}:
        要件,1/18–1/20 ✓,0,15,success
        設計,1/21–1/27 ✓,15,25,success
        実装,1/28–2/5,40,35,accent
        試験,2/4–2/10,65,25,info
        説明書,2/8–2/10,75,15,info
        公開,2/12,95,5,danger
    - kind: text
      text: 今日 1/29 ・ 実装の2日目 ・ 遅れなし
      look: muted
    - kind: progress
      text: 全体の進み
      value: 55
    - kind: stats
      items[3]{label,value}:
        済み,"2"
        進行中,"1"
        遅れ,"0"
    - kind: toast
      text: 次の節目 2/12（金）公開
      icon: ◆
      tone: info
~~~

---

**🧮 表計算**

メニュー、書式のボタン、数式の欄、選んだセルのある升目、シートのタブ、下の状態の行

~~~toon
ui-mock:
  title: 表計算
  chrome: window
  theme: light
  window_title: 文具の売上.xlsx
  parts[8]:
    - kind: tabs
      look: segments
      items[4]: ファイル,挿入,数式,表示
      selected: 3
    - kind: chip
      text: 𝐁
      on: false
    - kind: chip
      text: ¥
      on: false
    - kind: chip
      text: Σ
      on: false
    - kind: input
      text: "D5  =SUM(D2:D4)"
      leading: fx
      trailing: ✓
    - kind: cells
      rows[7]:
        - [6]: "",A,B,C,D,E
        - [6]: "1",品目,4月,5月,6月,計
        - [6]: "2",ペン,"120","135","150","405"
        - [6]: "3",ノート,"80","95","110","285"
        - [6]: "4",付箋,"60","40","75","175"
        - [6]: "5",合計,"260","270","335","865"
        - [6]: "6","","","","",""
      header: true
      chosen[1]: r6c5
      off: []
      tones[3]{cell,tone}:
        r3c5,info
        r4c5,info
        r5c5,info
      look: grid
    - kind: tabs
      items[4]: 売上,仕入れ,グラフ,＋
      selected: 1
    - kind: text
      text: 準備完了 ・ 表示 100%
      look: muted
~~~

---

**🚪 会議室の入口の表示**
扉の横の画面。使用中の大きな文字と、今日の予定の経過。

~~~toon
ui-mock:
  title: 会議室の入口の表示
  chrome: tv
  theme: dark
  parts[7]:
    - kind: text
      text: 会議室 かもめ ・ 8名 ・ いま 11:00
    - kind: text
      text: 使用中
      look: display
    - kind: text
      text: 新製品の打ち合わせ
      look: heading
    - kind: progress
      text: 10:30〜11:30 ・ 残り 30分
      value: 50
    - kind: timeline
      items[4]{time,text,note,state}:
        "09:00",営業の朝会,〜09:30,done
        "10:30",新製品の打ち合わせ,〜11:30,now
        "11:30",空き,〜13:00,todo
        "13:00",予約あり（非公開）,〜14:00,todo
    - kind: chip
      text: 📺 大画面
    - kind: buttons
      items[2]{label,tone,mark}:
        15分 延長,neutral,
        早めに終了,danger,
~~~

---

**🌳 組織図**
線画の枝が3つの部へ下り、部ごとの列に課と人数が並ぶ。

~~~toon
ui-mock:
  title: 組織図
  chrome: plain
  parts[4]:
    - kind: text
      text: みほん製作所 組織図 ・ 社長の下に3部
      look: heading
    - kind: image
      lines[8]:
        - [10]: 108,2,172,2,172,24,108,24,108,2
        - [10]: 108,78,172,78,172,100,108,100,108,78
        - [4]: 140,78,140,24
        - [4]: 40,51,240,51
        - [4]: 40,51,40,24
        - [4]: 240,51,240,24
        - [10]: 8,2,72,2,72,24,8,24,8,2
        - [10]: 208,2,272,2,272,24,208,24,208,2
      labels[4]{x,y,text}:
        140,89,社長
        40,13,営業部
        140,13,製造部
        240,13,管理部
      text: 社長（1名）から3つの部へ
    - kind: columns
      items[3]:
        - title: 営業部 14名
          parts[1]:
            - kind: pairs
              items[3]{label,value}:
                部長,1名
                国内課,8名
                海外課,5名
        - title: 製造部 27名
          parts[1]:
            - kind: pairs
              items[3]{label,value}:
                部長,1名
                組立課,18名
                品質課,8名
        - title: 管理部 9名
          parts[1]:
            - kind: pairs
              items[3]{label,value}:
                部長,1名
                経理課,4名
                人事課,4名
    - kind: pairs
      items[1]{label,value,look}:
        全社,51名,total
~~~

---

**🏭 工場のライン監視**
高い所の大画面。計画と実績の大きな数、工程ごとの運転・停止。

~~~toon
ui-mock:
  title: 工場のライン監視
  chrome: tv
  theme: dark
  parts[5]:
    - kind: text
      text: 第2ライン ・ 昼勤 ・ 14:20
    - kind: stats
      items[4]{label,value}:
        計画,"420"
        実績,"396"
        差,"-24"
        達成率,94%
    - kind: cells
      look: grid
      header: true
      rows[3]:
        - [5]: ①投入,②溶接,③組立,④検査,⑤梱包
        - [5]: 運転,停止,待ち,運転,運転
        - [5]: 45秒,4分経過,部品なし,43秒,41秒
      chosen[1]: 停止
      tones[5]{cell,tone}:
        運転,success
        停止,danger
        4分経過,danger
        待ち,warning
        部品なし,warning
    - kind: toast
      icon: 🚨
      tone: danger
      text: ②溶接 呼び出し中 ・ 保全が向かっています
    - kind: text
      text: 無災害 128日
      look: heading
~~~

---

**📇 名刺**
横長の紙。左に線画のしるしと読み取り印、右に名前と肩書き。

~~~toon
ui-mock:
  title: 名刺
  chrome: paper
  parts[1]:
    - kind: columns
      items[2]:
        - parts[2]:
            - kind: image
              lines[2]:
                - [10]: 0,0,10,18,20,6,30,18,40,0
                - [4]: 0,-4,40,-4
              dots[1]:
                - [3]: 20,20,4
            - kind: barcode
              look: qr
              text: 見本
        - wide: true
          parts[6]:
            - kind: text
              text: みほん制作所
            - kind: text
              text: 画面設計室 主任
              look: muted
            - kind: text
              text: 見本 花子
              look: heading
            - kind: text
              text: MIHON Hanako
              look: muted
            - kind: divider
            - kind: pairs
              items[3]{label,value}:
                ☎,＊＊＊＊
                ✉,hanako@example.com
                🌐,mihon.example
~~~

---

**✉️ メールソフトの3列表示**
フォルダー・一覧・本文の3列。本文の列だけ広い。

~~~toon
ui-mock:
  title: メールソフトの3列表示
  chrome: window
  window_title: 受信トレイ（未読 2）
  parts[1]:
    - kind: columns
      items[3]:
        - title: ✏ 新規
          parts[1]:
            - kind: menu
              items[5]: 📥 受信 2,★ 星つき,📤 送信済み,📝 下書き 1,🚮 ごみ箱
              selected: 1
        - title: 一覧
          parts[2]:
            - kind: input
              leading: 🔍
              text: メールを検索
            - kind: rows
              items[4]{text,icon,note}:
                ● 見積もりの件,上,"10:24"
                ● 昼礼の変更,総,"9:40"
                議事録の共有,石,昨日
                年末の片づけ,小,12/25
        - title: 見積もりの件
          wide: true
          parts[6]:
            - kind: text
              text: 上野 → 自分, Cc 江口 ・ 10:24
              look: muted
            - kind: text
              text: 先日の見積もりを直しました。
            - kind: text
              text: 保守の行だけ変わっています。
            - kind: lines
              count: 3
            - kind: chip
              text: 📎 見積書_改2.pdf
            - kind: buttons
              items[3]{label,tone,mark}:
                ↩ 返信,accent,
                全員,neutral,
                ➡ 転送,neutral,
~~~

---

**🖼 スライド編集**
左に縮小の並び、中央に編集中の1枚、右に書式。下は発表者メモ。

~~~toon
ui-mock:
  title: スライド編集
  chrome: window
  window_title: 秋のまとめ.pptx
  theme: dark
  parts[3]:
    - kind: columns
      items[3]:
        - title: 2 / 3枚
          parts[1]:
            - kind: gallery
              columns: 1
              items[3]{title,note,art,tone}:
                "1",表紙,𝐀,
                "2",売上,📈,accent
                "3",次の一手,☑,
        - title: 売上は3か月続けて伸びた
          wide: true
          parts[3]:
            - kind: image
              lines[2]:
                - [6]: 0,40,0,0,80,0
                - [8]: 6,8,28,14,50,22,74,36
              dots[4]:
                - [3]: 6,8,1.5
                - [3]: 28,14,1.5
                - [3]: 50,22,1.5
                - [3]: 74,36,1.5
              labels[4]{x,y,text}:
                6,-7,7月
                28,-7,8月
                50,-7,9月
                74,-7,10月
              text: 7月から10月の売上
            - kind: text
              text: ・新しい棚で文具が伸びた
            - kind: text
              text: ・雨の週も前の年を上回った
        - title: 書式
          parts[4]:
            - kind: select
              text: 文字
              items[2]: メイリオ,24 pt
            - kind: tabs
              look: segments
              items[3]: 左,中,右
            - kind: slider
              text: 図の濃さ
              value: 80
            - kind: toggle
              text: 影
              on: false
    - kind: field
      label: 発表者メモ
      text: 10月の山は新しい棚の効果。ここで1分。
    - kind: buttons
      items[2]{label,tone,mark}:
        ＋ スライド,neutral,
        ▶ 発表,accent,
~~~

---

**📝 議事録**
日時と出席者、決まったこと、宿題の表が1枚に続く文書。

~~~toon
ui-mock:
  title: 議事録
  chrome: browser
  window_title: docs.example/gijiroku/0118
  theme: light
  parts[8]:
    - kind: text
      text: サイト改装 定例（第4回）
      look: heading
    - kind: pairs
      items[3]{label,value,look}:
        日時,1/18（月）14:00–14:45,
        出席,青木・石田・上野,
        欠席,江口,muted
    - kind: divider
      text: 決まったこと
    - kind: text
      text: 1. 公開は 3月1日（月）にする
    - kind: text
      text: 2. 検索の窓は上の右に置く
    - kind: divider
      text: 宿題
    - kind: table
      rows[4]:
        - [4]: "",やること,担当,期限
        - [4]: ☑,候補日を送る,青木,1/18
        - [4]: ☐,文面の確認を頼む,石田,1/20
        - [4]: ☐,写真を選ぶ,上野,1/27
    - kind: toast
      icon: 📅
      tone: info
      text: 次回 1/25（月）14:00 ・ 会議室 かもめ
~~~

---

**✍️ 電子署名の依頼**
上に段階、左に書類と署名の欄、右に署名する人の順番。

~~~toon
ui-mock:
  title: 電子署名の依頼
  chrome: browser
  window_title: sign.example/mihon
  parts[5]:
    - kind: toast
      icon: ⓘ
      text: 見本の画面です。押しても契約にはなりません
    - kind: stepper
      items[4]: 開く,読む,署名,控え
      selected: 3
    - kind: columns
      items[2]:
        - title: 業務委託の覚書（見本） 2 / 2頁
          wide: true
          parts[4]:
            - kind: lines
              count: 5
            - kind: field
              label: 日付
              text: 2027年1月18日
            - kind: field
              label: 署名 ← ここ
              note: 未記入です
              invalid: true
            - kind: pagination
              count: 2
              selected: 2
        - title: 署名の順番
          parts[1]:
            - kind: timeline
              items[3]{time,text,note,state}:
                1/15,みほん制作所,署名ずみ,done
                1/18,あなた,期限 1/25,now
                ,両者に控え,自動で送信,todo
    - kind: checklist
      items[1]{text,checked}:
        内容を最後まで読みました,false
    - kind: buttons
      items[2]{label,tone,mark}:
        断る,neutral,
        署名へ進む,accent,
~~~

---

**🤝 顧客の一覧**

検索、段階ごとの件数、会社・担当・次の予定の表

~~~toon
ui-mock:
  title: 顧客の一覧
  chrome: browser
  window_title: crm.example/customers
  parts[7]:
    - kind: input
      text: 会社名や担当者で探す
      leading: ⌕
    - kind: chip
      text: 商談中 8
    - kind: chip
      text: 契約済み 21
    - kind: chip
      text: 今週フォロー 3
    - kind: table
      rows[4]:
        - [4]: 会社,担当,段階,次の予定
        - [4]: みなと商事,さとう,見積もり,12/29 電話
        - [4]: あおい工房,たなか,提案,1/6 訪問
        - [4]: はくちょう社,やまだ,契約,−
    - kind: pagination
      count: 4
      selected: 1
    - kind: fab
      icon: ＋
      label: 顧客を追加
      tone: accent
~~~

---

**🧮 レジ（POS）**

品のボタン、明細、合計とお釣り、会計

~~~toon
ui-mock:
  title: レジ（POS）
  chrome: window
  window_title: レジ 1・担当 みょん
  parts[4]:
    - kind: gallery
      columns: 4
      thumb: image
      items[6]{title,note,art,tone}:
        コーヒー,¥380,☕,neutral
        紅茶,¥360,🍵,neutral
        サンド,¥520,🥪,neutral
        ケーキ,¥480,🍰,neutral
        クッキー,¥200,🍪,neutral
        水,¥120,💧,neutral
    - kind: table
      rows[3]:
        - [3]: 商品,数,金額
        - [3]: コーヒー,"2",¥760
        - [3]: ケーキ,"1",¥480
    - kind: stats
      items[4]{label,value}:
        点数,"3"
        合計,"¥1,240"
        お預かり,"¥2,000"
        お釣り,¥760
    - kind: buttons
      items[3]{label,tone,mark}:
        取消,danger,""
        保留,neutral,""
        会計,accent,cursor
~~~

---

**👥 メンバーと権限**

人数、検索、状態の絞り込み、役割と状態の表、行ごとの操作、招く人の役割、2 段階認証を必須にする切り替え、ページ送り

~~~toon
ui-mock:
  title: メンバーと権限
  chrome: browser
  window_title: app.example/settings/members
  parts[10]:
    - kind: breadcrumb
      items[2]: 設定,メンバー
    - kind: text
      text: ユーザー 24人
      look: heading
    - kind: input
      text: 名前やメールで探す
      leading: ⌕
    - kind: tabs
      look: segments
      items[4]: すべて,有効,招待中,停止
      selected: 1
    - kind: table
      rows[5]:
        - [4]: 名前,役割,状態,""
        - [4]: 田中 a@example.com,管理者,🟢 有効,⋯
        - [4]: 鈴木 b@example.com,編集者,🟢 有効,⋯
        - [4]: 佐藤 c@example.com,閲覧者,✉ 招待中,⋯
        - [4]: 高橋 d@example.com,編集者,⏸ 停止,⋯
    - kind: menu
      items[4]: 役割を変える,招待を送り直す,停止する,削除する
    - kind: select
      text: 新しいメンバーの役割
      items[1]: 編集
    - kind: toggle
      text: 2 段階認証を全員に必須にする
      on: true
    - kind: pagination
      count: 3
      selected: 1
    - kind: buttons
      items[2]{label,tone,mark}:
        ＋ 招待する,accent,cursor
        CSVで出す,neutral,""
~~~

---

**🗒 メモ帳**

タグのチップと、色で分けたメモのカード

~~~toon
ui-mock:
  title: メモ帳
  chrome: phone
  theme: light
  parts[10]:
    - kind: statusbar
      time: "9:41"
      icons[3]: 📶,🛜,🔋
    - kind: appbar
      title: メモ
      actions[2]: ⌕,⋯
    - kind: chip
      text: すべて
    - kind: chip
      text: 買い物
    - kind: chip
      text: 仕事
    - kind: chip
      text: 読書
    - kind: card
      text: 餅、みかん、そば、ねぎ
      note: "今日 8:12"
      title: 年末の買い出し
      tone: warning
    - kind: card
      text: 海辺の図書館／パンの科学
      note: 昨日
      title: 読みたい本
      tone: info
    - kind: card
      text: 公開は 1/20。文言は来週決める。
      note: 12/25
      title: 打ち合わせの要点
      tone: neutral
    - kind: fab
      icon: ✎
      label: 新規
      tone: accent
~~~

---

**☁ クラウドストレージ**

使用量の棒、マイファイル・共有・ゴミ箱、同期の知らせ

~~~toon
ui-mock:
  title: クラウドストレージ
  chrome: browser
  window_title: drive.example
  parts[5]:
    - kind: progress
      text: 使用量 124 GB / 200 GB
      value: 62
    - kind: tabs
      look: segments
      items[3]: マイファイル,共有,ゴミ箱
      selected: 1
    - kind: rows
      items[4]{text,icon,note}:
        写真 2026,📁,"2,140 枚"
        仕事,📁,86 個
        確定申告.pdf,📄,共有中
        旅のしおり.md,📄,昨日
    - kind: toast
      text: 3 個のファイルを同期しました
      icon: ☁
      tone: success
    - kind: fab
      icon: ⇧
      label: アップロード
      tone: accent
~~~

---

**🛡 権限設定**

役割を選び、その権限を入り切りする

~~~toon
ui-mock:
  title: 権限設定
  chrome: dialog
  window_title: 鈴木さんの権限
  theme: light
  parts[8]:
    - kind: select
      text: 役割
      items[1]: 編集者
    - kind: cells
      look: grid
      header: true
      rows[4]:
        - [4]: 対象,見る,書く,消す
        - [4]: 帳票,✅,✅,—
        - [4]: 顧客,✅,✅,—
        - [4]: 請求,—,—,—
      chosen[1]: r3c3
      tones[1]{cell,tone}:
        ✅,success
    - kind: divider
      text: 個別に足す（太い枠）
    - kind: toggle
      text: 顧客を書き換える
      on: true
    - kind: toggle
      text: 請求を見る
      on: false
    - kind: field
      label: 期限
      text: 2027-03-31
      note: 過ぎると役割の既定に戻ります
    - kind: toast
      icon: ⚠
      tone: warning
      text: 役割より広い権限が1つあります
    - kind: buttons
      items[2]{label,tone,mark}:
        取り消す,neutral,
        保存する,accent,cursor
~~~
---
**👆 権限設定**

動くところ: タブで切り替える・スイッチで出し分ける・確認を開く

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 🔑 権限設定
    blocks[3]:
      - type: tabs
        look: select
        tabs[3]:
          - label: 閲覧者
            blocks[1]:
              - type: table
                headers[4]: 対象,見る,書く,消す
                rows[3]:
                  - [4]: 帳票,✅,—,—
                  - [4]: 顧客,✅,—,—
                  - [4]: 請求,—,—,—
          - label: 編集者
            blocks[1]:
              - type: table
                headers[4]: 対象,見る,書く,消す
                rows[3]:
                  - [4]: 帳票,✅,✅,—
                  - [4]: 顧客,✅,—,—
                  - [4]: 請求,—,—,—
          - label: 管理者
            blocks[1]:
              - type: table
                headers[4]: 対象,見る,書く,消す
                rows[3]:
                  - [4]: 帳票,✅,✅,✅
                  - [4]: 顧客,✅,✅,✅
                  - [4]: 請求,✅,✅,—
      - type: switch
        label: ✏️ 顧客を書き換える（個別に足す）
        blocks[1]:
          - type: notice
            tone: warn
            title: 役割より広い権限
            text: この人だけ顧客を書き換えられます。期限は 2027-03-31 です。
        off[1]:
          - type: text
            text: 役割の既定どおりです。
            muted: true
      - type: dialog
        label: 💾 保存する
        title: 権限を保存しますか
        note: 鈴木さんの次の操作から反映されます。
~~~
---
**🕘 打刻**

日付と大きな時計、働く場所の切り替え、打刻のボタン、今日の記録の並び、今日と今月の数、社員証でも打てる案内

~~~toon
ui-mock:
  title: 打刻
  chrome: phone
  theme: light
  window_title: 打刻
  parts[10]:
    - kind: statusbar
      time: "18:32"
      icons[3]: 📶,🛜,🔋
    - kind: appbar
      title: 打刻
      leading: ☰
      avatar: 田
    - kind: text
      text: 12月28日（月）
      look: muted
    - kind: text
      text: "18:32"
      look: display
    - kind: tabs
      look: segments
      items[3]: 出社,在宅,外出
      selected: 1
    - kind: buttons
      items[3]{label,tone,mark}:
        出勤,neutral,""
        休憩,neutral,""
        退勤,accent,cursor
    - kind: timeline
      items[4]{text,note,time,state}:
        出勤,出社,"09:01",done
        休憩に入る,"","12:00",done
        休憩から戻る,いま仕事中,"13:00",now
        退勤,まだ押していません,—,todo
    - kind: stats
      items[3]{label,value}:
        今日,"8:31"
        今月の残業,"6:20"
        有休 残り,11日
    - kind: text
      text: 社員証をかざしても打刻できます
      look: muted
    - kind: nav
      items[4]{label,icon}:
        打刻,◷
        月の一覧,▦
        申請,✎
        設定,⚙
      selected: 1
~~~
---
**📥 経費の承認待ち**

申請の金額と、承認・差し戻しの操作

~~~toon
ui-mock:
  title: 経費の承認待ち
  chrome: browser
  window_title: keihi.example.com/approvals
  theme: light
  parts[8]:
    - kind: tabs
      selected: 1
      items[3]: 承認待ち 3,差し戻し 1,済み
    - kind: card
      title: 鈴木 · 交通費ほか 3件
      text: "4,540円 · 客先との打ち合わせ"
      note: 12/26 申請
      action: 開く
      tone: info
    - kind: card
      title: 佐藤 · 宿泊費
      text: "18,000円 · 上限 15,000円を超えています"
      note: 12/25 申請
      action: 開く
      tone: warning
    - kind: checklist
      items[3]{text,checked}:
        "鈴木 · 4,540円",true
        "佐藤 · 18,000円",false
        "伊藤 · 3,300円",true
    - kind: pairs
      items[3]{label,value,look}:
        鈴木 交通費ほか,"4,540円",
        伊藤 書籍,"3,300円",
        選んだ 2件の合計,"7,840円",total
    - kind: field
      label: コメント
      text: ""
      note: 差し戻すときは理由が要ります
    - kind: buttons
      items[2]{label,tone,mark}:
        差し戻す,neutral,
        承認する,success,cursor
    - kind: toast
      icon: ✓
      tone: success
      text: 高橋さんの申請を承認しました
~~~
---
**👆 経費の承認待ち**

動くところ: 選ぶと数と合計が変わる

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: 📥 経費の承認待ち
    blocks[3]:
      - type: tool-screen
        pattern: dashboard
        stats[3]:
          - [2]: 承認待ち,3
          - [2]: 差し戻し,1
          - [2]: 今月の合計,"82,400円"
      - type: tally
        label: ☑ まとめて承認する申請
        unit: 円
        note: 選んだ申請の件数と合計が変わります。承認は送られません
        items[3]{icon,text,note,value,count}:
          鈴,鈴木 交通費ほか 3件,12/26 客先との打ち合わせ,4540,1
          佐,佐藤 宿泊費,12/25 上限 15000円を超過,18000,
          伊,伊藤 書籍,12/24 技術書,3300,1
      - type: tool-screen
        pattern: inbox
        items[3]{id,title,meta,by}:
          e1,"交通費ほか 4,540円",客先との打ち合わせ,鈴木
          e2,"宿泊費 18,000円",上限 15000円を超過,佐藤
          e3,"書籍 3,300円",技術書,伊藤
~~~
---
**🏢 顧客管理の顧客詳細**

段階、主な数字、活動の一覧、次の行動

~~~toon
ui-mock:
  title: 顧客管理の顧客詳細
  chrome: browser
  window_title: crm.example.com/accounts/37
  theme: light
  parts[8]:
    - kind: breadcrumb
      items[3]: 顧客,関東,みかん商店
    - kind: card
      title: みかん商店
      text: 小売 · 従業員 40人 · 担当 田中
      note: info@example.com · 000-0000-0000
      action: 編集
    - kind: stepper
      selected: 3
      items[5]: 見込み,提案,見積,契約,継続
    - kind: stats
      items[3]{label,value}:
        見積額,"48万"
        確度,"60%"
        次回,"1/8"
    - kind: tabs
      selected: 1
      items[3]: 活動,案件,連絡先
    - kind: timeline
      items[4]{time,text,note,state}:
        12/10,問い合わせを受けた,☎ 電話,done
        12/18,訪問して要件を聞いた,👣 山田店長,done
        12/24,見積書を送った,✉ 返事待ち,now
        1/8,次回の打ち合わせ,契約の条件,todo
    - kind: input
      leading: ✎
      text: メモを足す
    - kind: buttons
      items[2]{label,tone,mark}:
        予定を入れる,accent,cursor
        電話を記録,neutral,
~~~
---
**👆 顧客管理の顧客詳細**

動くところ: タブで切り替える・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: 🤝 顧客管理の顧客詳細
    blocks[4]:
      - type: breadcrumb
        items[3]{label,href}:
          顧客,"#"
          関東,"#"
          みかん商店,""
      - type: stepper
        label: 商談の段階
        current: 3
        steps[5]{label,note}:
          見込み,12/10
          提案,12/18
          見積,12/24
          契約,
          継続,
      - type: stats
        items[3]:
          - [2]: 見積額,48万
          - [2]: 確度,60%
          - [2]: 次回,1/8
      - type: tabs
        tabs[3]:
          - label: 活動
            blocks[1]:
              - type: stepper
                look: timeline
                label: 活動
                current: 3
                steps[4]{time,label,note}:
                  12/10,☎ 問い合わせを受けた,電話
                  12/18,👣 訪問して要件を聞いた,山田店長
                  12/24,✉ 見積書を送った,返事待ち
                  1/8,🗓 次回の打ち合わせ,契約の条件
          - label: 案件
            blocks[1]:
              - type: table
                headers[3]: 案件,金額,段階
                rows[2]:
                  - [3]: 帳票の入れ替え,48万,見積
                  - [3]: 保守,年6万,提案
          - label: 連絡先
            blocks[1]:
              - type: list
                items[2]{icon,text,note}:
                  山,山田（店長）,yamada@example.com
                  小,小林（経理）,kobayashi@example.com
~~~
---
**📖 社内Wikiの記事**

場所、ページの木、たたんだ節、最後に直した人

~~~toon
ui-mock:
  title: 社内Wikiの記事
  chrome: browser
  window_title: wiki.example.com/dev/release
  theme: light
  parts[5]:
    - kind: input
      leading: 🔍
      text: Wikiを探す
    - kind: breadcrumb
      items[3]: 開発,手順,リリースの手順
    - kind: columns
      items[2]:
        - title: 📂 手順
          parts[1]:
            - kind: menu
              selected: 2
              items[4]: ビルドの手順,リリースの手順,障害対応の手順,配備の仕組み
        - wide: true
          parts[5]:
            - kind: text
              text: リリースの手順
              look: heading
            - kind: text
              text: 最終更新 12/22 田中 · 版 14 · 👁 86
              look: muted
            - kind: toast
              icon: ℹ
              tone: info
              text: 毎週木曜の15時に行います
            - kind: lines
              count: 3
            - kind: accordion
              items[3]{text,open}:
                1. 前日の準備,true
                2. 当日の流れ,false
                3. うまくいかないとき,false
    - kind: rows
      items[2]{text,icon,note}:
        配備の仕組み,📄,関連
        障害の連絡先,📄,関連
    - kind: buttons
      items[2]{label,tone,mark}:
        ✎ 編集,accent,
        履歴,neutral,
~~~
---
**👆 社内Wikiの記事**

動くところ: 開け閉めする

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: 📚 社内Wikiの記事
    blocks[6]:
      - type: breadcrumb
        items[3]{label,href}:
          開発,"#"
          手順,"#"
          リリースの手順,""
      - type: notice
        tone: info
        title: いつ
        text: 毎週木曜の15時に行います。
      - type: accordion
        one: true
        items[3]{text,note,open}:
          1. 前日の準備,変更の一覧をまとめ、担当と戻し方を決めます。,true
          2. 当日の流れ,チェックが緑なのを見てから配備し、10分ようすを見ます。,
          3. うまくいかないとき,前の版に戻し、チャットの障害スレッドに書きます。,
      - type: tool-screen
        pattern: history
        entries[2]{id,when,who,field,old,new}:
          w1,12/22 11:40,田中,実施の時刻,14時,15時
          w2,12/15 09:12,鈴木,ようすを見る時間,5分,10分
      - type: list
        items[2]{icon,text,note,href}:
          📄,配備の仕組み,関連,"#"
          📄,障害の連絡先,関連,"#"
      - type: pager
        prev: ビルドの手順
        prev_href: "#"
        next: 障害対応の手順
        next_href: "#"
        up: 手順
        up_href: "#"
~~~
---
**🧵 チャットのスレッド**

最初の発言、返信、反応、返信の欄

~~~toon
ui-mock:
  title: チャットのスレッド
  chrome: phone
  window_title: スレッド
  theme: light
  parts[9]:
    - kind: appbar
      leading: ‹
      title: "スレッド #開発"
      actions[2]: 🔔,⋯
    - kind: bubble
      text: 木曜のリリース、帳票の修正も入れますか？
      side: left
      reaction: 👀
    - kind: divider
      text: 3件の返信
    - kind: bubble
      text: テストが通れば入れたいです
      side: left
    - kind: bubble
      text: 今 CI を回しています。10分ください
      side: right
      tone: info
    - kind: bubble
      text: 通りました ✅
      side: right
      tone: info
      reaction: 🎉
    - kind: toggle
      text: チャンネルにも投稿する
      on: false
    - kind: input
      leading: ＋
      text: 返信する
      trailing: ➤
    - kind: text
      text: 鈴木さんが入力中…
      look: muted
~~~
---
**👆 チャットのスレッド**

動くところ: スイッチで出し分ける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🧵 チャットのスレッド
    blocks[4]:
      - type: bubbles
        items[1]{who,text,side,reaction}:
          佐藤,木曜のリリース、帳票の修正も入れますか？,,👀
      - type: divider
        text: 3件の返信
      - type: bubbles
        items[3]{who,text,side,reaction}:
          鈴木,テストが通れば入れたいです,,
          わたし,今 CI を回しています。10分ください,right,
          わたし,通りました ✅,right,🎉
      - type: switch
        label: 📌 スレッドの要点
        blocks[1]:
          - type: notice
            tone: info
            title: 決まったこと
            text: 帳票の修正は木曜のリリースに入れます。
        off[1]:
          - type: text
            text: オンにすると、決まったことが出ます。
            muted: true
~~~
---
**🤖 AIチャット**

モデルの選択、履歴と会話の2列、次に頼めることのチップ、まちがうことがある注意、入力の欄、残りの回数

~~~toon
ui-mock:
  title: AIチャット
  chrome: window
  theme: light
  window_title: あおぞらAI ― 新しいチャット
  parts[8]:
    - kind: select
      text: モデル
      items[2]: 標準,じっくり考える
    - kind: columns
      items[2]:
        - title: 履歴
          wide: false
          parts[2]:
            - kind: buttons
              items[1]{label,tone,mark}:
                ＋ 新しいチャット,neutral,""
            - kind: rows
              items[3]{text,icon,note}:
                北国旅行の持ち物,💬,いま
                作りおきの献立,💬,昨日
                読書感想文の書き出し,💬,12/25
        - title: 北国旅行の持ち物
          wide: true
          parts[6]:
            - kind: bubble
              text: 3泊4日の北国旅行、持ち物を表にして
              side: right
            - kind: bubble
              text: 冬の北国向けに、重ね着を中心にまとめました。
              reaction: 👍
              side: left
            - kind: table
              rows[4]:
                - [3]: 分類,持ち物,数
                - [3]: 服,厚手の上着,"1"
                - [3]: 服,あたたかい肌着,"3"
                - [3]: 小物,手ぶくろ・帽子,各1
            - kind: chip
              text: ⧉ コピー
              on: false
            - kind: chip
              text: ↻ 作りなおす
              on: false
            - kind: chip
              text: 👎
              on: false
    - kind: chip
      text: グラフにする
      on: false
    - kind: chip
      text: CSV で出す
      on: false
    - kind: chip
      text: もっと短く
      on: false
    - kind: toast
      text: AIの回答はまちがうことがあります
      icon: ℹ
      tone: neutral
    - kind: input
      text: 続けて質問する
      leading: 📎
      trailing: ➤
    - kind: text
      text: 今日はあと 18 回まで送れます
      look: muted
~~~
---
**📁 ファイル管理**

パンくず、フォルダ内の検索、場所の一覧とファイルの表の2列、選択と空きの状態、下に操作

~~~toon
ui-mock:
  title: ファイル管理
  chrome: window
  theme: light
  window_title: 書類 — ファイル
  parts[6]:
    - kind: breadcrumb
      items[3]: ホーム,書類,2026年度
    - kind: input
      text: このフォルダを検索
      leading: 🔍
      trailing: ⇅
    - kind: columns
      items[2]:
        - title: 場所
          wide: false
          parts[2]:
            - kind: menu
              items[5]: 🏠 ホーム,📄 書類,🖼 写真,⬇ 受け取り,🗑 ごみ箱
              selected: 2
            - kind: bars
              items[1]{label,note,from,value,tone}:
                💾 本体,空き 118GB,0,54,info
        - title: 2026年度
          wide: true
          parts[3]:
            - kind: tabs
              look: segments
              items[2]: ☰ 一覧,▦ アイコン
              selected: 1
            - kind: cells
              rows[5]:
                - [4]: 名前,種類,サイズ,更新日
                - [4]: 📁 見積,フォルダ,4項目,12/20
                - [4]: 📁 議事録,フォルダ,12項目,12/24
                - [4]: 📄 計画書.pdf,PDF,1.2MB,12/18
                - [4]: 📊 集計.csv,CSV,48KB,12/27
              header: true
              chosen[1]: 📄 計画書.pdf
              off: []
              tones: []
              look: grid
            - kind: menu
              items[5]: 開く,名前を変更,コピー,移動,ごみ箱へ
              selected: 2
    - kind: divider
    - kind: text
      text: 4項目のうち 1項目を選択 ・ 空き 118GB
      look: muted
    - kind: buttons
      items[3]{label,tone,mark}:
        新しいフォルダ,neutral,""
        名前を変更,neutral,""
        削除,danger,""
~~~
---
**👆 ファイル管理**

動くところ: タブで切り替える・横に送る

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 📁 ファイル管理
    blocks[3]:
      - type: breadcrumb
        items[3]{label,href}:
          🏠 ホーム,"#"
          書類,"#"
          2026年度,""
      - type: tabs
        look: segments
        tabs[2]:
          - label: ☰ 一覧
            blocks[1]:
              - type: table
                caption: 2026年度
                headers[4]: 名前,種類,サイズ,更新日
                rows[4]:
                  - [4]: 📁 見積,フォルダ,4項目,12/20
                  - [4]: 📁 議事録,フォルダ,12項目,12/24
                  - [4]: 📄 計画書.pdf,PDF,1.2MB,12/18
                  - [4]: 📊 集計.csv,CSV,48KB,12/27
          - label: ▦ アイコン
            blocks[1]:
              - type: gallery
                label: 2026年度
                items[4]{art,title,note}:
                  📁,見積,4項目
                  📁,議事録,12項目
                  📄,計画書.pdf,1.2MB
                  📊,集計.csv,48KB
      - type: text
        text: 4項目 ・ 空き 118GB
        muted: true
~~~
---
**🔍 求人検索**

キーワードの欄、すぐ選べる条件、求人のカード、保存した数

~~~toon
ui-mock:
  title: 求人検索
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ☰
      title: しごとを探す
      actions[2]: ♡,🔔
    - kind: input
      leading: 🔍
      text: 事務 みどり市
      trailing: ⚙
    - kind: chip
      text: 週3日から
    - kind: chip
      text: 在宅あり
    - kind: chip
      text: 未経験可
    - kind: card
      title: 一般事務（みかん商事）
      text: 時給 1,300円 ・ みどり市 ・ 週3日から
      note: 新着 ・ 2時間前
      action: くわしく
      tone: info
    - kind: card
      title: 受付スタッフ（こもれび医院）
      text: 月給 21万円 ・ さくら台 ・ 土日休み
      note: あと3日で締切
      action: くわしく
      tone: warning
    - kind: nav
      selected: 1
      items[4]{label,icon}:
        探す,🔍
        保存,♡
        応募,✉
        自分,◯
~~~
---
**👆 求人検索**

動くところ: 札で絞り込む・開け閉めする

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🔍 求人検索
    blocks[2]:
      - type: filter
        label: はたらき方
        tags[3]: 週3日から,在宅あり,未経験可
        items[4]{icon,text,tags}:
          🗂,一般事務（みかん商事）時給 1300円,週3日から|未経験可
          🏥,受付スタッフ（こもれび医院）月給 21万円,未経験可
          💻,データ入力（あおぞら企画）時給 1250円,週3日から|在宅あり
          📞,電話の受付（ひだまり通販）時給 1400円,在宅あり|未経験可
      - type: accordion
        one: true
        items[2]{text,note,open}:
          一般事務（みかん商事）のくわしい内容,書類の整理と電話の取り次ぎ。9時から16時のあいだで週3日から。応募は 12/31 まで。,true
          受付スタッフ（こもれび医院）のくわしい内容,窓口での案内と予約の受付。土日休み。応募は 12/31 まで。,
~~~
:::
::::

## 💻 開発・運用

- 👆 応答の番号の早見・障害の知らせの書き分け・公開の前・最中・あとの点検・ターミナル・CIの実行結果・課題票の詳細・監視アラートの一覧・APIコンソール
- 🖼 コードエディター・差分のレビュー・ターミナル・ログの監視・CIの実行結果・CIの待ち行列・監視盤・稼働状況のページ・APIの説明書・APIを試す画面・データベースの表とクエリ・表の関係図・環境ごとの版・機能の切り替え・予定実行の一覧・ノートブック・デバッガー・性能の内訳・端末の資源・ブラウザの開発者ツール・夜の呼び出し・課題の一覧・API キーの管理・課題票の詳細・監視アラートの一覧・APIコンソール

::::details 💻 開発・運用（絵 26・動く版 8）
:::samples 💻 開発・運用（絵 26・動く版 8）
**👆 応答の番号の早見**

札を選ぶと、当てはまる番号と次にすることだけが残る

~~~toon
blocks[1]:
  - type: filter
    label: 🔢 番号から次の手を引く
    one: true
    tags[5]: ✓ 成功,↪️ 場所・控え,✋ 送る側,🔥 受ける側,🔁 再送
    items[17]{icon,text,note,tags}:
      ✓,200 できた,本文に結果が入っている,✓ 成功
      ✓,201 作った,新しい場所は Location の見出しを見る,✓ 成功
      ✓,204 できた・本文なし,消した時などに返る。本文を読もうとしない,✓ 成功
      ↪️,301 ずっと引っ越した,呼び出し先を新しい場所に書き換える,↪️ 場所・控え
      ↪️,304 変わっていない,手元の控えをそのまま使う,↪️ 場所・控え
      ✋,400 書き方のまちがい,JSON の閉じ忘れや引数の形を見る,✋ 送る側
      ✋,401 だれか分からない,鍵が付いているか・期限切れでないかを見る,✋ 送る側
      ✋,403 許しがない,鍵の権限を見る。同じ鍵で送り直しても変わらない,✋ 送る側
      ✋,404 見つからない,つづりと番号を見る。権限がない時にこう返す所もある,✋ 送る側
      ✋,409 いまの状態とぶつかる,読み直してから、もう一度変える,✋ 送る側
      ✋,422 中身のまちがい,書き方は合っている。範囲や必須の項目を見る,✋ 送る側
      ⏳,429 送りすぎ,Retry-After の時間だけ待つ,✋ 送る側|🔁 再送
      🔥,500 中で失敗した,受ける側のログを見る,🔥 受ける側
      🔥,502 後ろから変な返事,中継の後ろの台が動いているかを見る,🔥 受ける側|🔁 再送
      🔥,503 いまは受けられない,混雑か点検中。Retry-After があれば従う,🔥 受ける側|🔁 再送
      🔥,504 後ろの返事が間に合わない,遅い処理をさがす,🔥 受ける側|🔁 再送
      ⚠️,再送の前に,注文など 2 回届くと困る送信は、先に届いたかを確かめる,🔁 再送
~~~

---

**👆 障害の知らせの書き分け**

切り替えると、同じ障害の経過が社内向けと社外向けの書き方で入れ替わる

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: 応答が遅い（見本）
    blocks[1]:
      - type: switch
        label: 🔒 社内向けで見る
        note: 時刻は同じ、書くことが変わる
        blocks[3]:
          - type: stepper
            look: timeline
            current: 6
            steps[5]{time,label,note}:
              "13:58",🚨 警報が鳴る,応答の 95% が 0.2 秒から 4 秒へ
              "14:02",🙋 当番が受け取る,見本 太郎。見本 花子へも声をかけた
              "14:15",🔎 原因が分かる,昼の案内で要求が 3 倍。台が 2 つでは足りない
              "14:22",➕ 1 台足す,2 台から 3 台へ。列の長さが減りはじめる
              "14:36",✅ もとに戻る,14:26 に 0.2 秒へ。10 分見て終わりにした
          - type: checklist
            title: 🔁 くり返さないために
            items[2]{text,note}:
              案内を出す日を当番表に書く,担当 見本 花子
              列が伸びたら自動で台を足す,担当 見本 太郎
          - type: notice
            tone: info
            title: 社内向けに書くこと
            text: 数字・台数・担当・次の手。人を責める言葉は書かない
        off[2]:
          - type: stepper
            look: timeline
            current: 4
            steps[3]{time,label,note}:
              "14:02",🔎 調べています,画面が出るまで時間がかかっています
              "14:15",🛠️ 直しています,原因が分かり、対応を進めています
              "14:36",✅ 解決しました,13:58 から 14:36 まで遅くなっていました
          - type: notice
            tone: info
            title: 社外向けに書くこと
            text: いつから・何ができないか・いまの様子。台や担当の名は書かない
~~~

---

**👆 公開の前・最中・あとの点検**

段を開いて印を付けると、その段で済んだ数が増える

~~~toon
blocks[1]:
  - type: accordion
    items[3]:
      - text: 📦 出す前
        note: ここがそろうまで出さない
        open: true
        blocks[1]:
          - type: checklist
            title: 済み
            items[6]{text,note}:
              🧪 試験がぜんぶ通った,落ちた試験を飛ばしていない
              👀 自分ではない人が差分を見た,""
              ↩️ 戻し方を書いた,前の版の番号と、戻す手順を 1 行で
              🗄️ 表の形を変えても前の版が動く,列は先に足し、消すのは次の回にする
              🔑 鍵や暗証が差分に入っていない,""
              📅 出してよい日と時間,休みの前と帰りぎわは避ける
      - text: 🚀 出している間
        note: 少しずつ広げる
        blocks[1]:
          - type: checklist
            title: 済み
            items[4]{text,note}:
              📣 いまから出すと知らせた,""
              🐤 まず一部の台や人にだけ出した,""
              📈 失敗の割合と速さを見くらべた,出す前の数字と並べる
              🛑 決めた線をこえたら戻す,原因さがしは戻してから
      - text: 🌙 出したあと
        note: 静かになるまで見る
        blocks[1]:
          - type: checklist
            title: 済み
            items[4]{text,note}:
              🙋 使う人と同じ手順で 1 回さわった,""
              📜 新しい種類の失敗がログに出ていない,""
              🧹 使い終わった切り替えと枝を片づけた,""
              📝 変わったことを 1 行で知らせた,""
~~~

---

**⌨ コードエディター**

ファイルの木とコードの2列、下にブランチ・問題の数・文字コードの行

~~~toon
ui-mock:
  title: コードエディター
  chrome: window
  theme: dark
  window_title: total.py — kakeibo
  parts[2]:
    - kind: columns
      items[2]:
        - title: 📁 kakeibo
          wide: false
          parts[2]:
            - kind: canvas
              tone: neutral
              lines[6]: ▾ src,"    main.py","  ▸ total.py  M",▾ tests,"    test_total","  README.md   U"
            - kind: text
              text: M 変えた ・ U 新しい
              look: muted
        - title: ""
          wide: true
          parts[4]:
            - kind: tabs
              items[2]: main.py,total.py ●
              selected: 2
            - kind: canvas
              tone: neutral
              lines[6]: " 1  def total(rows):"," 2      s = 0"," 3      for r in rows:"," 4          s += r[\"yen\"]"," 5      return S","               ~"
            - kind: toast
              text: 5行目：S という名前がありません。s のまちがい？
              icon: ✕
              tone: danger
            - kind: menu
              items[2]: 直す：S を s に変える,この行を見のがす
              selected: 1
    - kind: text
      text: ⎇ fix-round ・ ✕ 1 ・ ⚠ 0 ・ 行 5、列 12 ・ 空白 4
      look: muted
~~~

---

**🔍 差分のレビュー**

題と会話・差分のタブ、変わった行の前後、行への指摘、判定の選択とひとこと、送るボタン

~~~toon
ui-mock:
  title: 差分のレビュー
  chrome: browser
  window_title: code.example/kakeibo/218
  parts[10]:
    - kind: text
      text: 税の端数を切り捨てる #218
      look: heading
    - kind: tabs
      items[4]: 会話,コミット,変更 2,チェック
      selected: 3
    - kind: text
      text: 📄 src/tax.py　+2 −2
    - kind: canvas
      tone: neutral
      lines[1]: "11  11   def tax(yen):"
    - kind: canvas
      tone: danger
      lines[2]: 12     −   t = yen * 0.1,13     −   return round(t)
    - kind: canvas
      tone: success
      lines[2]: "    12 +   # 1円未満は切り捨て","    13 +   return yen // 10"
    - kind: bubble
      text: 見本 花子：13行目、返品でマイナスになると 1 円ずれませんか？
      reaction: 👀
      side: left
      tone: warning
    - kind: radio
      items[3]: コメントだけ,承認する,修正を求める
      selected: 2
    - kind: field
      text: 返品のときの端数だけ確かめてください
      label: まとめ
      invalid: false
    - kind: buttons
      items[1]{label,tone,mark}:
        レビューを送る,success,cursor
~~~

---

**⌨️ ターミナル**

タブ、左右に割った2つの端末、打ちかけの行に出る候補の一覧、下に近道の案内

~~~toon
ui-mock:
  title: ターミナル
  chrome: window
  theme: dark
  window_title: 端末 — ~/kakeibo
  parts[5]:
    - kind: tabs
      items[2]: zsh,サーバー
      selected: 1
    - kind: columns
      items[2]:
        - title: "1: 試験"
          wide: false
          parts[1]:
            - kind: canvas
              tone: neutral
              lines[5]: ❯ make test,test_total  .......   58%,test_tax    ..F..    100%,"FAILED test_tax::test_zero","1 failed, 11 passed  0.42s"
        - title: "2: 見張り"
          wide: false
          parts[1]:
            - kind: canvas
              tone: neutral
              lines[5]: ❯ tail -f app.log,"10:41 GET  /        200","10:41 GET  /orders  200","10:42 POST /orders  500","10:42 GET  /        200"
    - kind: canvas
      tone: info
      lines[1]: ~/kakeibo fix-round ❯ git co▌
    - kind: menu
      items[3]: "git commit -m \"端数を直す\"",git commit --amend,git checkout main
      selected: 1
    - kind: text
      text: "[見本] 1:試験*  2:見張り　　Tab 決める ・ Ctrl+C やめる ・ 10:42"
      look: muted
~~~
---
**👆 ターミナル**

動くところ: タブで切り替える

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 💻 ターミナル
    blocks[1]:
      - type: tabs
        tabs[2]:
          - label: zsh
            blocks[1]:
              - type: output
                text: "$ git status -sb\n## fix/print-width\n M print_layout.py\n?? tests/test_layout.py\n$ python -m pytest -q\n......                          [100%]\n6 passed in 0.42s\n$"
          - label: サーバー
            blocks[1]:
              - type: output
                text: "$ python -m http.server 8080\nServing HTTP on 0.0.0.0 port 8080 ...\n127.0.0.1 - - \"GET /print HTTP/1.1\" 200 -"
~~~

---

**📜 ログの監視**

検索の式と期間、段階ごとの件数、1分ごとの件数の帯、当てはまった行の表、開いた1行の中身、新しい行を追う切り替え

~~~toon
ui-mock:
  title: ログの監視
  chrome: window
  window_title: ログ — 注文の受け付け
  parts[10]:
    - kind: input
      text: level>=warn  service=order
      leading: 🔍
      trailing: ✕
    - kind: select
      text: 期間
      items[2]: 直近1時間,すべての機器
    - kind: chip
      text: 🔴 ERROR 2
      on: false
    - kind: chip
      text: 🟡 WARN 5
      on: false
    - kind: chip
      text: ⚪ INFO 318
      on: false
    - kind: canvas
      text: "10:28 〜 10:42 ・ 1分ごとの件数 ・ 全部で 214 件"
      tone: warning
      lines[1]: ▁▁▁▂▁▁▁▁▂▁▁▃▅▇█
    - kind: table
      rows[5]:
        - [3]: 時刻,段階,内容
        - [3]: "10:42:07.310",ERROR,在庫の確認をあきらめました
        - [3]: "10:42:07.308",WARN,"3回目も時間切れ（1,000 ms）"
        - [3]: "10:42:06.104",WARN,"2回目も時間切れ（1,000 ms）"
        - [3]: "10:42:05.002",WARN,"1回目が時間切れ（1,000 ms）"
    - kind: divider
      text: "▾ 10:42:07.310 の中身"
    - kind: canvas
      tone: neutral
      lines[6]: "{","  \"trace\": \"7f3a…c21\",","  \"order\": 88120,","  \"tries\": 3,","  \"host\": \"web-2\"","}"
    - kind: toggle
      text: 新しい行を追いかける
      on: true
~~~

---

**🚦 CIの実行結果**

失敗した実行の題、段ごとの経過、環境と版の升目、合格した数、失敗の知らせ、失敗したログ、やり直すボタン

~~~toon
ui-mock:
  title: CIの実行結果
  chrome: browser
  window_title: ci.example/kakeibo/1042
  parts[8]:
    - kind: text
      text: ✕ 失敗 #1042 税の端数を切り捨てる
      look: heading
    - kind: text
      text: "⎇ fix-round ・ 10:38 開始 ・ 合わせて 3 分 12 秒"
      look: muted
    - kind: timeline
      items[5]{text,note,time,state}:
        取り出し,"",4 秒,done
        準備,前回の控えを使いました,21 秒,done
        書き方の検査,"",38 秒,done
        ✕ 試験,6 組のうち 1 組が失敗,2 分 9 秒,now
        配布,試験が通らないので飛ばしました,—,todo
    - kind: cells
      rows[3]:
        - [4]: "",版 3.12,版 3.13,版 3.14
        - [4]: 環境 A,"✓ 1:32","✓ 1:30","✓ 1:28"
        - [4]: 環境 B,"✓ 1:58","✓ 1:55","✕ 2:09"
      header: true
      chosen[1]: "✕ 2:09"
      off: []
      tones[6]{cell,tone}:
        r2c2,success
        r2c3,success
        r2c4,success
        r3c2,success
        r3c3,success
        r3c4,danger
      look: grid
    - kind: progress
      text: テスト 212 / 214 合格
      value: 99
    - kind: toast
      text: 2件のテストが失敗しました
      icon: ✕
      tone: danger
    - kind: canvas
      text: 環境 B ・ 版 3.14
      tone: danger
      lines[3]: "test_report.py:14",E  印刷を 30 秒待ちましたが,E  返事がありません
    - kind: buttons
      items[2]{label,tone,mark}:
        全部やり直す,neutral,""
        失敗だけやり直す,accent,cursor
~~~
---
**👆 CIの実行結果**

動くところ: 開け閉めする・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: 🚦 CIの実行結果
    blocks[5]:
      - type: stepper
        label: "実行 #3051"
        current: 3
        steps[4]{label,note}:
          取得,6秒
          ビルド,1分40秒
          テスト,失敗
          配備,待ち
      - type: table
        caption: ジョブ
        headers[3]: ジョブ,時間,結果
        rows[4]:
          - [3]: lint,18秒,✅
          - [3]: build,1分40秒,✅
          - [3]: test (3.13),2分02秒,❌
          - [3]: deploy,—,⏸
      - type: progress
        label: テスト合格
        value: 212
        maximum: 214
      - type: accordion
        items[2]{text,note,open}:
          test (3.13) のログ,"test_fit_empty: ZeroDivisionError / test_fit_one: 幅が 0 になる",true
          成果物 2件,build.zip と coverage.xml,
      - type: notice
        tone: warn
        title: 失敗
        text: 2件のテストが失敗したため、配備は止まっています。
~~~

---

**🚦 CIの待ち行列**
部屋の壁に掛ける画面。大きな待ち本数の下に、駅の発車案内のような順番表

~~~toon
ui-mock:
  title: CIの待ち行列
  chrome: tv
  theme: dark
  parts[4]:
    - kind: text
      text: "ビルドの順番 ・ 12月28日（月）10:42"
      look: muted
    - kind: text
      text: 待ち 3 本
      look: display
    - kind: cells
      look: grid
      header: true
      rows[6]:
        - [4]: 番号,枝,いま,終わる目安
        - [4]: "#1045",main,1号機,"10:44"
        - [4]: "#1046",fix-round,2号機,"10:46"
        - [4]: "#1047",docs,次,"10:49"
        - [4]: "#1048",search,2番目,"10:51"
        - [4]: "#1049",update-a,3番目,"10:54"
      chosen[2]: 1号機,2号機
    - kind: toast
      tone: warning
      icon: 🔧
      text: 3号機は点検中です。いまは 2 台で順番に回しています
~~~

---

**📈 監視盤**
大きな数字と線のグラフを1組にした3列、下に台ごとの線と警報の状態

~~~toon
ui-mock:
  title: 監視盤
  chrome: browser
  theme: dark
  window_title: monitor.example/注文
  parts[3]:
    - kind: tabs
      look: segments
      items[4]: 15分,1時間,6時間,1日
      selected: 2
    - kind: columns
      items[3]:
        - title: 応答の速さ
          parts[3]:
            - kind: text
              text: 184 ms
              look: display
            - kind: image
              lines[1]:
                - [18]: 0,4,8,11,16,0,24,18,32,7,40,40,48,25,56,11,64,7
            - kind: text
              text: 95% がこれより速い
              look: muted
        - title: 1秒の要求
          parts[3]:
            - kind: text
              text: "1,240"
              look: display
            - kind: image
              lines[1]:
                - [18]: 0,0,8,4,16,11,24,15,32,25,40,33,48,36,56,33,64,40
            - kind: text
              text: きのうの同じ時刻より +18%
              look: muted
        - title: 失敗の割合
          parts[3]:
            - kind: text
              text: 0.25%
              look: display
            - kind: image
              lines[2]:
                - [18]: 0,4,8,4,16,0,24,4,32,7,40,40,48,15,56,4,64,5
                - [4]: 0,33,64,33
              labels[1]{x,y,text}:
                6,38,1%
            - kind: text
              text: 1% の線をこえたら警報
              look: muted
    - kind: columns
      items[2]:
        - title: 台ごとの CPU
          wide: true
          parts[1]:
            - kind: image
              lines[3]:
                - [18]: 0,18,12,21,25,25,38,28,50,33,62,40,75,37,88,36,100,39
                - [18]: 0,16,12,18,25,20,38,27,50,28,62,35,75,36,88,31,100,33
                - [18]: 0,0,12,2,25,1,38,3,50,4,62,3,75,4,88,4,100,5
              labels[3]{x,y,text}:
                112,40,web-1
                112,33,web-2
                112,5,db-1
              text: いま web-1 54% ・ web-2 47% ・ db-1 16%
        - title: 警報
          parts[1]:
            - kind: rows
              items[3]{text,icon,note}:
                失敗が多い,✓,"10:19 に収まった"
                空き容量,✓,68% 空き
                証明書,!,残り 12 日
~~~

---

**🟩 稼働状況のページ**
90日を1日1ますの面で見せ、止まった日だけ目立たせて、直近の障害の経過を続ける

~~~toon
ui-mock:
  title: 稼働状況のページ
  chrome: browser
  window_title: status.example
  parts[8]:
    - kind: toast
      tone: success
      icon: ✓
      text: いまは全部ふつうに動いています
    - kind: text
      text: 注文の受け付け ・ 90 日
      look: heading
    - kind: cells
      rows[9]:
        - [11]: 9/30,■,■,■,■,■,■,■,■,■,■
        - [11]: 10/10,■,■,■,■,■,■,■,■,■,■
        - [11]: 10/20,■,■,■,✕,■,■,■,■,■,■
        - [11]: 10/30,■,■,■,■,■,■,■,■,■,■
        - [11]: 11/9,■,■,■,■,■,▲,■,■,■,■
        - [11]: 11/19,■,■,■,■,■,■,■,■,■,■
        - [11]: 11/29,■,■,■,■,■,■,■,■,■,■
        - [11]: 12/9,■,■,■,■,■,■,■,■,■,■
        - [11]: 12/19,■,■,▲,■,■,■,■,■,■,■
      chosen[2]: ✕,▲
      tones[3]{cell,tone}:
        ■,success
        ▲,warning
        ✕,danger
    - kind: text
      text: ■ ふつう　▲ 遅い　✕ 停止　・ 1行が 10 日、右下が今日 12/28
      look: muted
    - kind: pairs
      items[3]{label,value,look}:
        動いていた割合,99.97%,""
        停止 10/23,41 分,""
        遅い 11/14・12/21,2 日,""
    - kind: divider
      text: 12/21（月） 応答が遅い
    - kind: timeline
      items[3]{time,text,note,state}:
        "14:36",解決しました,34 分間、画面が出るまで遅くなりました,done
        "14:15",原因が分かりました,増えた要求に台数が足りず、1 台足しています,done
        "14:02",調べています,"",done
    - kind: buttons
      items[1]{label,tone,mark}:
        🔔 障害のお知らせを受け取る,neutral,""
~~~

---

**📘 APIの説明書**
左に目次、中央に引数の表、右に応答の見本を並べる3列の読み物

~~~toon
ui-mock:
  title: APIの説明書
  chrome: browser
  window_title: docs.example/api/orders
  parts[2]:
    - kind: columns
      items[3]:
        - title: 目次
          parts[1]:
            - kind: canvas
              lines[8]:
                - "はじめに"
                - "認証"
                - "▾ 注文"
                - "   一覧"
                - "   作る"
                - "  ▸1件を見る"
                - "▸ 商品"
                - "まちがいの番号"
        - title: 注文を1件見る
          wide: true
          parts[5]:
            - kind: chip
              text: GET
            - kind: chip
              text: "/v1/orders/{id}"
            - kind: table
              rows[3]:
                - [3]: 引数,型,意味
                - [3]: id *,整数,注文の番号
                - [3]: with,文字,lines で明細つき
            - kind: text
              text: * は必ず書く
              look: muted
            - kind: table
              rows[4]:
                - [2]: 番号,意味
                - [2]: "200",見つかった
                - [2]: "401",認証がない
                - [2]: "404",その番号がない
        - title: 応答の見本
          parts[3]:
            - kind: tabs
              look: segments
              items[2]: "200","404"
            - kind: canvas
              lines[8]:
                - "{"
                - "  \"id\": 88120,"
                - "  \"state\": \"paid\","
                - "  \"yen\": 1650,"
                - "  \"lines\": ["
                - "    {\"yen\": 1200},"
                - "    {\"yen\": 450}"
                - "]}"
            - kind: buttons
              items[1]{label,tone,mark}:
                ⧉ 写す,neutral,""
    - kind: buttons
      items[2]{label,tone,mark}:
        ‹ 作る,neutral,""
        商品の一覧 ›,neutral,""
~~~

---

**📮 APIを試す画面**
送る側と返ってきた側を1本の線で上下に分け、結果の番号・時間・大きさを札にする

~~~toon
ui-mock:
  title: APIを試す画面
  chrome: window
  window_title: APIを試す
  parts[10]:
    - kind: select
      items[2]: POST,開発の環境
    - kind: input
      leading: 🔗
      text: dev.example/v1/orders
      trailing: ➤
    - kind: tabs
      items[4]: 本文 ●,見出し 3,認証 🔒,引数
      selected: 1
    - kind: canvas
      lines[1]:
        - "{ \"goods\": 31, \"count\": 0 }"
    - kind: divider
      text: 応答
    - kind: chip
      text: 422 中身のまちがい
    - kind: chip
      text: 86 ms
    - kind: chip
      text: 46 B
    - kind: canvas
      lines[2]:
        - "{ \"field\": \"count\","
        - "  \"error\": \"1 以上で\" }"
      tone: danger
    - kind: rows
      items[3]{text,icon,note}:
        POST /v1/orders,✕,422 ・ いま
        POST /v1/orders,✓,201 ・ 3 分前
        GET /v1/goods/31,✓,200 ・ 5 分前
~~~

---

**🗄 データベースの表とクエリ**

場所のパンくず、表の一覧とクエリ・結果の2列、行を足す操作

~~~toon
ui-mock:
  title: データベースの表とクエリ
  chrome: window
  window_title: 問い合わせ 1.sql
  parts[3]:
    - kind: breadcrumb
      items[3]: 帳票DB,public,orders
    - kind: columns
      items[2]:
        - title: 見本の店 ・ 4 表
          wide: false
          parts[2]:
            - kind: pairs
              items[4]{label,value,look}:
                orders,"125",""
                lines,"318",""
                goods,"64",""
                users,"47",""
            - kind: checklist
              items[1]{text,checked}:
                読むだけにする,true
        - title: ""
          wide: true
          parts[4]:
            - kind: canvas
              tone: neutral
              lines[4]: "SELECT month, count(*),","       sum(yen), avg(yen)",FROM   orders,GROUP  BY month;
            - kind: buttons
              items[2]{label,tone,mark}:
                実行,accent,cursor
                ⏱ 手順を見る,neutral,""
            - kind: cells
              rows[4]:
                - [4]: month,count,sum,avg
                - [4]: "10","42","128,520","3,060"
                - [4]: "11","39","119,730","3,070"
                - [4]: "12","44","134,200","3,050"
              header: true
              chosen: []
              off: []
              tones: []
              look: grid
            - kind: text
              text: 3 行 ・ 12 ms
              look: muted
    - kind: buttons
      items[2]{label,tone,mark}:
        ＋ 行を足す,neutral,""
        CSVで出す,neutral,""
~~~

---

**🕸️ 表の関係図**
4つの表を箱と線でつなぎ、選んだ表の列だけを下に開く

~~~toon
ui-mock:
  title: 表の関係図
  chrome: window
  window_title: 関係図 — 見本の店
  parts[4]:
    - kind: image
      lines[8]:
        - [10]: 0,72,80,72,80,112,0,112,0,72
        - [10]: 200,72,280,72,280,112,200,112,200,72
        - [10]: 0,0,80,0,80,40,0,40,0,0
        - [10]: 200,0,280,0,280,40,200,40,200,0
        - [10]: 205,5,275,5,275,35,205,35,205,5
        - [4]: 80,92,200,92
        - [4]: 80,20,200,20
        - [4]: 240,72,240,40
      labels[13]{x,y,text}:
        40,92,users
        240,92,orders
        40,20,goods
        240,20,lines
        90,102,"1"
        140,102,user_id
        190,102,n
        90,30,"1"
        140,30,goods_id
        190,30,n
        250,64,"1"
        250,48,n
        206,56,order_id
      text: 二重の枠＝選んだ表 ・ 1 と n は件数の対応
    - kind: breadcrumb
      items[2]: 見本の店,lines
    - kind: table
      rows[5]:
        - [3]: 列,型,つながる先
        - [3]: id,整数 🔑,—
        - [3]: order_id,整数,orders.id
        - [3]: goods_id,整数,goods.id
        - [3]: count,整数,—
    - kind: radio
      items[2]: ぜんぶの列を出す,鍵の列だけ出す
      selected: 1
~~~

---

**🚀 環境ごとの版**
開発・確認・本番を左から右へ並べ、版の数字を大きく出して次へ進めるボタンを置く

~~~toon
ui-mock:
  title: 環境ごとの版
  chrome: browser
  window_title: deploy.example/kakeibo
  parts[3]:
    - kind: columns
      items[3]:
        - title: 開発
          parts[4]:
            - kind: text
              text: 1.5.0
              look: display
            - kind: chip
              text: ✓ 試験 12/12
            - kind: text
              text: "10:20 自動で配置"
              look: muted
            - kind: buttons
              items[1]{label,tone,mark}:
                確認へ →,neutral,""
        - title: 確認
          parts[4]:
            - kind: text
              text: 1.4.3
              look: display
            - kind: chip
              text: ✓ 確認 3/3
            - kind: text
              text: "12/25 16:05 見本 花子"
              look: muted
            - kind: buttons
              items[1]{label,tone,mark}:
                本番へ →,accent,cursor
        - title: 本番
          parts[4]:
            - kind: text
              text: 1.4.2
              look: display
            - kind: chip
              text: ● 稼働 100%
            - kind: text
              text: "12/24 11:00 見本 太郎"
              look: muted
            - kind: buttons
              items[1]{label,tone,mark}:
                ↩ 1.4.1 に戻す,danger,""
    - kind: accordion
      items[2]{text,open}:
        1.4.3 で変わること（本番との差 4 件）,true
        1.5.0 で変わること（確認との差 11 件）,false
    - kind: toast
      tone: warning
      icon: ⏸
      text: 年末の凍結：12/29〜1/3 は本番へ出せません
~~~

---

**🎚️ 機能の切り替え**
1つの機能を何%の人に見せるか、つまみと条件で決める小さな窓

~~~toon
ui-mock:
  title: 機能の切り替え
  chrome: dialog
  window_title: 新しい検索 — search-v2
  parts[6]:
    - kind: toggle
      text: 本番で見せる
      on: true
    - kind: slider
      text: 見せる人の割合
      value: 25
    - kind: stepper
      items[4]: 5%,25%,50%,全員
      selected: 2
    - kind: checklist
      items[3]{text,checked}:
        社内の人にはいつも見せる,true
        失敗が 1% を超えたら自動で切る,true
        古い版の人にも見せる,false
    - kind: pairs
      items[2]{label,value,look}:
        いま見えている人,約 310 人,""
        対象の人 全部,"1,240 人",muted
    - kind: buttons
      items[2]{label,tone,mark}:
        いますぐ切る,danger,""
        25% で保存,accent,cursor
~~~

---

**⏰ 予定実行の一覧**
今日の24時間を12ます×2段で見せ、下に合図の式と次の時刻の表

~~~toon
ui-mock:
  title: 予定実行の一覧
  chrome: browser
  window_title: schedule.example
  parts[5]:
    - kind: text
      text: 今日 12月28日（月）
      look: heading
    - kind: cells
      rows[2]:
        - [12]: 0✓,1,2✓,3✕,4,5,6✓,7,8,9,10,11
        - [12]: 12,13,14,15,16,17,18,19,20,21,22,23
      chosen[2]: 12,18
      tones[6]{cell,tone}:
        0✓,success
        2✓,success
        3✕,danger
        6✓,success
        "12",info
        "18",info
    - kind: text
      text: "いま 10:42 ・ ✓ 動いた　✕ 失敗　太い枠 これから"
      look: muted
    - kind: table
      rows[5]:
        - [4]: 名前,合図,前回,次
        - [4]: 見回り,0 */6 * * *,"✓ 06:00","今日 12:00"
        - [4]: 夜の控え,30 2 * * *,"✓ 02:30","明日 02:30"
        - [4]: 週の集計,0 3 * * 1,"✕ 03:00","1/4 03:00"
        - [4]: 月の締め,0 4 1 * *,✓ 12/1,"1/1 04:00"
    - kind: card
      title: ✕ 週の集計が失敗
      text: 表の読み取りが 10 分で時間切れになりました
      action: ▶ いま動かす
      tone: danger
~~~

---

**📓 ノートブック**
文章・式・表・図のますを番号つきで縦に積む計算ノート

~~~toon
ui-mock:
  title: ノートブック
  chrome: plain
  parts[10]:
    - kind: text
      text: 落ちる距離をためす
      look: heading
    - kind: text
      text: 空気の抵抗は無いことにして、1 秒ごとに h = 4.9 t² を計算する。
    - kind: text
      text: "入力 [1]"
      look: muted
    - kind: canvas
      lines[2]:
        - "t = range(5)"
        - "h = [4.9 * x**2 for x in t]"
    - kind: text
      text: "結果 [1]"
      look: muted
    - kind: cells
      look: grid
      rows[2]:
        - [6]: t 秒,0,1,2,3,4
        - [6]: h m,"0.0","4.9","19.6","44.1","78.4"
    - kind: text
      text: "入力 [2]"
      look: muted
    - kind: canvas
      lines[1]:
        - "plot(t, h)"
    - kind: image
      lines[2]:
        - [18]: 0,0,12,1,25,2,38,6,50,10,62,16,75,22,88,31,100,40
        - [6]: 0,40,0,0,100,0
      dots[4]:
        - [3]: 25,2,1.5
        - [3]: 50,10,1.5
        - [3]: 75,22,1.5
        - [3]: 100,40,1.5
      labels[6]{x,y,text}:
        0,-6,"0"
        25,-6,"1"
        50,-6,"2"
        75,-6,"3"
        100,-6,4 秒
        84,40,78.4 m
      text: 横：秒 ・ 縦：m
    - kind: buttons
      items[2]{label,tone,mark}:
        ＋ 式,neutral,""
        ＋ 文章,neutral,""
~~~

---

**🐞 デバッガー**
進める・止めるの大きなボタンの下で、止まった行と、そのときの変数を左右に並べる

~~~toon
ui-mock:
  title: デバッガー
  chrome: window
  theme: dark
  window_title: 止まりました — total.py 4行目
  parts[4]:
    - kind: cells
      look: keys
      rows[1]:
        - [5]: ▶ 続ける,⤼ 1行,↓ 中へ,↑ 外へ,■ 止める
      chosen[1]: ⤼ 1行
    - kind: columns
      items[2]:
        - title: total.py
          wide: true
          parts[2]:
            - kind: canvas
              lines[5]:
                - "   1  def total(rows):"
                - "   2      s = 0"
                - "   3      for r in rows:"
                - "●▶ 4          s += r[\"yen\"]"
                - "   5      return s"
            - kind: toast
              tone: danger
              icon: ✕
              text: "KeyError: 'yen'"
        - title: 変数
          parts[3]:
            - kind: pairs
              items[3]{label,value,look}:
                rows,3 件,""
                r,"{}",""
                s,"420",""
            - kind: divider
              text: 見張る式
            - kind: pairs
              items[2]{label,value,look}:
                rows.index(r),"2",""
                len(r),"0",""
    - kind: breadcrumb
      items[3]: main 18行,report 7行,total 4行
    - kind: input
      leading: ❯
      text: "rows[1]  →  {\"yen\": 120}"
      trailing: ↵
~~~

---

**⏱️ 性能の内訳**
1回の要求を入れ子の横棒に開き、どこで待ったかを左右の位置で読ませる

~~~toon
ui-mock:
  title: 性能の内訳
  chrome: browser
  window_title: trace.example/7f3a
  parts[4]:
    - kind: text
      text: GET /orders ・ 842 ms
      look: heading
    - kind: bars
      items[8]{label,from,value,note,tone}:
        全体,0,100,842 ms,neutral
        ├ 認証,0,5,42 ms,info
        ├ 注文を読む,5,32,269 ms,accent
        │ └ 表を読む,7,28,236 ms,accent
        ├ 在庫を聞く,37,53,447 ms,warning
        │ ├ 1回目 ✕,37,36,300 ms,danger
        │ └ 2回目,75,15,130 ms,success
        └ 画面を作る,90,10,84 ms,info
    - kind: card
      title: 在庫を聞くのに 53%
      text: 1回目が 300 ms で時間切れになり、やり直しています
      note: 同じ形の遅い要求：この1時間に 36 回
      tone: warning
    - kind: stats
      items[3]{label,value}:
        95% はこの内,184 ms
        この要求,842 ms
        呼び出し,5 回
~~~

---

**🌡️ 端末の資源**
核ごとの棒を左、記憶と円盤を右に置き、重い順の処理と下端のキー割り当てを並べる

~~~toon
ui-mock:
  title: 端末の資源
  chrome: panel
  theme: dark
  window_title: web-1 ・ 8日 4時間 動作中
  parts[3]:
    - kind: columns
      items[2]:
        - title: CPU 45%
          parts[1]:
            - kind: bars
              items[4]{label,from,value,note,tone}:
                "1",0,72,72%,warning
                "2",0,38,38%,success
                "3",0,55,55%,success
                "4",0,15,15%,success
        - title: 記憶
          parts[4]:
            - kind: progress
              text: メモリ
              value: 70
            - kind: text
              text: 11.2 / 16 GB
              look: muted
            - kind: progress
              text: 円盤
              value: 62
            - kind: text
              text: 319 / 512 GB
              look: muted
    - kind: table
      rows[5]:
        - [4]: 番号,名前,CPU,メモリ
        - [4]: "4120",▸ 試験の実行,41%,2.1 GB
        - [4]: "3307",データベース,27%,3.4 GB
        - [4]: "2981",編集の道具,19%,1.8 GB
        - [4]: "1",はじめの処理,0%,0.1 GB
    - kind: cells
      rows[1]:
        - [4]: F3 探す,F5 並べる,F9 止める,F10 出る
      chosen[1]: F9 止める
~~~

---

**🔬 ブラウザの開発者ツール**
上に札、左に要素の木、右に効いている見た目と余白の入れ子図

~~~toon
ui-mock:
  title: ブラウザの開発者ツール
  chrome: window
  window_title: 検証 — example.jp
  parts[5]:
    - kind: tabs
      items[4]: 要素,記録 ⚠2,通信,容量
      selected: 1
    - kind: columns
      items[2]:
        - title: 要素
          parts[2]:
            - kind: canvas
              lines[7]:
                - "<body>"
                - " ▸ <header>"
                - " ▾ <form class=\"search\">"
                - "     <label>"
                - "  ▶  <input>  ← 選択中"
                - "     <button>"
                - "   </form>"
            - kind: breadcrumb
              items[3]: body,form.search,input
        - title: 余白
          parts[2]:
            - kind: cells
              look: grid
              rows[5]:
                - [5]: 外側,"","16","",""
                - [5]: "",内側,"8","",""
                - [5]: "16","8",304×40,"8","16"
                - [5]: "","","8","",""
                - [5]: "","","16","",""
              chosen[1]: 304×40
              tones[5]{cell,tone}:
                外側,warning
                "16",warning
                内側,success
                "8",success
                304×40,info
            - kind: text
              text: 全体 352 × 88 px
              look: muted
    - kind: divider
      text: input に効いている見た目
    - kind: pairs
      items[5]{label,value,look}:
        width,304px,""
        padding,8px,""
        margin,16px,""
        margin,"0",strike
        color,文字の色,""
    - kind: input
      leading: ›
      text: $0.value.length
      trailing: ↵
~~~

---

**📟 夜の呼び出し**
鳴ったスマホの1画面。次の人へ回るまでの大きな残り時間、何が起きたか、誰に鳴らしたかの経過

~~~toon
ui-mock:
  title: 夜の呼び出し
  chrome: phone
  theme: dark
  window_title: 当番の呼び出し（見本）
  parts[9]:
    - kind: statusbar
      time: "3:12"
      icons[3]: 🔕,📶,🔋
    - kind: text
      text: 次の人へ回るまで
      look: muted
    - kind: text
      text: "2:48"
      look: display
    - kind: card
      title: 🚨 注文の失敗が 12%
      text: ふだんは 0.3% 以下。5 分つづいています
      note: web-1・web-2
      tone: danger
    - kind: timeline
      items[4]{time,text,note,state}:
        "3:07",失敗が増えはじめる,"",done
        "3:09",当番1 見本 太郎,返事なし,done
        "3:12",当番2 あなた,鳴っています,now
        "3:15",当番3 見本 花子,返事がなければ回ります,todo
    - kind: buttons
      items[2]{label,tone,mark}:
        次の人へ,neutral,""
        受け取る,accent,cursor
    - kind: chip
      text: 📈 監視盤
    - kind: chip
      text: 📜 ログ
    - kind: chip
      text: 📖 手順書
~~~

---

**🐞 課題の一覧**

未完了と完了のタブ、検索、ラベルごとの件数、課題の行、ページ送り

~~~toon
ui-mock:
  title: 課題の一覧
  chrome: browser
  window_title: code.example/issues
  parts[8]:
    - kind: tabs
      items[2]: 未完了 12,完了 87
      selected: 1
    - kind: input
      text: "is:open label:bug"
      leading: ⌕
    - kind: chip
      text: 不具合 5
    - kind: chip
      text: 改善 6
    - kind: chip
      text: 質問 1
    - kind: rows
      items[4]{text,icon,note}:
        "#482 保存ボタンが二重に反応する",🐞,2 時間前
        "#479 スマホで表がはみ出す",🐞,昨日
        "#471 ダークテーマの追加",✨,3 日前
        "#466 README の手順が古い",📄,先週
    - kind: pagination
      count: 5
      selected: 1
    - kind: fab
      icon: ＋
      label: 新しい課題
      tone: accent
~~~

---

**🗝 API キーの管理**

1 度だけ表示の注意、キーの表、名前と権限を選んで作る

~~~toon
ui-mock:
  title: API キーの管理
  chrome: browser
  window_title: app.example/settings/keys
  parts[6]:
    - kind: text
      text: API キー
      look: heading
    - kind: toast
      text: キーは作成時に 1 度だけ表示されます
      icon: 🔑
      tone: warning
    - kind: table
      rows[3]:
        - [4]: 名前,末尾,作成日,最終利用
        - [4]: 本番,…9f3a,2026/10/01,今日
        - [4]: 検証,…1c07,2026/12/20,未使用
    - kind: field
      text: 夜間バッチ
      label: 新しいキーの名前
      invalid: false
    - kind: radio
      items[2]: 読み取りのみ,読み書き
      selected: 2
    - kind: buttons
      items[2]{label,tone,mark}:
        作成する,accent,""
        選んだキーを失効,danger,""
~~~
---
**🎫 課題票の詳細**

ラベル、やりとり、作業のチェック、コメントの欄

~~~toon
ui-mock:
  title: 課題票の詳細
  chrome: browser
  window_title: tracker.example.com/issues/128
  theme: light
  parts[3]:
    - kind: breadcrumb
      items[3]: 開発,課題,"#128"
    - kind: text
      text: 印刷すると表の右端が切れる
      look: heading
    - kind: columns
      items[2]:
        - wide: true
          parts[4]:
            - kind: bubble
              text: A4縦で5列目が欠けます。横向きなら入ります。
              side: left
              reaction: 👀
            - kind: checklist
              items[3]{text,checked}:
                再現する手順を書く,true
                列幅の計算を直す,false
                印刷の確認を足す,false
            - kind: input
              leading: 💬
              text: コメントを書く
            - kind: buttons
              items[2]{label,tone,mark}:
                コメントする,accent,cursor
                閉じる,neutral,
        - title: 詳細
          parts[4]:
            - kind: chip
              text: 🟢 オープン
            - kind: chip
              text: 🏷 不具合
            - kind: chip
              text: 👤 田中
            - kind: pairs
              items[3]{label,value}:
                優先度,高
                期限,12/25
                関連,"#131"
~~~
---
**👆 課題票の詳細**

動くところ: 印を付ける

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: 🐞 課題票の詳細
    blocks[5]:
      - type: breadcrumb
        items[3]{label,href}:
          開発,"#"
          課題,"#"
          "#128 印刷すると表の右端が切れる",""
      - type: badges
        items[3]:
          - text: オープン
            status: pass
          - 不具合
          - 担当 田中
      - type: bubbles
        items[3]{who,text,side,reaction}:
          鈴木,A4縦で5列目が欠けます。横向きなら入ります。,,👀
          田中,列幅の合計が用紙の幅を超えていました。直します。,right,
          鈴木,お願いします。,,👍
      - type: checklist
        title: やること
        items[3]{text,checked,note}:
          再現する手順を書く,true,
          列幅の計算を直す,,
          印刷の確認を足す,,A4縦と横
      - type: kv
        rows[3]:
          - [2]: 優先度,高
          - [2]: 期限,12/25
          - [2]: 関連,"#131"
~~~
---
**📟 監視アラートの一覧**

件数、鳴っているアラート、消音の切り替え

~~~toon
ui-mock:
  title: 監視アラートの一覧
  chrome: phone
  window_title: アラート
  theme: dark
  parts[8]:
    - kind: statusbar
      time: "03:14"
      icons[3]: 🔔,📶,🔋
    - kind: appbar
      leading: ☰
      title: アラート
      actions[2]: 🔍,⚙
    - kind: stats
      items[3]{label,value}:
        発生中,"2"
        確認済み,"1"
        復旧,"7"
    - kind: card
      title: 🔴 帳票サーバー 応答なし
      text: 3分間 応答が返っていません
      note: "03:11 から"
      action: 確認する
      tone: danger
    - kind: card
      title: 🟡 ディスク残り 12%
      text: 保管庫1 の空きが減っています
      note: "02:40 から"
      action: 確認する
      tone: warning
    - kind: canvas
      text: 応答時間（直近30分）
      lines[4]:
        - "5s┤                  ▂▆██"
        - "  ┤            ▁▂▃▅▇████"
        - "1s┤▁▁▂▁▁▂▂▁▂▃▄▅█████████"
        - "  └─────────┬─────────┬─"
    - kind: toggle
      text: 1時間だけ通知を止める
      on: false
    - kind: nav
      selected: 1
      items[4]{label,icon}:
        発生中,🔔
        履歴,◷
        当番,👤
        設定,⚙
~~~
---
**👆 監視アラートの一覧**

動くところ: 札で絞り込む・スイッチで出し分ける・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🚨 監視アラートの一覧
    blocks[4]:
      - type: stats
        items[3]:
          - [2]: 発生中,2
          - [2]: 確認済み,1
          - [2]: 復旧,7
      - type: filter
        label: 状態
        one: true
        tags[3]: 🔴 重大,🟡 注意,🟢 復旧
        items[5]{icon,text,tags,href}:
          🔴,帳票サーバー 応答なし（03:11 から）,🔴 重大,
          🟡,ディスク残り 12%（02:40 から）,🟡 注意,
          🟡,待ち行列が長い（確認済み）,🟡 注意,
          🟢,証明書の期限（更新済み）,🟢 復旧,
          🟢,メモリ使用量（01:05 復旧）,🟢 復旧,
      - type: switch
        label: 🔕 1時間だけ通知を止める
        blocks[1]:
          - type: notice
            tone: warn
            title: 停止中
            text: 04:14 まで通知しません。重大なものは当番に届きます。
        off[1]:
          - type: text
            text: 通知は届く状態です。
            muted: true
      - type: stepper
        look: timeline
        label: 今夜の出来事
        current: 3
        steps[3]{time,label,note}:
          "01:05",メモリ使用量が復旧した,
          "02:40",ディスク残りが 12% を下回った,保管庫1
          "03:11",帳票サーバーが応答なしになった,3分間 応答なし
~~~
---
**🧪 APIコンソール**

メソッド、アドレス、パラメータ、返ってきた JSON

~~~toon
ui-mock:
  title: APIコンソール
  chrome: browser
  window_title: api.example.com/console
  theme: light
  parts[1]:
    - kind: columns
      items[2]:
        - title: 要求
          wide: true
          parts[5]:
            - kind: select
              text: メソッド
              items[2]: GET,v2
            - kind: field
              label: パス
              text: /orders?status=open&limit=2
            - kind: tabs
              selected: 1
              items[3]: パラメータ,ヘッダー,本文
            - kind: table
              rows[3]:
                - [2]: 名前,値
                - [2]: status,open
                - [2]: limit,"2"
            - kind: buttons
              items[2]{label,tone,mark}:
                送る,accent,cursor
                curl を写す,neutral,
        - title: 応答
          wide: true
          parts[3]:
            - kind: chip
              text: 🟢 200 OK
            - kind: chip
              text: ⏱ 84ms
            - kind: canvas
              text: 応答の本文
              lines[7]:
                - "{"
                - "  \"total\": 2,"
                - "  \"orders\": ["
                - "    {\"id\": 1001, \"status\": \"open\"},"
                - "    {\"id\": 1002, \"status\": \"open\"}"
                - "  ]"
                - "}"
~~~
---
**👆 APIコンソール**

動くところ: タブで切り替える・開け閉めする

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: 🔌 APIコンソール
    blocks[2]:
      - type: tabs
        look: select
        tabs[3]:
          - label: GET /orders
            blocks[3]:
              - type: table
                caption: パラメータ
                headers[2]: 名前,値
                rows[2]:
                  - [2]: status,open
                  - [2]: limit,2
              - type: badges
                items[2]:
                  - text: 200 OK
                    status: pass
                  - 84ms
              - type: output
                text: "{\n  \"total\": 2,\n  \"orders\": [\n    {\"id\": 1001, \"status\": \"open\"},\n    {\"id\": 1002, \"status\": \"open\"}\n  ]\n}"
          - label: GET /orders/9999
            blocks[2]:
              - type: badges
                items[2]:
                  - text: 404 Not Found
                    status: fail
                  - 31ms
              - type: output
                text: "{\n  \"error\": \"order not found\"\n}"
          - label: POST /orders
            blocks[2]:
              - type: badges
                items[2]:
                  - text: 201 Created
                    status: pass
                  - 120ms
              - type: output
                text: "{\n  \"id\": 1003,\n  \"status\": \"open\"\n}"
      - type: accordion
        items[2]{text,note,open}:
          応答ヘッダー,content-type は application/json、残り回数は 58 です。,
          curl,"curl -H 'Authorization: Bearer ***' 'https://api.example.com/orders?status=open&limit=2'",
~~~
:::
::::

## 🎒 学ぶ・調べる

- 👆 発表の自己採点・答えを隠すまぎらわしい英単語・元素を仲間で絞る・質問掲示板のスレッド・語学学習のレッスン・成績表
- 🖼 学校の時間割・授業参観のお便り・座席表で出欠をとる・漢字の書き取り・かけ算の筆算ドリル・九九の表・模擬試験の解答画面・英文の並べ替え・発音の練習・動画講座の受講画面・タイピング練習・日本地図のクイズ・元素の周期表・昆虫図鑑の1ページ・楽譜とピアノの鍵盤・ブロックでプログラミング・研究ノート・論文の検索結果・クイズの結果・成績のふりかえり・質問掲示板のスレッド・語学学習のレッスン・成績表・辞書

::::details 🎒 学ぶ・調べる（絵 24・動く版 6）
:::samples 🎒 学ぶ・調べる（絵 24・動く版 6）
**👆 発表の自己採点**

答えを選ぶと、選んだ数と12点満点の合計が変わる

~~~toon
blocks[1]:
  - type: tally
    label: 🎤 発表の自己採点（12点満点）
    unit: 点
    note: 点の低い行が、つぎの発表で直すところ
    choices[4]{text,value}:
      よくできた,3
      できた,2
      もう少し,1
      まだ,0
    items[4]{icon,text,note}:
      📣,いちばん後ろの席まで声がとどいた,
      👀,原稿ではなく聞く人を見て話した,
      🧭,はじめに結論を言った,理由はそのあと
      ⏱,決められた時間におさまった,
~~~

---

**👆 答えを隠すまぎらわしい英単語**

単語を押すと意味と例文が開き、前に開いた答えは閉じる。おぼえた組に印をつけると数が増える

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 📇 答えを隠す単語帳
    blocks[2]:
      - type: accordion
        one: true
        items[8]:
          - text: borrow
            blocks[1]{type,text}:
              text,借りる ── Can I borrow your pen?（ペンを借りてもいい？）
          - text: lend
            blocks[1]{type,text}:
              text,貸す ── I will lend you my pen.（わたしのペンを貸すよ。）
          - text: rise
            blocks[1]{type,text}:
              text,上がる・のぼる ── The sun rises in the east.（太陽は東からのぼる。）
          - text: raise
            blocks[1]{type,text}:
              text,上げる ── Raise your hand.（手を上げて。）
          - text: quiet
            blocks[1]{type,text}:
              text,静かな ── The library is quiet.（図書館は静かだ。）
          - text: quite
            blocks[1]{type,text}:
              text,かなり ── The test was quite easy.（テストはかなりやさしかった。）
          - text: desert
            blocks[1]{type,text}:
              text,砂漠 ── It is hot in the desert.（砂漠は暑い。）
          - text: dessert
            blocks[1]{type,text}:
              text,食後のデザート ── I had ice cream for dessert.（デザートにアイスを食べた。）
      - type: checklist
        title: おぼえた組
        items[4]{text}:
          borrow と lend
          rise と raise
          quiet と quite
          desert と dessert
~~~

---

**👆 元素を仲間で絞る**

仲間の札を押すと、その札のどれかに当てはまる元素だけが残り、件数も変わる（気体・液体・固体は、ふつうの室温のとき）

~~~toon
blocks[1]:
  - type: filter
    label: ⚗️ 身近な元素16
    tags[8]: 金属,非金属,気体,液体,固体,アルカリ金属,ハロゲン,貴ガス
    items[16]{text,note,value,tags}:
      H 水素,水をつくる元素,1番,非金属|気体
      He ヘリウム,風船・飛行船,2番,非金属|気体|貴ガス
      Li リチウム,くり返し使える電池,3番,金属|固体|アルカリ金属
      C 炭素,鉛筆のしん・ダイヤモンド,6番,非金属|固体
      N 窒素,空気の約78％,7番,非金属|気体
      O 酸素,空気の約21％,8番,非金属|気体
      F フッ素,こげつきにくいフライパンの加工,9番,非金属|気体|ハロゲン
      Ne ネオン,赤く光るネオン管,10番,非金属|気体|貴ガス
      Na ナトリウム,食塩をつくる元素,11番,金属|固体|アルカリ金属
      Al アルミニウム,アルミ缶・1円玉,13番,金属|固体
      Cl 塩素,食塩をつくる元素・水道水の消毒,17番,非金属|気体|ハロゲン
      Ar アルゴン,空気の約0.9％,18番,非金属|気体|貴ガス
      K カリウム,植物の肥料,19番,金属|固体|アルカリ金属
      Fe 鉄,鉄骨・くぎ,26番,金属|固体
      Br 臭素,赤褐色の液体,35番,非金属|液体|ハロゲン
      Hg 水銀,昔の体温計,80番,金属|液体
~~~

---

**🗓 学校の時間割**

いまの授業、週と日の切り替え、時限と曜日の升目、つぎの授業のカード、変更の知らせ、あすの持ち物

~~~toon
ui-mock:
  title: 学校の時間割
  chrome: phone
  window_title: 5年2組 時間割
  parts[7]:
    - kind: text
      text: 1月20日（水）5校時 図工のじかん
      look: heading
    - kind: tabs
      look: segments
      items[2]: 週,今日
      selected: 1
    - kind: cells
      rows[7]:
        - [6]: "",月,火,水,木,金
        - [6]: "1",国語,算数,国語,集会,算数
        - [6]: "2",算数,国語,体育,国語,理科
        - [6]: "3",社会,英語,算数,算数,理科
        - [6]: "4",体育,音楽,社会,家庭,国語
        - [6]: "5",理科,道徳,図工,家庭,体育
        - [6]: "6",クラブ,学活,図工,委員会,総合
      header: true
      chosen[1]: r6c4
      off: []
      tones[1]{cell,tone}:
        r2c5,warning
      look: grid
    - kind: card
      text: "14:25〜15:10・図工室"
      note: 持ち物　エプロンと絵の具
      title: つぎは 6校時　図工
      tone: accent
    - kind: toast
      text: あす木曜の1校時は 社会 → 学年集会（体育館）
      icon: 🔁
      tone: warning
    - kind: divider
      text: あすの持ち物
    - kind: checklist
      items[3]{text,checked}:
        国語・算数の教科書とノート,true
        体育館シューズ,true
        エプロンと三角きん（家庭科）,false
~~~

---

**📮 授業参観のお便り**
紙のお便り。上はお知らせの文と日程の明細、切り取り線の下が返事の欄。

~~~toon
ui-mock:
  title: 授業参観のお便り（見本）
  chrome: paper
  parts[10]:
    - kind: text
      text: 青葉台小学校だより 第18号（見本）
      look: muted
    - kind: text
      text: 授業参観・懇談会のご案内
      look: heading
    - kind: text
      text: 寒い日が続きますが、子どもたちは元気です。学習の様子をぜひご覧ください。
    - kind: pairs
      items[5]{label,value,look}:
        日にち,2月9日（火）,
        参観,"13:35〜14:20",
        懇談会,"14:35〜15:20",
        場所,各教室,
        持ち物,上ばき・名札,
    - kind: text
      text: ※ 駐車場はありません。徒歩でお越しください。
      look: muted
    - kind: divider
      text: ✂ きりとり
    - kind: field
      label: 年・組・お名前
      text: 5年 2組　見本 花子
    - kind: radio
      items[3]: 参観と懇談会に出席,参観だけ出席,欠席
      selected: 1
    - kind: field
      label: 連絡欄
      text: ""
    - kind: text
      text: 2月2日（火）までに担任へお出しください
~~~

---

**🪑 座席表で出欠をとる**
教室の並びのままのます目を押して出欠をつける先生の画面。右の列に人数の内訳と、家からの連絡。

~~~toon
ui-mock:
  title: 座席表で出欠をとる
  chrome: window
  window_title: 5年2組 朝の出欠（見本の名前）
  parts[2]:
    - kind: columns
      items[2]:
        - title: ▲ 黒板
          wide: true
          parts[2]:
            - kind: cells
              rows[4]:
                - [8]: 青木,石井,"",上田,江口,"",岡田,加藤
                - [8]: 木村,工藤,"",小林,斉藤,"",清水,鈴木
                - [8]: 関口,高木,"",千葉,土屋,"",中村,西田
                - [8]: 野口,原田,"",福田,松本,"",森田,山口
              chosen[1]: 高木
              off[2]: 岡田,野口
              tones[2]{cell,tone}:
                高木,warning
                野口,danger
            - kind: text
              text: 太い枠＝遅刻　消した名前＝欠席　赤＝まだ連絡なし（野口）
              look: muted
        - title: きょうの人数
          parts[2]:
            - kind: pairs
              items[4]{label,value,look}:
                出席,21人,
                遅刻,1人,
                欠席,2人,
                在籍,24人,total
            - kind: timeline
              items[3]{time,text,note,state}:
                "7:48",岡田さん 欠席,家から連絡あり,done
                "8:02",高木さん 遅刻,2校時から,done
                "8:30",野口さん 連絡なし,家へ確認する,now
    - kind: buttons
      items[2]{label,tone}:
        もどす,neutral
        職員室へ送る,accent
~~~

---

**🖋 漢字の書き取り**
練習帳の1ページ。大きな手本を線で描き、下は右から縦に読むます目。左の列はこれから書く空き。

~~~toon
ui-mock:
  title: 漢字の書き取り
  chrome: paper
  parts[5]:
    - kind: text
      text: 山（3画）
      look: heading
    - kind: image
      lines[8]:
        - [10]: 0,0,100,0,100,100,0,100,0,0
        - [4]: 50,100,50,94
        - [4]: 50,6,50,0
        - [4]: 0,50,6,50
        - [4]: 94,50,100,50
        - [4]: 50,86,50,22
        - [6]: 20,60,20,22,80,22
        - [4]: 80,60,80,14
      labels[3]{x,y,text}:
        38,84,①
        10,62,②
        90,62,③
      text: ①まん中 ②左から下をとおって右へ ③右のたて
    - kind: pairs
      items[3]{label,value}:
        音読み,サン
        訓読み,やま
        ことば,火山・山道・山びこ
    - kind: cells
      look: grid
      rows[5]:
        - [4]: "",高,山,火
        - [4]: "",い,に,山
        - [4]: "",山,の,の
        - [4]: "",と,ぼ,本
        - [4]: "",川,る,""
      chosen[1]: 山
    - kind: text
      text: 右の行から読みます。左の行に、もう一度書きましょう。
      look: muted
~~~

---

**➗ かけ算の筆算ドリル**
けたをそろえた筆算をます目で組み、線で区切る。下の数字ボタンで、いま「?」の位だけを答える。

~~~toon
ui-mock:
  title: かけ算の筆算ドリル
  chrome: phone
  window_title: 筆算ドリル
  parts[9]:
    - kind: progress
      value: 40
      text: 10問のうち 4問おわり
    - kind: cells
      rows[2]:
        - [4]: "","",4,7
        - [4]: ×,"",3,6
    - kind: divider
    - kind: cells
      rows[2]:
        - [4]: "",2,8,2
        - [4]: 1,4,1,""
      tones[2]{cell,tone}:
        r1c2,info
        r2c2,info
    - kind: divider
    - kind: cells
      rows[1]:
        - [4]: "",?,9,2
      chosen[1]: ?
    - kind: text
      text: 色のついた 百の位は 2 ＋ 4。くり上がりはありません
      look: muted
    - kind: cells
      look: keys
      rows[3]:
        - [5]: 1,2,3,4,5
        - [5]: 6,7,8,9,0
        - [5]: "","",けす,"",ヒント
    - kind: buttons
      items[1]{label,tone}:
        こたえあわせ,accent
~~~

---

**✖️ 九九の表**
おもちゃの九九ばん。81ますの表で答えが光り、7×8 と 8×7 が同じ 56 だと一目で分かる。

~~~toon
ui-mock:
  title: 九九の表
  chrome: panel
  window_title: 九九ばん
  parts[4]:
    - kind: text
      text: 7 × 8 ＝ 56
      look: display
    - kind: text
      text: 🔊 しちは ごじゅうろく（8 × 7 も同じ 56）
    - kind: cells
      header: true
      rows[10]:
        - [10]: ×,1,2,3,4,5,6,7,8,9
        - [10]: 一,1,2,3,4,5,6,7,8,9
        - [10]: 二,2,4,6,8,10,12,14,16,18
        - [10]: 三,3,6,9,12,15,18,21,24,27
        - [10]: 四,4,8,12,16,20,24,28,32,36
        - [10]: 五,5,10,15,20,25,30,35,40,45
        - [10]: 六,6,12,18,24,30,36,42,48,54
        - [10]: 七,7,14,21,28,35,42,49,56,63
        - [10]: 八,8,16,24,32,40,48,56,64,72
        - [10]: 九,9,18,27,36,45,54,63,72,81
      chosen[1]: 56
      tones[4]{cell,tone}:
        七,accent
        r1c9,accent
        八,info
        r1c8,info
    - kind: tabs
      look: segments
      items[3]: じゅんばん,ばらばら,あなあき
      selected: 1
~~~

---

**⏱ 模擬試験の解答画面**
左に1問と選択肢、右に残り時間の大きな数字と全30問の番号のます目。番号の見た目で解答の状態が分かる。

~~~toon
ui-mock:
  title: 模擬試験の解答画面
  chrome: browser
  window_title: 情報の基礎 模擬試験（見本）
  theme: light
  parts[2]:
    - kind: columns
      items[2]:
        - title: 問12
          wide: true
          parts[4]:
            - kind: text
              text: 画面の色は3つの光を混ぜて作られる。「光の三原色」の組み合わせとして正しいものを1つ選べ。
            - kind: radio
              items[4]: 赤・黄・青,赤・緑・青,赤・緑・黄,シアン・マゼンタ・イエロー
              selected: 2
            - kind: toggle
              text: あとで見直す
            - kind: buttons
              items[2]{label,tone}:
                ← 問11,neutral
                問13 →,accent
        - title: 残り時間
          parts[4]:
            - kind: text
              text: "24:36"
              look: display
            - kind: cells
              rows[6]:
                - [5]: 1,2,3,4,5
                - [5]: 6,7,8★,9,10
                - [5]: 11,12,13,14,15
                - [5]: 16,17,18,19,20
                - [5]: 21,22,23,24,25
                - [5]: 26,27,28,29,30
              chosen[1]: "12"
              off[10]: "1","2","3","4","5","6","7","9","10","11"
              tones[2]{cell,tone}:
                "12",accent
                8★,warning
            - kind: text
              text: 太い枠＝いま　線で消した番号＝解答済み　★＝見直す
              look: muted
            - kind: pairs
              items[5]{label,value,look}:
                解答済み,10問,
                いま,1問,
                見直す,1問,
                まだ,18問,
                全部で,30問,total
    - kind: buttons
      items[1]{label,tone}:
        試験を終える,danger
~~~

---

**🧩 英文の並べ替え**
ふきだしの日本語を見て、下のことばを1つずつ上のますへ置く。空いたますが残りの語数。

~~~toon
ui-mock:
  title: 英文の並べ替え
  chrome: phone
  window_title: レッスン 7
  parts[10]:
    - kind: appbar
      title: 6 / 10 問
      leading: ✕
      actions[1]: ❤3
    - kind: text
      text: 英語にしましょう
      look: heading
    - kind: bubble
      text: わたしは毎朝コーヒーを飲みます。
    - kind: cells
      look: grid
      rows[1]:
        - [5]: I,drink,coffee,？,＿
      chosen[1]: ？
    - kind: divider
      text: ことばを選ぶ
    - kind: chip
      text: every
    - kind: chip
      text: tea
    - kind: chip
      text: morning
    - kind: chip
      text: am
    - kind: buttons
      items[2]{label,tone}:
        とばす,neutral
        たしかめる,success
~~~

---

**🎙 発音の練習**
単語を音のまとまりに分けたますと、声の高さを重ねた2本の曲線。直す所を1つだけ言う。

~~~toon
ui-mock:
  title: 発音の練習
  chrome: phone
  window_title: きょうの単語
  theme: dark
  parts[9]:
    - kind: text
      text: photography
      look: display
    - kind: text
      text: /fəˈtɑːɡrəfi/　写真を撮ること
    - kind: cells
      look: keys
      rows[1]:
        - [4]: pho,tog,ra,phy
      chosen[1]: tog
      tones[1]{cell,tone}:
        tog,warning
    - kind: image
      lines[3]:
        - [26]: 0,18,10,20,20,24,28,40,36,56,44,58,52,46,60,32,70,26,80,24,90,20,100,14,110,10
        - [22]: 0,28,10,34,20,42,30,46,42,44,54,38,66,34,78,30,90,26,100,20,110,16
        - [4]: 0,0,110,0
      dots[1]:
        - [3]: 42,58,4
      labels[6]{x,y,text}:
        63,56,お手本
        11,50,あなた
        12,-7,pho
        44,-7,tog
        72,-7,ra
        98,-7,phy
      text: 声の高さ（○はいちばん高い所）
    - kind: bars
      items[3]{label,value,note,tone}:
        母音,88,88点,success
        子音,81,81点,info
        強く読む所,54,54点,warning
    - kind: toast
      text: 2つめの「tog」を、いちばん強く高く
      tone: warning
      icon: 💡
    - kind: chip
      text: 🔊 お手本
    - kind: chip
      text: 🐢 ゆっくり
    - kind: fab
      icon: 🎤
      label: もう一度話す
      tone: accent
~~~

---

**🎓 動画講座の受講画面**

講座のパンくず、目次と動画の2列、前後の回へのボタン、資料の案内

~~~toon
ui-mock:
  title: 動画講座の受講画面
  chrome: browser
  theme: dark
  window_title: はじめての統計（見本講座）
  parts[4]:
    - kind: breadcrumb
      items[3]: 講座一覧,はじめての統計,第3章 ちらばりを見る
    - kind: columns
      items[2]:
        - title: 第3章 ちらばりを見る
          wide: true
          parts[6]:
            - kind: image
              broken: false
              lines[4]:
                - [4]: 0,0,160,0
                - [26]: 10,1,25,3,38,9,50,20,60,34,70,47,80,52,90,47,100,34,110,20,122,9,135,3,150,1
                - [4]: 80,0,80,52
                - [8]: 74,18,74,34,88,26,74,18
              labels[3]{x,y,text}:
                16,-8,小さい
                80,-8,平均
                144,-8,大きい
            - kind: slider
              text: "▶ 3:48 / 9:30　CC　1.25倍"
              value: 40
            - kind: tabs
              items[3]: メモ,資料,質問 4
              selected: 1
            - kind: rows
              items[2]{text,icon,note}:
                平均が同じでも形は違う,📌,"1:12"
                山の幅＝ちらばりの大きさ,📌,"2:55"
            - kind: input
              text: "3:48 にメモを書く"
              icon: 📝
            - kind: buttons
              items[2]{label,tone,mark}:
                ← 前の章,neutral,""
                次の章 →,accent,""
        - title: 目次
          wide: false
          parts[2]:
            - kind: progress
              text: 5つのうち 2つおわり
              value: 40
            - kind: timeline
              items[5]{text,note,time,state}:
                データを集める,"","6:10",done
                平均と中央値,"","8:45",done
                ちらばりを見る,"","9:30",now
                グラフの選び方,"","7:20",todo
                まとめのテスト,"",10問,todo
    - kind: buttons
      items[2]{label,tone,mark}:
        ‹ 前へ,neutral,""
        完了して次へ ›,accent,cursor
    - kind: text
      text: 資料（見本）は目次の下からひらけます
      look: muted
~~~

---

**⌨ タイピング練習**
画面の鍵盤そのものが主役。次に打つキーが太枠になり、使う指を1行で示す。

~~~toon
ui-mock:
  title: タイピング練習
  chrome: window
  window_title: ローマ字れんしゅう
  theme: dark
  parts[7]:
    - kind: stats
      items[3]{label,value}:
        残り,28秒
        正しく打てた,96%
        ミス,3回
    - kind: text
      text: さくらがさく
      look: heading
    - kind: text
      text: sakuraga ▸ saku
      look: display
    - kind: cells
      look: keys
      rows[3]:
        - [10]: Q,W,E,R,T,Y,U,I,O,P
        - [10]: A,S,D,F,G,H,J,K,L,;
        - [10]: Z,X,C,V,B,N,M,",",.,/
      chosen[1]: S
      tones[2]{cell,tone}:
        F,info
        J,info
    - kind: cells
      look: keys
      rows[1]:
        - [3]: かな,Space,Enter
    - kind: text
      text: つぎは S ── 左手のくすり指
    - kind: text
      text: 72回打って 69回あたり。人さし指は F と J に置く
      look: muted
~~~

---

**🗾 日本地図のクイズ**
教室の電子黒板。線で描いた日本地図の丸で島を問い、答えた後に4つの島の広さを棒で比べる。

~~~toon
ui-mock:
  title: 日本地図のクイズ
  chrome: tv
  parts[6]:
    - kind: text
      text: 第3問　丸でかこんだ島の名前は？
      look: heading
    - kind: image
      lines[6]:
        - [28]: 89.1,105,98.8,108,92.3,115,97.2,114,115.4,109.5,124.7,120,135.3,123.5,132,133,115,134,104.5,145,102.9,129,92.3,123,87.5,114,89.1,105
        - [32]: 96.4,105,91.5,102,88.3,96,86.7,89,88.3,79,79.4,68,67.2,58,67.2,65,62.4,63,61.6,57,56.7,47,50.2,47.5,34.8,45.5,29.2,44,16.2,34,15.4,29.5
        - [22]: 15.4,29.5,25.1,28.5,28.4,33.5,39.7,36,50.2,36.5,49.4,32,54.7,24.5,64,33,63.2,40,74.5,36,79.4,41
        - [20]: 79.4,41,87.5,43,87.5,39,96,47,97.2,69,102.1,73,105.7,85,100.8,96,100.4,104,96.4,105
        - [20]: 24.7,23.5,31.6,31,37.3,32.5,45.4,32,46.6,28.5,42.1,22.5,36.9,25,32.4,17.5,28.4,19.5,24.7,23.5
        - [28]: 15.8,29.5,21.9,26,24.3,17.5,19.8,9,17,2.5,13.8,0,13,6,9.7,2.5,9.7,11,13,17,6.1,16,4.9,23,11.3,26.5,15.8,29.5
      dots[1]:
        - [3]: 35.6,25.5,14
      labels[4]{x,y,text}:
        60,126,北海道
        124,62,本州
        68,10,四国
        -16,16,九州
    - kind: cells
      look: keys
      rows[1]:
        - [4]: 北海道,本州,四国,九州
      chosen[1]: 四国
      tones[1]{cell,tone}:
        四国,success
    - kind: toast
      text: 正解！ 四国は4つの大きな島でいちばん小さい
      tone: success
      icon: ⭕
    - kind: bars
      items[4]{label,value,note,tone}:
        本州,100,約22.8万 km²,neutral
        北海道,34,約7.8万 km²,neutral
        九州,16,約3.7万 km²,neutral
        四国,8,約1.8万 km²,success
    - kind: text
      text: 地図は形を簡単にしたものです。小さな島は省いています
      look: muted
~~~

---

**⚗️ 元素の周期表**
左に族と周期のます目、選んだ元素の電子の並びと基本の数を右の列に出す。

~~~toon
ui-mock:
  title: 元素の周期表
  chrome: window
  window_title: 周期表ビューア
  theme: light
  parts[1]:
    - kind: columns
      items[2]:
        - title: 周期と族（3〜12族は省略）
          wide: true
          parts[4]:
            - kind: cells
              header: true
              rows[5]:
                - [9]: "",1,2,13,14,15,16,17,18
                - [9]: "1",H,"","","","","","",He
                - [9]: "2",Li,Be,B,C,N,O,F,Ne
                - [9]: "3",Na,Mg,Al,Si,P,S,Cl,Ar
                - [9]: "4",K,Ca,Ga,Ge,As,Se,Br,Kr
              chosen[1]: C
              tones[13]{cell,tone}:
                "14",accent
                C,accent
                Si,accent
                Ge,accent
                "17",info
                F,info
                Cl,info
                Br,info
                "18",success
                He,success
                Ne,success
                Ar,success
                Kr,success
            - kind: text
              text: 色のついた列＝下の一覧にある3つの族
              look: muted
            - kind: select
              items[2]: 元素記号,日本語名
              text: 表示
            - kind: menu
              items[3]: 14族（炭素のなかま）,17族（ハロゲン）,18族（貴ガス）
              selected: 1
        - title: C 炭素
          parts[2]:
            - kind: image
              dots[8]:
                - [3]: 0,0,4
                - [3]: 0,0,8
                - [3]: 0,4,0.7
                - [3]: 0,-4,0.7
                - [3]: 8,0,0.7
                - [3]: -8,0,0.7
                - [3]: 0,8,0.7
                - [3]: 0,-8,0.7
              labels[3]{x,y,text}:
                0,0,6+
                4.1,4.1,K
                7,7,L
              text: K殻 2個・L殻 4個（6+ は原子核）
            - kind: pairs
              items[5]{label,value}:
                原子番号,"6"
                原子量,"12.01"
                周期,第2周期
                族,14族
                例,鉛筆のしん・ダイヤモンド
~~~

---

**🦋 昆虫図鑑の1ページ**
線の標本図、分類の道筋、12か月のます目、育つ順番。1匹を1ページで見渡す。

~~~toon
ui-mock:
  title: 昆虫図鑑の1ページ
  chrome: window
  window_title: 野原の生きもの図鑑
  parts[8]:
    - kind: breadcrumb
      items[4]: 昆虫,チョウ目,シロチョウ科,モンシロチョウ
    - kind: image
      lines[8]:
        - [16]: -2,8,-14,26,-34,34,-44,30,-40,16,-26,4,-10,0,-2,2
        - [16]: 2,8,14,26,34,34,44,30,40,16,26,4,10,0,2,2
        - [16]: -2,1,-18,-2,-32,-8,-34,-20,-24,-28,-12,-24,-4,-10,-2,-4
        - [16]: 2,1,18,-2,32,-8,34,-20,24,-28,12,-24,4,-10,2,-4
        - [16]: 0,12,2,8,2,-4,1,-16,0,-20,-1,-16,-2,-4,-2,8
        - [6]: -2,8,0,12,2,8
        - [6]: -1,11,-5,22,-9,28
        - [6]: 1,11,5,22,9,28
      dots[4]:
        - [3]: -28,18,2
        - [3]: 28,18,2
        - [3]: -26,11,2
        - [3]: 26,11,2
      labels[4]{x,y,text}:
        0,38,しょっ角
        60,28,前ばね
        56,-18,後ろばね
        0,-30,はら
      text: めす・はねの表（かんたんな図）
    - kind: pairs
      items[4]{label,value}:
        前ばねの長さ,2〜3 cm
        よう虫の食べもの,キャベツなどの葉
        成虫の食べもの,花のみつ
        冬ごし,さなぎ
    - kind: text
      text: 成虫が見られる月（あたたかい地いきの目安）
      look: muted
    - kind: cells
      rows[1]:
        - [12]: 1,2,3,4,5,6,7,8,9,10,11,12
      chosen[9]: "3","4","5","6","7","8","9","10","11"
    - kind: stepper
      items[4]: たまご,よう虫,さなぎ,成虫
      selected: 4
    - kind: rating
      value: 5
      text: 見つけやすさ
    - kind: pagination
      count: 5
      selected: 2
~~~

---

**🎹 楽譜とピアノの鍵盤**
五線の音階と鍵盤を上下に並べ、次に押す鍵に印。白鍵と黒鍵の並びも絵のまま。

~~~toon
ui-mock:
  title: 楽譜とピアノの鍵盤
  chrome: window
  window_title: けんばん教室 ハ長調の音階
  parts[6]:
    - kind: image
      lines[8]:
        - [4]: 0,0,38,0
        - [4]: 0,2,38,2
        - [4]: 0,4,38,4
        - [4]: 0,6,38,6
        - [4]: 0,8,38,8
        - [4]: 0,0,0,8
        - [4]: 38,0,38,8
        - [4]: 2.4,-2,5.6,-2
      dots[8]:
        - [3]: 4,-2,0.9
        - [3]: 8.4,-1,0.9
        - [3]: 12.8,0,0.9
        - [3]: 17.2,1,0.9
        - [3]: 21.6,2,0.9
        - [3]: 26,3,0.9
        - [3]: 30.4,4,0.9
        - [3]: 34.8,5,0.9
      labels[8]{x,y,text}:
        4,-4.8,ド
        8.4,-4.8,レ
        12.8,-4.8,ミ
        17.2,-4.8,ファ
        21.6,-4.8,ソ
        26,-4.8,ラ
        30.4,-4.8,シ
        34.8,-4.8,ド
      text: ト音記号　上がっていく8つの音
    - kind: canvas
      lines[8]:
        - "┌───┬───┬───┬───┬───┬───┬───┐"
        - "│  ███ ███  │  ███ ███ ███  │"
        - "│  ███ ███  │  ███ ███ ███  │"
        - "│  ███ ███  │  ███ ███ ███  │"
        - "│   │   │   │   │   │   │   │"
        - "│   │   │ ● │   │   │   │   │"
        - "└───┴───┴───┴───┴───┴───┴───┘"
        - "  C   D   E   F   G   A   B"
      text: ● つぎは ミ（E）── 右手の中指
    - kind: progress
      value: 25
      text: 8音のうち 2音ひけた
    - kind: slider
      value: 72
      text: 1分間の拍の数
    - kind: toggle
      text: メトロノーム
      on: true
    - kind: tabs
      look: segments
      items[3]: 右手,左手,両手
      selected: 1
~~~

---

**🧱 ブロックでプログラミング**
部品の棚・組んだ手順・動く舞台の3列。4回くり返す手順と、右に描けた四角が対応する。

~~~toon
ui-mock:
  title: ブロックでプログラミング
  chrome: browser
  window_title: ブロックひろば「まるくんで四角をかこう」
  parts[1]:
    - kind: columns
      items[3]:
        - title: ぶひん
          parts[5]:
            - kind: chip
              text: 🏃 うごき
            - kind: chip
              text: 🔁 くりかえし
            - kind: chip
              text: ❓ もし
            - kind: chip
              text: 🔊 おと
            - kind: chip
              text: 🎨 ペン
        - title: てじゅん
          wide: true
          parts[4]:
            - kind: card
              title: 🏁 はたを おしたとき
              tone: warning
            - kind: card
              title: 🎨 ペンを おろす
              tone: success
            - kind: canvas
              tone: accent
              lines[4]:
                - "┏ 🔁 4 かい くりかえす"
                - "┃ ▶ 100 ほ すすむ"
                - "┃ ↻ 右へ 90 ど まわる"
                - "┗ 🔁 ここまで"
            - kind: card
              title: 🔊 「できた！」と いう
              tone: info
        - title: ぶたい
          parts[3]:
            - kind: image
              lines[1]:
                - [10]: 0,0,0,100,100,100,100,0,0,0
              faces[1]:
                - [3]: 0,0,10
              labels[2]{x,y,text}:
                50,86,100 ほ
                78,16,90 ど
            - kind: bubble
              text: できた！
            - kind: buttons
              items[2]{label,tone}:
                ■ とめる,neutral
                ▶ うごかす,success
~~~

---

**🔬 研究ノート**
左は時刻つきの作業の経過、右は測った表とその場で描いたグラフ。下に、分かったことと次にやること。

~~~toon
ui-mock:
  title: 研究ノート
  chrome: window
  window_title: ふりこの長さと周期（自由研究）
  parts[3]:
    - kind: columns
      items[2]:
        - title: きろく　1月23日（土）
          parts[2]:
            - kind: timeline
              items[4]{time,text,note,state}:
                "10:00",糸とおもりを用意,おもりは 50 g,done
                "10:20",25・50 cm を測る,3回ずつの平均,done
                "10:50",75・100 cm を測る,ふれはばは小さく,done
                "11:20",グラフにする,,now
            - kind: chip
              text: 📎 写真 3枚
        - title: けっか
          wide: true
          parts[2]:
            - kind: table
              rows[5]:
                - [3]: 長さ,10往復,1往復
                - [3]: 25 cm,10.0 秒,1.00 秒
                - [3]: 50 cm,14.2 秒,1.42 秒
                - [3]: 75 cm,17.4 秒,1.74 秒
                - [3]: 100 cm,20.1 秒,2.01 秒
            - kind: image
              lines[2]:
                - [6]: 0,90,0,0,110,0
                - [20]: 0,0,5,18,15,31.1,25,40.1,40,50.8,50,56.8,60,62.2,75,69.5,90,76.2,100,80.3
              dots[4]:
                - [3]: 25,40,2
                - [3]: 50,56.8,2
                - [3]: 75,69.6,2
                - [3]: 100,80.4,2
              labels[6]{x,y,text}:
                -14,40,1秒
                -14,80,2秒
                25,-10,"25"
                50,-10,"50"
                75,-10,"75"
                100,-10,"100"
              text: よこ＝糸の長さ（cm）　たて＝1往復の時間
    - kind: card
      title: 分かったこと
      text: 長さを4倍（25 → 100 cm）にすると、1往復の時間はおよそ2倍。
      tone: success
    - kind: checklist
      items[2]{text,checked}:
        おもりの重さを変えて測る,false
        糸の長さをおもりの中心まで測り直す,false
~~~

---

**🔎 論文の検索結果**
左に年ごとの件数の棒と絞り込み、右に1件ずつの結果。件数が棒の長さと数字の両方で読める。

~~~toon
ui-mock:
  title: 論文の検索結果
  chrome: browser
  window_title: 見本論文さがし（文献は架空です）
  theme: light
  parts[4]:
    - kind: input
      text: 川の水温 水生昆虫
      leading: 🔍
      trailing: ✕
    - kind: text
      text: 128件（関連の高い順）
      look: muted
    - kind: columns
      items[2]:
        - title: 絞り込み
          parts[3]:
            - kind: bars
              items[4]{label,value,note,tone}:
                "2026",83,34件,info
                "2025",100,41件,info
                "2024",71,29件,info
                〜2023,59,24件,info
            - kind: checklist
              items[3]{text,checked}:
                本文を読める,true
                査読つき,true
                データあり,false
            - kind: select
              items[1]: 日本語と英語
              text: 言語
        - title: 結果
          wide: true
          parts[4]:
            - kind: card
              title: 小さな川の水温と水生昆虫の数
              text: 見本太郎・見本花子 ── 見本河川研究 12巻3号（2025）
              note: 引用 18
              action: PDF
              tone: info
            - kind: card
              title: 夏の水温の上がり方を1時間ごとに測る
              text: 見本次郎 ほか ── 見本水環境 8巻1号（2026）
              note: 引用 5
              action: PDF
            - kind: card
              title: 川虫で水のきれいさを調べる授業
              text: 見本みどり ── 見本理科教育 31巻2号（2024）
              note: 引用 9
              action: 本文
            - kind: chip
              text: ❝ 引用の形で写す
    - kind: pagination
      count: 7
      selected: 1
~~~

---

**🏁 クイズの結果**

正解数、まちがえた問題と正解、時間と順位、復習へ

~~~toon
ui-mock:
  title: クイズの結果
  chrome: dialog
  window_title: 結果
  parts[6]:
    - kind: text
      text: 8 / 10 問 正解
      look: heading
    - kind: rating
      text: あと少し！
      value: 4
    - kind: progress
      text: 正答率
      value: 80
    - kind: table
      rows[3]:
        - [3]: 問題,あなた,正解
        - [3]: Q3 首都,×,キャンベラ
        - [3]: Q7 元素記号,×,Na
    - kind: stats
      items[2]{label,value}:
        時間,2 分 14 秒
        順位,34 / 210
    - kind: buttons
      items[3]{label,tone,mark}:
        まちがいを復習,accent,cursor
        もう一度,neutral,""
        共有,neutral,""
~~~

---

**📈 成績のふりかえり**

平均と伸びた科目、科目ごとの棒、学期の切り替え、先生のひとこと

~~~toon
ui-mock:
  title: 成績のふりかえり
  chrome: browser
  window_title: school.example/report
  parts[4]:
    - kind: stats
      items[3]{label,value}:
        平均,"78.4"
        最高,数学 92
        のびた科目,英語 +11
    - kind: canvas
      tone: neutral
      lines[5]: 数学 ██████████████████▌ 92,英語 ███████████████▌    78,国語 ██████████████      71,理科 ████████████████    80,社会 ██████████████▏     71
    - kind: tabs
      look: segments
      items[3]: 1 学期,2 学期,3 学期
      selected: 2
    - kind: card
      text: 英語の長文が安定してきました。次は語彙を。
      note: 12/24
      title: 先生から
      tone: success
~~~
---
**🙋 質問掲示板のスレッド**

パンくず、質問のカード、ベストアンサー、票の数、回答の欄

~~~toon
ui-mock:
  title: 質問掲示板のスレッド
  chrome: browser
  window_title: qa.example.com/q/1024
  theme: light
  parts[9]:
    - kind: breadcrumb
      items[3]: ホーム,料理,質問
    - kind: card
      title: 炊飯器なしでご飯をおいしく炊くには？
      text: 鍋で炊くと底がこげます。火加減と時間を教えてください。
      note: はるまき さん・2時間前・回答 3
      tone: info
    - kind: chip
      text: "# 自炊"
    - kind: chip
      text: 解決済み ✓
    - kind: stats
      items[3]{label,value}:
        役に立った,"42"
        回答,"3"
        閲覧,"1,205"
    - kind: card
      title: ✓ ベストアンサー
      text: 沸とうしたら弱火で10分、火を止めて10分むらします。
      note: おこげ博士 さん・▲ 28
      action: 役に立った
      tone: success
    - kind: accordion
      items[2]{text,open}:
        ほかの回答（2件）,false
        関連する質問,false
    - kind: field
      label: 回答を書く
      text: 土鍋なら…
      note: 投稿の前にガイドラインをご確認ください
    - kind: buttons
      items[2]{label,tone,mark}:
        下書き保存,neutral,
        回答する,accent,cursor
~~~
---
**👆 質問掲示板のスレッド**

動くところ: 開け閉めする

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: ❓ 質問掲示板のスレッド
    blocks[5]:
      - type: breadcrumb
        items[3]{label,href}:
          ホーム,"#"
          料理,"#"
          質問,""
      - type: card
        title: 炊飯器なしでご飯をおいしく炊くには？
        text: 鍋で炊くと底がこげます。火加減と時間を教えてください。
        note: はるまき さん・2時間前
      - type: stats
        items[3]:
          - [2]: 役に立った,42
          - [2]: 回答,3
          - [2]: 閲覧,"1,205"
      - type: notice
        tone: info
        title: ✓ ベストアンサー（おこげ博士 さん）
        text: 沸とうしたら弱火で10分、火を止めて10分むらします。
      - type: accordion
        items[3]{text,note,open}:
          ほかの回答 1（▲ 9）,水は米の1.2倍、ふたは最後まで開けないのがこつです。,
          ほかの回答 2（▲ 5）,厚手の鍋を使うとこげにくくなります。,
          関連する質問,「土鍋でご飯を炊く時間」「冷めたご飯をおいしく温める」,
~~~
---
**🗣 語学学習のレッスン**

レッスンの進み、ハート、言葉のチップで組む文、確かめるボタン

~~~toon
ui-mock:
  title: 語学学習のレッスン
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ✕
      title: レッスン 3
      actions[1]: ❤3
    - kind: progress
      text: 6 / 10 問
      value: 60
    - kind: text
      text: この文を英語にしましょう
      look: heading
    - kind: bubble
      text: 私は毎朝コーヒーを飲みます。
      side: left
      tone: info
    - kind: field
      label: あなたの答え
      text: I drink coffee
      note: 単語をタップして並べます。線で消えた札は使った札
    - kind: cells
      look: keys
      rows[2]:
        - [4]: I,drink,coffee,every
        - [4]: morning,tea,night,eat
      off[3]: I,drink,coffee
      chosen[1]: every
    - kind: toast
      icon: 🔥
      tone: warning
      text: 7日連続で学習中
    - kind: buttons
      items[2]{label,tone,mark}:
        スキップ,neutral,
        答え合わせ,success,cursor
~~~
---
**👆 語学学習のレッスン**

動くところ: 開け閉めする・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🗣 語学学習のレッスン
    blocks[5]:
      - type: stepper
        label: レッスン 3　あいさつと習慣
        current: 2
        steps[3]{label,note}:
          単語,8語をおぼえる
          文をつくる,10問
          聞きとり,5問
      - type: progress
        shape: ticks
        label: 問題
        value: 6
        maximum: 10
      - type: bubbles
        items[2]{who,text,side,reaction}:
          問題,私は毎朝コーヒーを飲みます。,,
          あなた,I drink coffee every morning.,right,⭕
      - type: accordion
        items[2]{text,note,open}:
          💡 ヒント,「毎朝」は every morning で、文の最後に置きます。,
          📖 解説,習慣を言うときは動詞を現在形にします。,
      - type: stats
        items[3]:
          - [2]: 連続,7日
          - [2]: 今日の経験値,45
          - [2]: ハート,3
~~~
---
**📄 成績表**

学期のまとめ、評定つきの科目の表、出欠、先生のひとこと

~~~toon
ui-mock:
  title: 成績表
  chrome: paper
  parts[8]:
    - kind: text
      text: 通知表　2学期
      look: heading
    - kind: text
      text: 2年B組 14番　見本 花子
      look: muted
    - kind: stats
      items[3]{label,value}:
        平均,"4.1"
        出席,58/60日
        順位,12/34
    - kind: table
      rows[6]:
        - [4]: 教科,評定,テスト,前期比
        - [4]: 国語,"4","82",→
        - [4]: 数学,"5","94",↑
        - [4]: 英語,"4","78",↑
        - [4]: 理科,"3","65",↓
        - [4]: 社会,"4","80",→
    - kind: bars
      items[5]{label,value,note,tone}:
        国語,80,"4",
        数学,100,"5",success
        英語,80,"4",
        理科,60,"3",warning
        社会,80,"4",
    - kind: divider
      text: 所見
    - kind: text
      text: 数学の発表が増え、班の活動でもよくまとめ役を務めました。
    - kind: checklist
      items[2]{text,checked}:
        保護者 確認,false
        担任 確認,true
~~~
---
**👆 成績表**

動くところ: タブで切り替える

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 📋 成績表
    blocks[4]:
      - type: stats
        items[3]:
          - [2]: 平均,4.1
          - [2]: 出席,58/60日
          - [2]: 順位,12/34
      - type: tabs
        tabs[2]:
          - label: 2学期
            blocks[1]:
              - type: table
                caption: 2学期の成績
                headers[4]: 教科,評定,テスト,前期比
                rows[5]:
                  - [4]: 国語,4,82,→
                  - [4]: 数学,5,94,↑
                  - [4]: 英語,4,78,↑
                  - [4]: 理科,3,65,↓
                  - [4]: 社会,4,80,→
          - label: 1学期
            blocks[1]:
              - type: table
                caption: 1学期の成績
                headers[3]: 教科,評定,テスト
                rows[5]:
                  - [3]: 国語,4,80
                  - [3]: 数学,4,85
                  - [3]: 英語,3,70
                  - [3]: 理科,4,74
                  - [3]: 社会,4,79
      - type: rating
        items[5]{label,value,note}:
          国語,4,""
          数学,5,""
          英語,4,""
          理科,3,""
          社会,4,""
      - type: accordion
        items[1]:
          - text: 所見を読む
            blocks[1]:
              - type: text
                text: 数学の発表が増え、班の活動でもよくまとめ役を務めました。
~~~
---
**📕 辞書**

検索の欄、辞書の切り替え、見出し語と品詞、発音と単語帳としおり、意味のカード、類語、近いことば

~~~toon
ui-mock:
  title: 辞書
  chrome: phone
  theme: light
  window_title: 辞書
  parts[10]:
    - kind: input
      text: こもれび
      leading: 🔍
      trailing: ✕
    - kind: tabs
      look: segments
      items[3]: 国語,英和,類語
      selected: 1
    - kind: text
      text: 木漏れ日【こもれび】
      look: heading
    - kind: chip
      text: 名詞
      on: false
    - kind: chip
      text: 🔊 発音
      on: false
    - kind: chip
      text: ☆ 単語帳へ
      on: false
    - kind: chip
      text: 🔖 しおり
      on: false
    - kind: card
      text: 木の葉のあいだからさしこむ日の光。
      note: 例　木漏れ日の中を歩く。
      title: ① 意味
      tone: info
    - kind: accordion
      items[3]{text,open}:
        類語　日だまり・薄日,true
        英語　sunlight through leaves,false
        漢字　木・漏・日,false
    - kind: rows
      items[3]{text,icon,note}:
        木枯らし,🕘,さっき
        こだま,🕘,昨日
        小春日和,☆,単語帳
~~~
:::
::::

## 🎮 ゲーム・スポーツ・娯楽

- 👆 冒険の荷づくり・ひまつぶしの遊びえらび・灯台の夜の分かれ道・映画館の座席選択・イベントのチケット・試合速報（架空のチーム）・釣果の記録
- 🖼 野球の得点板・ボウリングの得点表・サッカーの試合速報・勝ち上がり表・総当たりの星取表・選手の成績カード・ゴルフの残り距離・対戦の画面・持ち物と装備・冒険の地図と小地図・最高点の名前入れ・操作ボタンの割り当て・物語の会話の場面・白黒の石の盤面・新聞の詰将棋・数独・忘年会のビンゴカード・5文字の言葉当て・カラオケの採点・ライブの入場券・テレビ番組表・録画の重なり・遊園地の待ち時間・ランキング・実績とバッジ・キャラクターのステータス・対戦の待ち合わせ・映画館の座席選択・イベントのチケット・携帯ゲーム機のクイズ・試合速報（架空のチーム）・ゲームのランキング（携帯ゲーム機）・釣果の記録・カードパズルのクリア結果

::::details 🎮 ゲーム・スポーツ・娯楽（絵 34・動く版 7）
:::samples 🎮 ゲーム・スポーツ・娯楽（絵 34・動く版 7）
**👆 冒険の荷づくり**

持っていく数を選ぶと、かばんの重さの合計が変わる。6,000 g までに収める

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 🎒 出発の前夜
    blocks[2]:
      - type: text
        text: 行き先は霧の峠、歩いて3日。背負えるのは 6,000 g まで。何をあきらめる？
      - type: tally
        label: ⚖️ かばんの中身
        unit: g
        note: "6,000 g をこえたら何かを減らす。食料3日ぶんと水は入れてある"
        items[10]{icon,text,note,value,most,count}:
          🍞,食料,1つで1日ぶん,400,6,3
          💧,水筒,1つで1日ぶん。峠に川は1本だけ,500,4,2
          ⛺,天幕,雨の夜もねむれる,1800,,
          🧣,毛布,天幕がなければ2枚ほしい,600,3,
          🔥,火打ち石,ぬれた薪にはきかない,100,2,
          🏮,ランプ,霧の中でも足元が見える,700,,
          🪢,長い縄,がけの近道が使える,900,,
          🗡️,短剣,縄も切れる,500,,
          🧪,薬びん,1本で1回だけ助かる,200,5,
          🎻,古い琴,重いけれど宿代がわりになる,1200,,
~~~

---

**👆 ひまつぶしの遊びえらび**

札を1つ押すと、いまの人数や手もとの物でできる遊びだけが残る

~~~toon
blocks[1]:
  - type: filter
    label: 🎲 いまできる遊び
    one: true
    tags[6]: 👥 2人,👪 6人,🙌 手ぶら,🃏 トランプ,✏️ 紙,⏱ 5分
    items[14]{icon,text,note,value,tags}:
      🗣️,しりとり,「食べ物だけ」と決めると長く遊べる,2人から,👥 2人|👪 6人|🙌 手ぶら|⏱ 5分
      ❓,20の質問,「はい・いいえ」の答えだけで物を当てる,2人から,👥 2人|👪 6人|🙌 手ぶら
      👏,古今東西,手をたたき、お題に合う言葉を順に言う,3人から,👪 6人|🙌 手ぶら|⏱ 5分
      👍,指の数当て,上がった親指の本数を言い当てる,2人から,👥 2人|👪 6人|🙌 手ぶら|⏱ 5分
      ⚡,スピード,場の札と1つちがいの数を早い者勝ちで出す,2人だけ,👥 2人|🃏 トランプ|⏱ 5分
      🧠,神経衰弱,うら返した札から同じ数を2枚さがす,2人から,👥 2人|👪 6人|🃏 トランプ
      🤡,ばば抜き,となりから1枚ひき、同じ数がそろったら捨てる,3人から,👪 6人|🃏 トランプ
      7️⃣,七ならべ,7から順に、となりの数を場へつなげる,3人から,👪 6人|🃏 トランプ
      👑,大富豪,前の人より強い札を出し、早く手札をなくす,3人から,👪 6人|🃏 トランプ
      ⭕,三目ならべ,3×3のますに○と×。先に3つ並べる,2人だけ,👥 2人|✏️ 紙|⏱ 5分
      ⚫,五目ならべ,方眼紙に○と●。先に5つ並べる,2人だけ,👥 2人|✏️ 紙
      🔲,四角とり,点を線で結び、四角を閉じた人のものになる,2人から,👥 2人|✏️ 紙
      🖍️,絵しりとり,言葉のかわりに絵だけでつなぐ,2人から,👥 2人|👪 6人|✏️ 紙
      📨,伝言お絵かき,絵を言葉に、言葉を絵に、と交互に伝える,4人から,👪 6人|✏️ 紙
~~~

---

**👆 灯台の夜の分かれ道**

行動を1つ押すと続きが開く。2回えらぶと、6つの結末のどれかに着く

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 📖 消えた灯台（みじかい物語）
    blocks[2]:
      - type: text
        text: 嵐の夜、岬の灯台が消えた。沖に船が1そう。あなたは丘の小屋に、ランプが1つ。
      - type: accordion
        id: lamp-story
        one: true
        items[3]:
          - text: 🏃 灯台へ走る
            blocks[2]:
              - type: text
                text: 扉は開いていた。らせん階段の上から、だれかの歌が聞こえる。足元には油のつぼ。
              - type: accordion
                id: lamp-story-tower
                one: true
                items[2]:
                  - text: 🛢️ 油のつぼをかかえて上がる
                    blocks[1]{type,title,text}:
                      notice,結末1　ふたりの当番,歌の主は油が切れた灯台守。火を入れると、船が汽笛を3回鳴らした。
                  - text: 🎶 下から同じ歌を返す
                    blocks[1]{type,title,text}:
                      notice,結末2　歌の合図,歌は沖まで届き、船は岩をよけた。朝、港に花が1束とどいていた。
          - text: 🏮 丘の上でランプをふる
            blocks[2]:
              - type: text
                text: 船が向きを変えた。けれど、小さな明かりでは岩の場所までは伝わらない。風が強くなる。
              - type: accordion
                id: lamp-story-hill
                one: true
                items[2]:
                  - text: 🔥 干し草の山に火をうつす
                    blocks[1]{type,title,text}:
                      notice,結末3　丘のかがり火,火が岩を照らし、船は抜けた。次の日、村が干し草を分けてくれた。
                  - text: 🌑 岩が見えるまで待つ
                    blocks[1]{type,title,text}:
                      notice,結末4　月の出,雲が切れ、月が海を照らした。船は無事。ランプはそこで燃えつきた。
          - text: 🔔 村の鐘を鳴らしに行く
            blocks[2]:
              - type: text
                text: 鐘の音で村人が集まった。舟を出そうと言う人と、明かりを並べようと言う人がいる。
              - type: accordion
                id: lamp-story-bell
                one: true
                items[2]:
                  - text: 🚣 舟を出す
                    blocks[1]{type,title,text}:
                      notice,結末5　波の道案内,小舟が3そう、船を入り江へみちびいた。お礼は古い海図が1まい。
                  - text: 🕯️ 浜に明かりを並べる
                    blocks[1]{type,title,text}:
                      notice,結末6　光の浜,百の明かりが浜を照らした。年に1度の「明かりの祭り」の始まり。
~~~

---

**⚾ 野球の得点板**
回ごとの得点のます目が主役。下に球数・塁の線画・打者を3列で置く。

~~~toon
ui-mock:
  title: 野球の得点板
  chrome: tv
  theme: dark
  parts[3]:
    - kind: text
      text: 7回うら　港 4 － 3 青葉
      look: heading
    - kind: cells
      look: grid
      header: true
      rows[3]:
        - [12]: "",1,2,3,4,5,6,7,8,9,計,安
        - [12]: 港,0,1,0,0,2,0,1,"","",4,9
        - [12]: 青葉,0,0,3,0,0,0,0,"","",3,6
      chosen[1]: r3c8
    - kind: columns
      items[3]:
        - title: カウント
          parts[1]:
            - kind: pairs
              items[3]{label,value}:
                B,●●○
                S,●○
                O,●●
        - title: 塁
          parts[1]:
            - kind: image
              lines[1]:
                - [10]: 0,-4,4,0,0,4,-4,0,0,-4
              dots[2]:
                - [3]: 4,0,1
                - [3]: 0,4,1
              labels[4]{x,y,text}:
                7,0,1塁
                3.4,4.6,2塁
                -6.4,0,3塁
                0,-6,本
              text: 走者 一・二塁
        - title: 打者
          parts[2]:
            - kind: text
              text: 4番 見本 大地
              look: heading
            - kind: pairs
              items[2]{label,value}:
                きょう,3打数 1安打
                打率,".281"
~~~

---

**🎳 ボウリングの得点表**
1投ごとの記号と通算点を2段に重ねる、レーン上の画面。10フレームが横に並ぶ。

~~~toon
ui-mock:
  title: ボウリングの得点表
  chrome: tv
  parts[4]:
    - kind: text
      text: 12番レーン　投げるのは みお さん（第8フレーム）
      look: heading
    - kind: cells
      look: grid
      header: true
      rows[7]:
        - [12]: 名前,1,2,3,4,5,6,7,8,9,10,計
        - [12]: ひな,7 2,9 /,X,8 1,6 /,X,X,9 -,"","",134
        - [12]: "",9,29,48,57,77,106,125,134,"","",""
        - [12]: そら,5 3,- 7,8 /,6 1,9 -,7 /,4 4,X,"","",69
        - [12]: "",8,15,31,38,47,61,69,…,"","",""
        - [12]: みお,9 -,8 /,7 1,X,9 /,8 -,6 2,▶,"","",88
        - [12]: "",9,26,34,54,72,80,88,"","","",""
      chosen[1]: ▶
    - kind: canvas
      lines[4]: "●   ●   ●   ●","  ●   ●   ●","    ●   ●","      ●"
      text: 残り 10本
    - kind: text
      text: X ストライク　/ スペア　- 0本
      look: muted
~~~

---

**⚽ サッカーの試合速報**
大きな得点の下に、できごとが時間順に流れ、最後に両チームの数を左右で比べる。

~~~toon
ui-mock:
  title: サッカーの試合速報
  chrome: phone
  window_title: 試合速報（架空）
  parts[6]:
    - kind: chip
      text: 🔴 後半 78分
    - kind: text
      text: 港 2 - 1 笹原
      look: display
    - kind: tabs
      items[3]: 経過,出場選手,応援
      selected: 1
    - kind: timeline
      items[6]{time,text,note,state}:
        12分,⚽ 港 1-0,見本 蓮（右足）,done
        38分,⚽ 笹原 1-1,例田 光（頭）,done
        前半終了,1-1,,done
        63分,🔁 港 選手交代,10番 → 17番,done
        71分,⚽ 港 2-1,PK,done
        78分,🟨 笹原 5番,相手を引っぱった,now
    - kind: table
      rows[5]:
        - [3]: 港,くらべる,笹原
        - [3]: 56%,ボール支配,44%
        - [3]: "11",シュート,"7"
        - [3]: "5",枠内,"3"
        - [3]: "4",コーナー,"6"
    - kind: toggle
      text: 🔔 得点を知らせる
      on: true
~~~

---

**🏆 勝ち上がり表**
太い線が勝った側をたどる線画のトーナメント。記号とチーム名は下のます目で引く。

~~~toon
ui-mock:
  title: 勝ち上がり表
  chrome: browser
  window_title: 冬の杯 8チーム（架空）
  parts[4]:
    - kind: breadcrumb
      items[3]: 冬の杯,決勝大会,組み合わせ
    - kind: canvas
      lines[8]: "A 3 ━┓","B 1 ─┻━ A 2 ━┓","C 0 ─┐       ┃","D 1 ━┻━ D 1 ─┻━ A ? ─┐","E 4 ━┓               ├─ 🏆","F 2 ─┻━ E 1 ─┐       │","G 2 ─┐       │       │","H 5 ━┻━ H 3 ━┻━ H ? ─┘"
      text: 太い線が勝ち　数字は得点
      tone: accent
    - kind: cells
      look: grid
      rows[2]:
        - [4]: A 港,B 青葉,C ひかり,D 笹原
        - [4]: E 浜風,F 白樺,G 朝日丘,H 川見
      chosen[2]: A 港,H 川見
    - kind: card
      title: 決勝　港 × 川見
      text: 1月11日（月）14:00　みなと競技場
      note: 雨でも行います
      action: 観戦の案内
      tone: accent
~~~

---

**⚔️ 総当たりの星取表**
左が全対戦の星、右がそれを数えた順位。1つの結果が両方の表に効く。

~~~toon
ui-mock:
  title: 総当たりの星取表
  chrome: browser
  window_title: 社会人リーグ 冬の部（架空）
  parts[2]:
    - kind: columns
      items[2]:
        - title: 対戦（横の行から見た結果）
          wide: true
          parts[2]:
            - kind: cells
              look: grid
              header: true
              rows[6]:
                - [6]: "",港,浜風,青葉,光,笹原
                - [6]: 港,＼,1/9,○2-1,△1-1,○3-0
                - [6]: 浜風,1/9,＼,○1-0,1/16,○2-0
                - [6]: 青葉,●1-2,●0-1,＼,○2-0,△1-1
                - [6]: 光,△1-1,1/16,●0-2,＼,○2-1
                - [6]: 笹原,●0-3,●0-2,△1-1,●1-2,＼
              chosen[2]: 1/9,1/16
              tones[8]{cell,tone}:
                ○2-1,success
                ○3-0,success
                ○1-0,success
                ○2-0,success
                ●1-2,danger
                ●0-1,danger
                ●0-2,danger
                ●0-3,danger
            - kind: text
              text: 枠つきはこれからの試合（どちらも土曜）
              look: muted
        - title: 順位
          parts[1]:
            - kind: table
              rows[6]:
                - [4]: 順,チーム,得失,勝点
                - [4]: "1",港,"+4","7"
                - [4]: "2",浜風,"+3","6"
                - [4]: "3",青葉,"0","4"
                - [4]: "4",光,"-1","4"
                - [4]: "5",笹原,"-6","1"
    - kind: text
      text: 勝ち 3点・引き分け 1点。勝点が並んだら得失点差で決める
      look: muted
~~~

---

**🏀 選手の成績カード**
五角形の図で得意なところを見せ、裏面の数字を横に並べた集めるカード。

~~~toon
ui-mock:
  title: 選手の成績カード
  chrome: plain
  theme: dark
  parts[4]:
    - kind: text
      text: "#7　例山 つばさ（架空）"
      look: heading
    - kind: chip
      text: 川見クレインズ
    - kind: chip
      text: ガード
    - kind: columns
      items[2]:
        - title: 得意なところ
          parts[2]:
            - kind: image
              lines[3]:
                - [12]: 0,10,-9.5,3.1,-5.9,-8.1,5.9,-8.1,9.5,3.1,0,10
                - [12]: 0,5,-4.8,1.5,-2.9,-4,2.9,-4,4.8,1.5,0,5
                - [12]: 0,8,-8.6,2.8,-3.5,-4.9,2.9,-4,8.1,2.6,0,8
              labels[5]{x,y,text}:
                0,13,得点
                -13.5,3.1,速さ
                -10.5,-8.1,守り
                10.5,-8.1,高さ
                13.5,3.1,パス
              text: 外の枠が満点　内の枠がまん中
            - kind: rating
              value: 4
              text: めずらしさ
        - title: 今季 20試合
          parts[2]:
            - kind: table
              rows[4]:
                - [3]: "",合計,1試合
                - [3]: 得点,"312","15.6"
                - [3]: アシスト,"110","5.5"
                - [3]: リバウンド,"64","3.2"
            - kind: text
              text: No. 012 / 150
              look: muted
~~~

---

**⌚ ゴルフの残り距離**
腕の上で1つの数字だけを大きく。手前と奥を添えて番手を決める。

~~~toon
ui-mock:
  title: ゴルフの残り距離
  chrome: watch
  theme: dark
  parts[4]:
    - kind: text
      text: 7番 パー4
      look: muted
    - kind: text
      text: 142 m
      look: display
    - kind: pairs
      items[2]{label,value,look}:
        奥,156 m,muted
        手前,128 m,muted
    - kind: chip
      text: 2打目 8番アイアン
~~~

---

**🥊 対戦の画面**
左右の体力と真ん中の残り時間、その下で2人が向かい合う携帯機の1画面。

~~~toon
ui-mock:
  title: 対戦の画面
  chrome: handheld
  theme: dark
  parts[4]:
    - kind: columns
      items[3]:
        - title: ツムギ 🏅
          parts[1]:
            - kind: progress
              value: 64
        - title: 第2戦
          parts[1]:
            - kind: text
              text: "42"
              look: display
        - title: ゴロタ
          parts[1]:
            - kind: progress
              value: 28
    - kind: image
      lines[9]:
        - [4]: 2,7,2.4,4
        - [6]: 2.4,4,1.6,2,1,0
        - [6]: 2.4,4,4,4.4,6,5
        - [6]: 2.1,6.3,3.2,5.6,3,6.8
        - [4]: 9,7,8.6,4
        - [6]: 8.6,4,8,2,8.2,0
        - [6]: 8.6,4,9.6,2,9.8,0
        - [6]: 8.9,6.3,7.6,5.6,7.4,7
        - [4]: 0,0,11,0
      faces[2]:
        - [3]: 1.9,8,0.9
        - [3]: 9.1,8,0.9
    - kind: toast
      icon: 💥
      text: 3連続！ 回しげり
      tone: warning
    - kind: progress
      value: 100
      text: 必殺技ゲージ（Aで発動）
~~~

---

**🎒 持ち物と装備**
ます目のかばんから1つ選ぶと、右に説明と装備したときの差が出る。

~~~toon
ui-mock:
  title: 持ち物と装備
  chrome: window
  window_title: かばん 14 / 24
  theme: dark
  parts[3]:
    - kind: tabs
      look: segments
      items[4]: すべて,道具,装備,素材
      selected: 1
    - kind: columns
      items[2]:
        - title: 持ち物
          wide: true
          parts[2]:
            - kind: cells
              rows[4]:
                - [6]: 🧪5,🍞3,🔥2,🔑1,🧭1,📜4
                - [6]: 🪓1,🏹1,🔰1,🥾1,🪵12,🪨30
                - [6]: 🍄7,🪶9,・,・,・,・
                - [6]: ・,・,・,・,・,・
              chosen[1]: 🏹1
              tones[3]{cell,tone}:
                🪓1,success
                🔰1,success
                🥾1,success
            - kind: progress
              value: 70
              text: 重さ 42 / 60
        - title: 🏹 風見の弓
          parts[4]:
            - kind: rating
              value: 3
            - kind: text
              text: 遠くの的ほど強く当たる。両手がふさがる。
            - kind: pairs
              items[4]{label,value}:
                攻撃,24 → 31 ▲7
                守り,18 → 12 ▼6
                すばやさ,15 → 17 ▲2
                重さ,"4"
            - kind: buttons
              items[2]{label,tone,mark}:
                装備する,accent,cursor
                捨てる,neutral,
    - kind: text
      text: 🪙 1,280　色つきが装備中　🪓 旅人の斧・🔰 木の盾・🥾 革の靴
      look: muted
~~~

---

**🗺️ 冒険の地図と小地図**
海岸線と道の線画に行き先の丸。右に足元の小地図と、いまの目的。

~~~toon
ui-mock:
  title: 冒険の地図と小地図
  chrome: window
  window_title: 地図 ─ ミツハ島
  theme: dark
  parts[2]:
    - kind: columns
      items[2]:
        - title: 島の全体
          wide: true
          parts[1]:
            - kind: image
              lines[5]:
                - [28]: 2,3,5,1,9,1.5,13,0.5,17,2,19,5,18,8,15,10,12,9.5,9,11,5,10,2,8,1,5,2,3
                - [12]: 4,4,6,5,8,4.5,11,6,14,5.5,16,7
                - [8]: 8,4.5,8,7,6.5,8.5,7,9
                - [8]: 11.5,2.5,12.5,4,13.5,2.5,11.5,2.5
                - [8]: 13,2.7,14,4.2,15,2.7,13,2.7
              dots[4]:
                - [3]: 4,4,0.3
                - [3]: 7,9,0.3
                - [3]: 16,7,0.3
                - [3]: 11,6,0.6
              labels[4]{x,y,text}:
                2.7,4.7,村
                2.2,11,風の社
                21.2,7,東の港
                11,7.5,いま
              text: 大きな丸が現在地　△は山　線は道
        - title: 足元
          parts[2]:
            - kind: cells
              rows[5]:
                - [5]: 🌲,🌲,🟩,🗻,🗻
                - [5]: 🌲,🟩,🟩,🟫,🗻
                - [5]: 🟫,🟫,🧍,🟫,🟫
                - [5]: 🟩,🟩,🟫,🟩,🌲
                - [5]: 🌊,🌊,🌉,🌊,🌊
              chosen[1]: 🧍
            - kind: timeline
              items[3]{time,text,note,state}:
                "1",村で鍵をもらう,,done
                "2",東の港で船を探す,あと 340 歩,now
                "3",灯台に火をともす,,todo
    - kind: slider
      value: 40
      text: 🔍 拡大
~~~

---

**🕹️ 最高点の名前入れ**
ゲームセンターの機械で、文字盤から3文字を選んで順位に名を残す。

~~~toon
ui-mock:
  title: 最高点の名前入れ
  chrome: panel
  window_title: 星くずレーサー
  theme: dark
  parts[5]:
    - kind: text
      text: 3位に入りました！ 名前を3文字で
      look: heading
    - kind: text
      text: M Y _
      look: display
    - kind: cells
      look: keys
      rows[4]:
        - [7]: A,B,C,D,E,F,G
        - [7]: H,I,J,K,L,M,N
        - [7]: O,P,Q,R,S,T,U
        - [7]: V,W,X,Y,Z,←,決
      chosen[1]: O
    - kind: table
      rows[6]:
        - [4]: 順位,名前,得点,面
        - [4]: 1位,SKY,"98,400","12"
        - [4]: 2位,ROK,"91,250","11"
        - [4]: ▶ 3位,MY_,"87,600","10"
        - [4]: 4位,NEO,"74,300","9"
        - [4]: 5位,PON,"68,900","8"
    - kind: text
      text: 残り 12秒
      look: muted
~~~

---

**⌨️ 操作ボタンの割り当て**
表の1行だけが入力待ち。同じキーを使っている操作をその場で知らせる。

~~~toon
ui-mock:
  title: 操作ボタンの割り当て
  chrome: window
  window_title: 設定
  parts[7]:
    - kind: tabs
      items[4]: 画面,音,操作,通信
      selected: 3
    - kind: table
      rows[7]:
        - [3]: 動き,キーボード,コントローラー
        - [3]: 移動,W A S D,左スティック
        - [3]: 跳ぶ,Space,Ⓐ
        - [3]: 攻撃,左クリック,RT
        - [3]: 調べる,E,Ⓧ
        - [3]: ▶ 道具を使う,キーを押す…,Ⓨ
        - [3]: 地図,M,メニュー
    - kind: toast
      icon: ⚠
      text: E は「調べる」で使っています。入れ替えますか？
      tone: warning
    - kind: slider
      value: 35
      text: 視点の速さ
    - kind: toggle
      text: 上下を逆にする
      on: false
    - kind: toggle
      text: ふるえ
      on: true
    - kind: buttons
      items[3]{label,tone,mark}:
        入れ替える,accent,cursor
        取り消す,neutral,
        最初に戻す,neutral,
~~~

---

**💬 物語の会話の場面**
人物の絵、名札、せりふ、選ぶ言葉。読み進める物語ゲームの1画面。

~~~toon
ui-mock:
  title: 物語の会話の場面
  chrome: window
  window_title: 雨あがりの図書室（架空）
  parts[9]:
    - kind: image
      lines[7]:
        - [6]: 0,0,1.5,4,3,5
        - [6]: 8,0,6.5,4,5,5
        - [6]: 3,5,4,3.8,5,5
        - [10]: -9,0,-9,9,-4,9,-4,0,-9,0
        - [4]: -9,4.5,-4,4.5
        - [4]: -6.5,0,-6.5,9
        - [10]: 12,0,12,9,17,9,17,0,12,0
      faces[1]:
        - [3]: 4,7.2,2
      text: 放課後　窓の外はまだ雨
    - kind: chip
      text: しおり
    - kind: text
      text: 「この本、先週もあなたが借りていたよね。……もしかして、最後のページ、読んだ？」
    - kind: menu
      items[3]: 読んだ、と正直に言う,まだ途中、とごまかす,何も言わずに本を返す
      selected: 1
    - kind: divider
    - kind: chip
      text: ▶ 自動
    - kind: chip
      text: ⏩ 読んだ所を飛ばす
    - kind: chip
      text: 📜 ふり返り
    - kind: chip
      text: 💾 記録
~~~

---

**⚫ 白黒の石の盤面**
8×8のます目に石と、置ける場所の印。枚数と手番を上下に添える。

~~~toon
ui-mock:
  title: 白黒の石の盤面
  chrome: phone
  window_title: 白黒ならべ（対コンピューター）
  theme: light
  parts[5]:
    - kind: stats
      items[2]{label,value}:
        ● あなた,"12"
        ○ 相手,"20"
    - kind: cells
      look: grid
      header: true
      rows[9]:
        - [9]: "",a,b,c,d,e,f,g,h
        - [9]: 1,・,＋,●,○,●,・,●,・
        - [9]: 2,＋,＋,○,○,●,●,・,・
        - [9]: 3,＋,○,○,○,●,＋,●,＋
        - [9]: 4,○,○,○,○,●,○,○,＋
        - [9]: 5,＋,＋,○,○,○,●,＋,・
        - [9]: 6,・,＋,○,＋,○,・,●,・
        - [9]: 7,・,＋,＋,○,○,●,・,・
        - [9]: 8,・,・,＋,・,●,・,○,・
      chosen[1]: r2c5
      tones[1]{cell,tone}:
        ＋,success
    - kind: text
      text: ● の番です　＋ に置けます
      look: heading
    - kind: text
      text: 枠は相手の手　d1 に置いて 2枚返しました
      look: muted
    - kind: buttons
      items[3]{label,tone,mark}:
        ↺ 待った,neutral,
        💡 ヒント,info,
        投了,neutral,
~~~

---

**☗ 新聞の詰将棋**
盤の上半分だけを切り取った紙面の問題。持ち駒と段位の目安、答えは伏せる。

~~~toon
ui-mock:
  title: 新聞の詰将棋
  chrome: paper
  parts[6]:
    - kind: text
      text: きょうの詰将棋
      look: heading
    - kind: text
      text: 1手詰め・入門（1分で初級）
      look: muted
    - kind: cells
      look: grid
      header: true
      rows[5]:
        - [6]: 7,6,5,4,3,""
        - [6]: ▽銀,"",▽玉,"",▽桂,一
        - [6]: "","","","","",二
        - [6]: ▽歩,"",歩,"",▽歩,三
        - [6]: "","","","","",四
    - kind: pairs
      items[1]{label,value}:
        ☗ 持ち駒,金
    - kind: divider
      text: ヒント
    - kind: text
      text: 頭に置く駒は、歩が支える。答えはあすの紙面で。
~~~

---

**🔢 数独**
3段に分けた9×9のます目。選んだ数字が盤と下の数字キーで同じ色になり、入れるますに枠がつく。

~~~toon
ui-mock:
  title: 数独
  chrome: phone
  window_title: 数独 ふつう No.28
  parts[8]:
    - kind: pairs
      items[2]{label,value}:
        ⏱ 時間,"06:42"
        ✕ まちがい,1 / 3
    - kind: cells
      rows[3]:
        - [11]: 5,・,・,"",・,・,・,"",6,4,・
        - [11]: ・,・,・,"",・,・,3,"",1,5,9
        - [11]: 6,・,・,"",5,・,・,"",2,3,7
      chosen[1]: r3c3
      tones[1]{cell,tone}:
        1,accent
    - kind: cells
      rows[3]:
        - [11]: ・,2,9,"",1,・,8,"",3,7,5
        - [11]: ・,5,・,"",・,9,・,"",8,6,1
        - [11]: ・,・,6,"",7,3,5,"",・,・,・
      tones[1]{cell,tone}:
        1,accent
    - kind: cells
      rows[3]:
        - [11]: 7,3,8,"",・,4,1,"",5,2,・
        - [11]: 9,4,5,"",・,・,6,"",・,1,・
        - [11]: 1,・,・,"",3,5,7,"",9,・,4
      tones[1]{cell,tone}:
        1,accent
    - kind: progress
      value: 57
      text: 46 / 81 ます
    - kind: toggle
      text: 下書き
      on: false
    - kind: cells
      look: keys
      rows[1]:
        - [9]: 1,2,3,4,5,6,7,8,9
      chosen[1]: 1
      off[1]: 5
      tones[1]{cell,tone}:
        1,accent
    - kind: text
      text: 5 は9個そろいました
      look: muted
~~~

---

**🎱 忘年会のビンゴカード**
5×5の紙のカード。開いた数字は枠つき、ななめの列だけ色がつき、あと1つ。

~~~toon
ui-mock:
  title: 忘年会のビンゴカード
  chrome: paper
  parts[6]:
    - kind: text
      text: 青葉台町内会 お楽しみ会
      look: heading
    - kind: cells
      look: grid
      header: true
      rows[6]:
        - [5]: B,I,N,G,O
        - [5]: 3,18,33,52,64
        - [5]: 12,24,41,47,71
        - [5]: 7,29,FREE,60,68
        - [5]: 15,16,38,55,75
        - [5]: 9,21,45,49,62
      chosen[7]: 24,41,7,FREE,55,75,62
      tones[5]{cell,tone}:
        "3",warning
        "24",success
        FREE,success
        "55",success
        "62",success
    - kind: text
      text: ✋ リーチ！ あと「3」で ななめがそろう
      look: heading
    - kind: text
      text: 出た数（12個） 24 10 55 41 66 19 7 62 31 50 75 44
    - kind: pairs
      items[3]{label,value}:
        1番目,みかん 1箱
        2番目,ゆず湯セット
        3番目から,お菓子
    - kind: text
      text: カード番号 0083（見本）
      look: muted
~~~

---

**🟩 5文字の言葉当て**
当てた言葉が上から積もり、使えない字が五十音の盤から消えていく。

~~~toon
ui-mock:
  title: 5文字の言葉当て
  chrome: phone
  window_title: きょうの言葉 第214回
  theme: dark
  parts[5]:
    - kind: text
      text: ◎ 場所も合う　△ 別の場所　× 入っていない
      look: muted
    - kind: cells
      rows[6]:
        - [5]: あ×,ま△,の×,が×,わ×
        - [5]: や×,き◎,ざ×,か×,な×
        - [5]: ゆ◎,き◎,だ◎,ま△,り×
        - [5]: ゆ,き,だ,る,＿
        - [5]: ・,・,・,・,・
        - [5]: ・,・,・,・,・
      chosen[1]: ＿
      tones[13]{cell,tone}:
        ゆ◎,success
        き◎,success
        だ◎,success
        ま△,warning
        あ×,neutral
        の×,neutral
        が×,neutral
        わ×,neutral
        や×,neutral
        ざ×,neutral
        か×,neutral
        な×,neutral
        り×,neutral
    - kind: divider
      text: 残り 3回
    - kind: cells
      rows[5]:
        - [10]: わ,ら,や,ま,は,な,た,さ,か,あ
        - [10]: を,り,"",み,ひ,に,ち,し,き,い
        - [10]: ん,る,ゆ,む,ふ,ぬ,つ,す,く,う
        - [10]: ー,れ,"",め,へ,ね,て,せ,け,え
        - [10]: "゛",ろ,よ,も,ほ,の,と,そ,こ,お
      chosen[4]: ゆ,き,た,ま
      off[8]: わ,や,な,さ,か,あ,り,の
      tones[4]{cell,tone}:
        ゆ,success
        き,success
        た,success
        ま,warning
    - kind: buttons
      items[2]{label,tone,mark}:
        ⌫ 1字消す,neutral,
        決定,accent,
~~~

---

**🎤 カラオケの採点**
大きな点数の下に、お手本の音の棒と声の線。内訳の棒を足すと点数になる。

~~~toon
ui-mock:
  title: カラオケの採点
  chrome: tv
  theme: dark
  parts[5]:
    - kind: text
      text: ♪ 夜汽車のまどべ（架空の歌）
      look: muted
    - kind: text
      text: 87.432 点
      look: display
    - kind: image
      lines[8]:
        - [4]: 0,3.6,3,3.6
        - [4]: 3.5,5.4,6,5.4
        - [4]: 6.5,9,9,9
        - [4]: 9.5,7.2,12,7.2
        - [4]: 12.5,10.8,16,10.8
        - [4]: 16.5,5.4,19,5.4
        - [4]: 19.5,3.6,23,3.6
        - [32]: 0,2.88,1.5,3.78,3,3.6,4,4.86,5.5,5.58,7,8.28,8.5,9.18,10,7.74,11.5,7.02,13,9.9,14,11.16,15,10.44,16,10.98,17.5,5.94,20,3.96,23,3.42
      text: 横棒がお手本の音、線があなたの声
    - kind: bars
      items[4]{label,from,value,note,tone}:
        音程,0,88,35.120 / 40,accent
        表現,0,87,26.000 / 30,info
        安定,0,87,17.312 / 20,success
        リズム,0,90,9.000 / 10,warning
    - kind: pairs
      items[3]{label,value,look}:
        前回,84.915 点,muted
        のび,＋2.517 点,
        この部屋の順位,3人中 1位,
~~~

---

**🎫 ライブの入場券**
整理番号だけを大きくした紙の券。切り取り線の下が半券。

~~~toon
ui-mock:
  title: ライブの入場券
  chrome: paper
  parts[7]:
    - kind: text
      text: 【見本】ともしび楽団 冬のツアー
      look: heading
    - kind: text
      text: 2027年2月13日（土）　みなと音楽堂（架空）
    - kind: pairs
      items[4]{label,value}:
        開場,"17:00"
        開演,"18:00"
        券種,1階 立ち見
        入場順,A 300番までのあと
    - kind: text
      text: B 128
      look: display
    - kind: barcode
      look: qr
      text: 見本（読み取れません）
    - kind: divider
      text: ✂ キリトリ
    - kind: cells
      look: grid
      rows[2]:
        - [3]: 半券,2/13（土）,B128
        - [3]: 見本,飲み物引換,再入場 不可
~~~

---

**📺 テレビ番組表**
局が横、時刻が縦の大きなます目。予約した番組だけ枠がつく。

~~~toon
ui-mock:
  title: テレビ番組表
  chrome: browser
  window_title: 番組表 12月28日（月）夜
  parts[4]:
    - kind: tabs
      items[5]: 28 月,29 火,30 水,31 木,1 金
      selected: 1
    - kind: cells
      look: grid
      header: true
      rows[6]:
        - [5]: "",1 みなと,3 まなび,5 あおば,7 ひかり
        - [5]: 18時,🈑ニュース,こども工作,夕方情報局,アニメ祭り
        - [5]: 19時,歌の年忘れ,星と暮らす,早押し大会,旅する鍋
        - [5]: 20時,歌の年忘れ②,やさしい数学,🈞港町ドラマ,大食い列島
        - [5]: 21時,ニュース9,名曲の時間,🈡夜の探偵,映画 雪の駅
        - [5]: 22時,天気と経済,手話で話そう,スポーツ便,映画（続き）
      chosen[2]: 🈞港町ドラマ,🈡夜の探偵
    - kind: card
      title: 🈡夜の探偵 第10話
      text: 21:00〜21:54　5 あおば　最終回。消えた時計台の針を追う。
      note: ● 録画予約ずみ
      action: 毎週の予約を終える
      tone: danger
    - kind: text
      text: 🈑 字幕　🈞 初回　🈡 最終回　局も番組も架空
      look: muted
~~~

---

**⏺️ 録画の重なり**
3つの番組を時間の横棒で並べ、重なった15分をどうするか選ばせる。

~~~toon
ui-mock:
  title: 録画の重なり
  chrome: dialog
  window_title: 録画が重なっています
  theme: dark
  parts[6]:
    - kind: text
      text: 同時に録れるのは2番組まで。21:30〜21:45 に3つ重なります。
    - kind: bars
      items[3]{label,from,value,note,tone}:
        サッカー延長,0,69,"19:00-21:45",info
        夜の探偵,50,23,"21:00-21:54",success
        歴史さんぽ,63,25,"21:30-22:30",danger
    - kind: text
      text: 左端 19:00　右端 23:00
      look: muted
    - kind: radio
      items[3]: 歴史さんぽ を再放送（日曜 9:00）で録る,サッカー を 21:30 で止める,夜の探偵 をやめる
      selected: 1
    - kind: progress
      value: 82
      text: 録画の空き 残り 38時間
    - kind: buttons
      items[2]{label,tone,mark}:
        あとで決める,neutral,
        これで予約,accent,cursor
~~~

---

**🎡 遊園地の待ち時間**
園内の大きな掲示。待ち時間が長い順の横棒で、止まっている乗り物も分かる。

~~~toon
ui-mock:
  title: 遊園地の待ち時間
  chrome: tv
  parts[4]:
    - kind: text
      text: ただいまの待ち時間　14:20
      look: heading
    - kind: bars
      items[7]{label,from,value,note,tone}:
        🎢 雲のコースター,0,75,90分,danger
        🚀 星めぐり,0,50,60分,warning
        👻 からくり屋敷,0,38,45分,warning
        🎡 大観覧車,0,25,30分,info
        🛶 丸太くだり,0,17,20分,info
        🎠 回転木馬,0,4,5分,success
        🚂 園内列車,0,0,点検中,neutral
    - kind: toast
      icon: 🎺
      text: 15:00 からパレード。中央通りは 14:45 に通れなくなります
      tone: info
    - kind: columns
      items[2]:
        - title: 身長の決まり
          parts[1]:
            - kind: pairs
              items[2]{label,value}:
                🎢 雲のコースター,120 cm から
                🛶 丸太くだり,100 cm から
        - title: 閉園まで
          parts[1]:
            - kind: text
              text: 3時間40分
              look: display
~~~

---

**🏆 ランキング**

全体・フレンド・地域の切り替え、順位の表、自分の順位と次までの差

~~~toon
ui-mock:
  title: ランキング
  chrome: phone
  theme: dark
  parts[6]:
    - kind: statusbar
      time: "9:41"
      icons[3]: 📶,🛜,🔋
    - kind: appbar
      title: 週間ランキング
      leading: ‹
      actions[1]: ?
    - kind: tabs
      look: segments
      items[3]: 全体,フレンド,地域
      selected: 1
    - kind: table
      rows[5]:
        - [3]: 順位,名前,スコア
        - [3]: 🥇 1,はな,"98,400"
        - [3]: 🥈 2,たなか,"91,250"
        - [3]: 🥉 3,みょん,"88,900"
        - [3]: "4",さとう,"80,010"
    - kind: card
      text: "2 位まであと 2,350"
      note: 上位 4%
      title: あなたは 3 位
      action: 挑戦する
      tone: accent
    - kind: text
      text: 集計は日曜 24 時に締め切ります
      look: muted
~~~

---

**🏅 実績とバッジ**

達成の割合、取ったバッジとこれからのバッジ

~~~toon
ui-mock:
  title: 実績とバッジ
  chrome: phone
  parts[5]:
    - kind: statusbar
      time: "9:41"
      icons[3]: 📶,🛜,🔋
    - kind: appbar
      title: 実績
      leading: ‹
    - kind: progress
      text: 達成 29 / 50
      value: 58
    - kind: gallery
      columns: 3
      thumb: image
      items[6]{title,note,art,tone}:
        はじめの一歩,達成,👟,success
        7 日連続,達成,🔥,success
        早起き,達成,🌅,success
        100 km,あと 12 km,🏃,warning
        夜ふかし,未達成,🌙,neutral
        ？？？,ひみつ,❔,neutral
    - kind: toast
      text: 「7 日連続」を達成しました
      icon: 🏅
      tone: success
~~~

---

**🧙 キャラクターのステータス**

体力・魔力・経験値の棒、能力の数値、状態の印

~~~toon
ui-mock:
  title: キャラクターのステータス
  chrome: handheld
  parts[8]:
    - kind: text
      text: みょん　Lv. 24　旅人
      look: heading
    - kind: progress
      text: 体力 216 / 300
      value: 72
    - kind: progress
      text: 魔力 48 / 120
      value: 40
    - kind: progress
      text: 経験値　次のレベルまで 150
      value: 85
    - kind: table
      rows[2]:
        - [4]: ちから,まもり,すばやさ,うん
        - [4]: "38","31","44","27"
    - kind: chip
      text: 毒
    - kind: chip
      text: 攻撃↑
    - kind: buttons
      items[3]{label,tone,mark}:
        装備,neutral,""
        とくぎ,neutral,""
        もどる,neutral,""
~~~

---

**🤼 対戦の待ち合わせ**

集まった人数、参加者の準備の様子、ルールの選択

~~~toon
ui-mock:
  title: 対戦の待ち合わせ
  chrome: dialog
  window_title: マッチング
  parts[5]:
    - kind: progress
      text: 対戦相手を探しています… 3 / 4 人
      value: 75
    - kind: rows
      items[4]{text,icon,note}:
        みょん,🙂,準備 OK
        はな,😀,準備 OK
        たなか,🙂,接続中
        —,"",さがしています
    - kind: select
      text: ルール
      items[2]: ふつう,10 分
    - kind: toggle
      text: ボイスチャット
      on: false
    - kind: buttons
      items[2]{label,tone,mark}:
        やめる,danger,""
        準備 OK,accent,cursor
~~~
---
**🎞 映画館の座席選択**

座席の図から席を選び、凡例と料金のまとめを見る

~~~toon
ui-mock:
  title: 映画館の座席選択
  chrome: browser
  window_title: cinema.example.com/seats
  theme: dark
  parts[8]:
    - kind: breadcrumb
      items[3]: 作品,上映時間,座席
    - kind: stepper
      selected: 2
      items[4]: 時間,座席,券種,支払い
    - kind: text
      text: "星くずの航海・1月16日 18:40・スクリーン3"
      look: muted
    - kind: divider
      text: スクリーン
    - kind: cells
      rows[5]:
        - [11]: A1,A2,A3,A4,A5,"",A6,A7,A8,A9,A10
        - [11]: B1,B2,B3,B4,B5,"",B6,B7,B8,B9,B10
        - [11]: C1,C2,C3,C4,C5,"",C6,C7,C8,C9,C10
        - [11]: D1,D2,D3,D4,D5,"",D6,D7,D8,D9,D10
        - [11]: E1,E2,E3,E4,E5,"",E6,E7,E8,E9,E10
      chosen[2]: D4,D5
      off[12]: A4,A5,B3,B4,B5,B6,C8,C9,E1,E2,E9,E10
    - kind: text
      text: 太い枠は選んだ席、線で消した席は販売済み
      look: muted
    - kind: pairs
      items[3]{label,value,look}:
        D4 一般,"1,900円",
        D5 一般,"1,900円",
        合計 2枚,"3,800円",total
    - kind: buttons
      items[2]{label,tone,mark}:
        券種へ進む,accent,cursor
        選び直す,neutral,
~~~
---
**👆 映画館の座席選択**

動くところ: 選ぶと数と合計が変わる・タブで切り替える・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: 🎬 映画館の座席選択
    blocks[3]:
      - type: breadcrumb
        items[3]{label,href}:
          作品,"#"
          上映時間,"#"
          座席,""
      - type: stepper
        label: 購入の流れ
        current: 2
        steps[4]{label,note}:
          時間,"18:40 か 21:10"
          座席,席を選ぶ
          券種,一般・学生・シニア
          支払い,
      - type: tabs
        look: select
        tabs[2]:
          - label: "18:40 スクリーン3"
            blocks[1]:
              - type: tally
                label: 💺 席を選ぶ（一般 1,900円）
                look: cells
                columns: 11
                unit: 円
                note: 薄い席は販売済み。上がスクリーン側。購入は行われません
                items[55]{text,value,count,off}:
                  A1,1900,,
                  A2,1900,,
                  A3,1900,,
                  A4,1900,,true
                  A5,1900,,true
                  "","","",""
                  A6,1900,,
                  A7,1900,,
                  A8,1900,,
                  A9,1900,,
                  A10,1900,,
                  B1,1900,,
                  B2,1900,,
                  B3,1900,,true
                  B4,1900,,true
                  B5,1900,,true
                  "","","",""
                  B6,1900,,true
                  B7,1900,,
                  B8,1900,,
                  B9,1900,,
                  B10,1900,,
                  C1,1900,,
                  C2,1900,,
                  C3,1900,,
                  C4,1900,,
                  C5,1900,,
                  "","","",""
                  C6,1900,,
                  C7,1900,,
                  C8,1900,,true
                  C9,1900,,true
                  C10,1900,,
                  D1,1900,,
                  D2,1900,,
                  D3,1900,,
                  D4,1900,1,
                  D5,1900,1,
                  "","","",""
                  D6,1900,,
                  D7,1900,,
                  D8,1900,,
                  D9,1900,,
                  D10,1900,,
                  E1,1900,,true
                  E2,1900,,true
                  E3,1900,,
                  E4,1900,,
                  E5,1900,,
                  "","","",""
                  E6,1900,,
                  E7,1900,,
                  E8,1900,,
                  E9,1900,,true
                  E10,1900,,true
          - label: "21:10 スクリーン1"
            blocks[1]:
              - type: tally
                label: 💺 席を選ぶ（一般 1,900円）
                look: cells
                columns: 11
                unit: 円
                note: 薄い席は販売済み。上がスクリーン側。購入は行われません
                items[33]{text,value,count,off}:
                  A1,1900,,
                  A2,1900,,
                  A3,1900,,
                  A4,1900,,
                  A5,1900,,
                  "","","",""
                  A6,1900,,
                  A7,1900,,
                  A8,1900,,
                  A9,1900,,
                  A10,1900,,
                  B1,1900,,
                  B2,1900,,
                  B3,1900,,true
                  B4,1900,,true
                  B5,1900,,
                  "","","",""
                  B6,1900,,
                  B7,1900,,
                  B8,1900,,
                  B9,1900,,
                  B10,1900,,
                  C1,1900,,
                  C2,1900,,
                  C3,1900,,
                  C4,1900,,
                  C5,1900,,
                  "","","",""
                  C6,1900,,
                  C7,1900,,
                  C8,1900,,
                  C9,1900,,
                  C10,1900,,
~~~
---
**🎪 イベントのチケット**

席の情報、入場のコード、同じ注文の券の切り替え

~~~toon
ui-mock:
  title: イベントのチケット
  chrome: phone
  theme: dark
  parts[8]:
    - kind: appbar
      leading: ‹
      title: マイチケット
      actions[1]: ⤴
    - kind: tabs
      look: segments
      selected: 1
      items[2]: 1枚目,2枚目
    - kind: image
      art: 🎪
      text: 星空フェスティバル 2027
    - kind: pairs
      items[3]{label,value,look}:
        日時,"2/11 開場 16:00 開演 17:00",
        会場,みなと市民ホール,
        座席,1階 C列 14番,total
    - kind: barcode
      look: qr
      text: 入場口でこの画面を見せてください（見本）
    - kind: toast
      icon: ℹ
      tone: info
      text: 画面の写しでは入場できません
    - kind: pagination
      count: 2
      selected: 1
    - kind: buttons
      items[2]{label,tone,mark}:
        同行者に渡す,accent,cursor
        会場への道,neutral,
~~~
---
**👆 イベントのチケット**

動くところ: タブで切り替える・開け閉めする

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🎪 イベントのチケット
    blocks[3]:
      - type: tabs
        look: segments
        tabs[2]:
          - label: 🎫 1枚目
            blocks[1]:
              - type: kv
                rows[4]:
                  - [2]: 公演,星空フェスティバル 2027
                  - [2]: 日時,"2/11 開場 16:00 開演 17:00"
                  - [2]: 会場,みなと市民ホール
                  - [2]: 座席,1階 C列 14番
          - label: 🎫 2枚目
            blocks[1]:
              - type: kv
                rows[4]:
                  - [2]: 公演,星空フェスティバル 2027
                  - [2]: 日時,"2/11 開場 16:00 開演 17:00"
                  - [2]: 会場,みなと市民ホール
                  - [2]: 座席,1階 C列 15番
      - type: notice
        tone: info
        title: 入場について
        text: 画面の写しでは入場できません。
      - type: accordion
        items[2]{text,note,open}:
          同行者に渡すには？,2枚目を選び、相手のメールアドレスへ送ります。,
          行けなくなったら？,公演の3日前まで払い戻しができます。,
~~~
---
**❔ 携帯ゲーム機のクイズ**

問題の番号と点、時間の棒、問題、4 つの答え

~~~toon
ui-mock:
  title: 携帯ゲーム機のクイズ
  chrome: handheld
  theme: dark
  parts[6]:
    - kind: stats
      items[3]{label,value}:
        問題,7/10
        正解,"5"
        点,"500"
    - kind: progress
      text: のこり時間
      value: 70
    - kind: text
      text: 1日がいちばん長い惑星はどれ？
      look: heading
    - kind: cells
      look: keys
      rows[2]:
        - [2]: Ⓐ 地球,Ⓑ 金星
        - [2]: Ⓒ 火星,Ⓓ 木星
      chosen[1]: Ⓑ 金星
      off[1]: Ⓓ 木星
    - kind: toast
      icon: 💡
      tone: info
      text: ヒント：太陽に近いほうから2番目（木星は消しました）
    - kind: buttons
      items[2]{label,tone,mark}:
        Ⓑ もどる,neutral,
        Ⓐ けってい,accent,cursor
~~~
---
**⚾ 試合速報（架空のチーム）**

得点板、回ごとの表、できごとの吹き出し。チームは架空

~~~toon
ui-mock:
  title: 試合速報（架空のチーム）
  chrome: phone
  theme: dark
  parts[8]:
    - kind: appbar
      leading: ‹
      title: 7回ウラ 進行中
      actions[2]: 🔔,↻
    - kind: text
      text: 3 － 4
      look: display
    - kind: text
      text: みかんスターズ － あおぞらウェーブ（7回ウラ 2アウト）
      look: muted
    - kind: tabs
      selected: 1
      items[3]: 速報,スコア,成績
    - kind: cells
      look: grid
      header: true
      rows[3]:
        - [9]: チーム,1,2,3,4,5,6,7,計
        - [9]: みかん,0,1,0,2,0,0,0,3
        - [9]: あおぞら,1,0,0,0,2,0,1,4
      chosen[1]: r3c8
    - kind: columns
      items[2]:
        - title: 走者 一・三塁
          wide: true
          parts[1]:
            - kind: image
              lines[1]:
                - [10]: 40,0,80,40,40,80,0,40,40,0
              dots[2]:
                - [3]: 80,40,6
                - [3]: 0,40,6
              labels[4]{x,y,text}:
                40,-10,本
                96,40,一
                40,90,二
                -16,40,三
        - title: カウント
          parts[1]:
            - kind: cells
              rows[3]:
                - [4]: B,●,●,○
                - [4]: S,●,○,""
                - [4]: O,●,●,""
              tones[3]{cell,tone}:
                r1c2,success
                r1c3,success
                r2c2,warning
    - kind: bubble
      text: 4番 木下、レフト前へ！ 三塁走者がかえって勝ち越し
      side: left
      tone: success
      reaction: 🎉
    - kind: bubble
      text: 3番 大野は空振り三振で2アウト
      side: left
~~~
---
**👆 試合速報（架空のチーム）**

動くところ: タブで切り替える

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: ⚾ 試合速報（架空のチーム）
    blocks[2]:
      - type: stats
        items[3]:
          - [2]: みかんスターズ,3
          - [2]: 7回ウラ,2アウト
          - [2]: あおぞらウェーブ,4
      - type: tabs
        tabs[3]:
          - label: 速報
            blocks[1]:
              - type: bubbles
                items[3]{who,text,side,reaction}:
                  7回ウラ,4番 木下、レフト前へ！ 三塁走者がかえって勝ち越し,,🎉
                  7回ウラ,3番 大野は空振り三振で2アウト,,
                  7回オモテ,みかんスターズは三者凡退,,
          - label: スコア
            blocks[1]:
              - type: table
                caption: 回ごとの得点
                headers[9]: チーム,1回,2回,3回,4回,5回,6回,7回,計
                rows[2]:
                  - [9]: みかん,0,1,0,2,0,0,0,3
                  - [9]: あおぞら,1,0,0,0,2,0,1,4
          - label: 成績
            blocks[1]:
              - type: table
                headers[3]: 打者,打数,安打
                rows[3]:
                  - [3]: 木下,3,2
                  - [3]: 大野,3,0
                  - [3]: 森,2,1
~~~
---
**👾 ゲームのランキング（携帯ゲーム機）**

モードのタブ、上位 5 人、自分の順位

~~~toon
ui-mock:
  title: ゲームのランキング（携帯ゲーム機）
  chrome: handheld
  theme: dark
  parts[6]:
    - kind: text
      text: 🏆 ほしあつめ ランキング
      look: heading
    - kind: tabs
      selected: 2
      items[3]: きょう,今週,ぜんぶ
    - kind: table
      rows[6]:
        - [3]: 順位,なまえ,スコア
        - [3]: 👑 1,SORA,"98,400"
        - [3]: "2",MIKAN,"91,250"
        - [3]: "3",KUMA,"88,010"
        - [3]: "4",HANA,"76,300"
        - [3]: "5",YUKI,"70,120"
    - kind: divider
      text: あなた
    - kind: card
      title: 27位 PLAYER1
      text: スコア 41,800 ・ あと 1,200 で 26位
      tone: accent
    - kind: text
      text: Ⓐ もういちど　Ⓑ もどる
      look: muted
~~~
---
**🎣 釣果の記録**

釣った魚の写真、合計、釣果の表、場所の選択

~~~toon
ui-mock:
  title: 釣果の記録
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ☰
      title: 釣りノート
      actions[2]: 🔍,📅
    - kind: image
      art: 🐟
      text: アジ 24cm ・ みなと堤防
    - kind: stats
      items[3]{label,value}:
        きょう,5匹
        最大,24cm
        今月,31匹
    - kind: select
      text: 場所と潮
      items[2]: みなと堤防,中潮
    - kind: table
      rows[5]:
        - [4]: 時刻,魚,大きさ,しかけ
        - [4]: "05:40",アジ,24cm,サビキ
        - [4]: "06:05",アジ,19cm,サビキ
        - [4]: "06:30",イワシ,14cm,サビキ
        - [4]: "07:10",カサゴ,18cm,ぶっこみ
    - kind: image
      lines[2]:
        - [4]: 0,0,180,0
        - [26]: 0,30,15,45,30,50,45,45,60,30,75,15,90,10,105,15,120,30,135,45,150,50,165,45,180,30
      dots[1]:
        - [3]: 75,15,5
      labels[6]{x,y,text}:
        30,60,満ち
        150,60,満ち
        114,4,引き
        62,4,いま
        30,-8,3時
        150,-8,15時
      text: 潮の動き（● がいま 7時半）
    - kind: fab
      icon: ＋
      label: 釣れた
      tone: accent
~~~
---
**👆 釣果の記録**

動くところ: 選ぶと数と合計が変わる・札で絞り込む

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🎣 釣果の記録
    blocks[4]:
      - type: stats
        items[3]:
          - [2]: きょう,5匹
          - [2]: 最大,24cm
          - [2]: 今月,31匹
      - type: tally
        label: 🎣 釣れた数をかぞえる
        unit: 匹
        note: 釣れるたびに ＋ を押すと、合計が変わります（保存はされません）
        items[4]{icon,text,note,value,most,count}:
          🐟,アジ,サビキ,1,9,3
          🐟,イワシ,サビキ,1,9,1
          🐡,カサゴ,ぶっこみ,1,9,1
          🦑,イカ,エギ,1,9,
      - type: filter
        label: 魚でしぼる
        one: true
        tags[3]: アジ,イワシ,カサゴ
        items[5]{icon,text,note,tags}:
          🐟,アジ 24cm ・ サビキ,"05:40",アジ
          🐟,アジ 19cm ・ サビキ,"06:05",アジ
          🐟,イワシ 14cm ・ サビキ,"06:30",イワシ
          🐡,カサゴ 18cm ・ ぶっこみ,"07:10",カサゴ
          🐟,アジ 21cm ・ サビキ,"07:25",アジ
      - type: kv
        rows[3]:
          - [2]: 場所,みなと堤防
          - [2]: 潮,中潮
          - [2]: 天気,くもり
~~~

---

**🃏 カードパズルのクリア結果**

横長の結果画面。5枚のカードとそろった柄、中央の大きなスコア、次の画面へ進む目印。点数だけを表示する非換金の架空パズルで、賭け・支払・払戻しはない。

~~~toon
ui-mock:
  title: カードパズルのクリア結果
  chrome: tv
  theme: dark
  parts[6]:
    - kind: appbar
      title: 絵柄あわせ（見本）
      leading: "?"
      actions[1]: ✕
    - kind: text
      text: Congratulations!
      look: heading
    - kind: chip
      text: 四つの絵柄がそろいました
      tone: accent
      on: true
    - kind: cells
      look: keys
      rows[3]:
        - [5]: 3,3,4,3,3
        - [5]: ★,★,◆,★,★
        - [5]: 3,3,4,3,3
      chosen[4]: r2c1,r2c2,r2c4,r2c5
      tones[4]{cell,tone}:
        r2c1,accent
        r2c2,accent
        r2c4,accent
        r2c5,accent
    - kind: text
      text: 1200 点
      look: display
    - kind: text
      text: パズル得点 ・ タップして次の問題へ
      look: muted
~~~
:::
::::

## 🔌 家電・機械・車

- 👆 同時に使う家電の電力・部屋ごとのつけっぱなし・警告灯の意味・EV充電スタンド・ATMの引き出し・ホーム画面のアプリ一覧・時計とアラーム・アプリストアの詳細・テレビのホーム・ストレージの使用量・雨雲レーダー
- 🖼 エアコンのリモコン・テレビのリモコン・電子レンジ・洗濯機・給湯器のリモコン・冷蔵庫の中身・家の機器の一覧・電気の使用量・掃除ロボットの地図・世界時計・腕時計の文字盤・エレベーター・飲み物の自動販売機・ATMの取引選択（見本）・コインロッカー・給油機・車のメーター・デジタルカメラの撮影画面・監視カメラの4画面・ポモドーロタイマー・EV充電スタンド・ATMの引き出し・カメラの撮影画面・音声アシスタント・ロック画面・ホーム画面のアプリ一覧・電卓・時計とアラーム・アプリストアの詳細・テレビのホーム・ストレージの使用量・雨雲レーダー・Wi-Fiの接続設定カード

::::details 🔌 家電・機械・車（絵 33・動く版 11）
:::samples 🔌 家電・機械・車（絵 33・動く版 11）
**👆 同時に使う家電の電力**

使う家電を選ぶと、点数と合計のワット数が変わる

~~~toon
blocks[1]:
  - type: tally
    label: 🔌 いま一緒に使うもの
    unit: W
    note: 数字は見本。実際の値は機器の銘板や説明書にあります
    items[12]{icon,text,note,value,most,count}:
      🧊,冷蔵庫,つけたまま,150,,1
      💡,部屋の照明,1 部屋あたり,40,5,2
      🌡️,エアコン,暖房 · 落ち着いたあと,600,3,
      🍲,電子レンジ,500 W で温め中,1000,,
      🫖,電気ケトル,わくまで数分,1250,,
      🍚,炊飯器,炊いているあいだ,700,,
      🧺,洗濯機,乾燥なし,400,,
      🧹,掃除機,強,1000,,
      💨,ドライヤー,温風,1200,,
      📺,テレビ,,120,2,
      💻,ノートパソコン,充電しながら,50,3,
      🛋️,こたつ,中,300,,
~~~

---

**👆 部屋ごとのつけっぱなし**

部屋を選んでスイッチを入れると、つけたままの電気代の目安が開き、切ると止まっている時の様子に替わる

~~~toon
blocks[2]:
  - type: tabs
    id: room-tabs
    look: segments
    tabs[4]:
      - label: 📺 居間
        blocks[3]:
          - type: switch
            id: room-lamp
            label: 💡 天井の照明
            on: true
            blocks[1]:
              - type: stats
                items[3]:
                  - [2]: 使う電力,40 W
                  - [2]: 1 時間,約 1.2 円
                  - [2]: 8 時間,約 9.9 円
            off[1]{type,text}:
              text,消えています
          - type: switch
            id: room-aircon
            label: 🌡️ エアコン
            on: true
            blocks[1]:
              - type: stats
                items[3]:
                  - [2]: 使う電力,600 W
                  - [2]: 1 時間,約 18.6 円
                  - [2]: 8 時間,約 148.8 円
            off[1]{type,text}:
              text,止まっています。リモコンの受信だけ待っています
          - type: switch
            id: room-tv
            label: 📺 テレビ
            on: false
            blocks[1]:
              - type: stats
                items[3]:
                  - [2]: 使う電力,120 W
                  - [2]: 1 時間,約 3.7 円
                  - [2]: 8 時間,約 29.8 円
            off[1]{type,text}:
              text,画面は消えています。録画の予約は残ります
      - label: 🍳 台所
        blocks[2]:
          - type: switch
            id: room-fan
            label: 🌀 換気扇
            on: true
            blocks[1]:
              - type: stats
                items[3]:
                  - [2]: 使う電力,30 W
                  - [2]: 1 時間,約 0.9 円
                  - [2]: 8 時間,約 7.4 円
            off[1]{type,text}:
              text,止まっています
          - type: switch
            id: room-sink
            label: 🔦 手元の照明
            on: false
            blocks[1]:
              - type: stats
                items[3]:
                  - [2]: 使う電力,10 W
                  - [2]: 1 時間,約 0.3 円
                  - [2]: 8 時間,約 2.5 円
            off[1]{type,text}:
              text,消えています。流しの上の細い灯りです
      - label: 🌙 寝室
        blocks[2]:
          - type: switch
            id: room-mist
            label: 💧 加湿器
            on: true
            blocks[1]:
              - type: stats
                items[3]:
                  - [2]: 使う電力,250 W
                  - [2]: 1 時間,約 7.8 円
                  - [2]: 8 時間,約 62.0 円
            off[1]{type,text}:
              text,止まっています。タンクの水は残っています
          - type: switch
            id: room-night
            label: 🕯️ 間接照明
            on: false
            blocks[1]:
              - type: stats
                items[3]:
                  - [2]: 使う電力,8 W
                  - [2]: 1 時間,約 0.2 円
                  - [2]: 8 時間,約 2.0 円
            off[1]{type,text}:
              text,消えています。枕元の小さな灯りです
      - label: 🚪 玄関
        blocks[2]:
          - type: switch
            id: room-porch
            label: 🏮 外灯
            on: true
            blocks[1]:
              - type: stats
                items[3]:
                  - [2]: 使う電力,15 W
                  - [2]: 1 時間,約 0.5 円
                  - [2]: 8 時間,約 3.7 円
            off[1]{type,text}:
              text,消えています。暗くなると自分でつきます
          - type: switch
            id: room-shoes
            label: 👟 靴の乾燥機
            on: false
            blocks[1]:
              - type: stats
                items[3]:
                  - [2]: 使う電力,300 W
                  - [2]: 1 時間,約 9.3 円
                  - [2]: 8 時間,約 74.4 円
            off[1]{type,text}:
              text,止まっています。使うのは雨の日だけです
  - type: text
    text: 1 kWh 31 円で計算した見本です。本物の機器にはつながっていません。
    muted: true
~~~

---

**👆 警告灯の意味**

色の札を押すと、その色のランプだけに絞られ、下の行を押すと色ごとの見方が開く

~~~toon
blocks[2]:
  - type: filter
    id: dash-lamps
    label: 🚗 メーターのランプ
    tags[4]: 🔴 赤,🟡 黄,🟢 緑,🔵 青
    items[16]{icon,text,note,tags}:
      🛢️,油の圧力,エンジンオイルの圧力が下がっている,🔴 赤
      🌡️,水温が高い,冷却水が熱くなりすぎている,🔴 赤
      🔋,充電,発電や充電の系統に異常がある,🔴 赤
      🅿️,ブレーキ,駐車ブレーキがかかっている · 液が減っている,🔴 赤
      💺,シートベルト,締めていない席がある,🔴 赤
      🚪,半ドア,閉まりきっていないドアがある,🔴 赤
      ⚙️,エンジン,エンジンの制御に異常がある,🟡 黄
      🛑,ABS,急ブレーキを助ける装置に異常がある,🟡 黄
      🛞,タイヤの空気圧,空気が減っているタイヤがある,🟡 黄
      ⛽,燃料,残りが少ない,🟡 黄
      〰️,横すべり防止,点滅は働いている印 · 点灯は異常か停止中,🟡 黄
      💡,ライト,車幅灯や前照灯がついている,🟢 緑
      ↔️,方向指示,ウインカーや非常点滅灯が動いている,🟢 緑
      🌫️,前の霧灯,フォグランプがついている,🟢 緑
      🔦,ハイビーム,ライトが上向きになっている,🔵 青
      ❄️,水温が低い,エンジンがまだ温まっていない,🔵 青
  - type: accordion
    id: dash-colors
    one: true
    items[4]{text,note}:
      🔴 赤は危険や異常,安全な場所に止めて説明書を確かめる色です。ベルトや半ドアのように、その場で直せるものもあります。
      🟡 黄は注意,早めの点検や補給を知らせる色です。
      🟢 緑と 🔵 青は動作中,ライトなどが働いている印で、異常ではありません。
      📖 車によって違うところ,絵柄や色や出かたは車種で変わります。正しい意味は、その車の説明書にあります。
~~~

---

**❄️ エアコンのリモコン**
丸い目盛りのつまみを上に、温度の大きな数字と、よく使うキーを2段

~~~toon
ui-mock:
  title: エアコンのリモコン
  chrome: phone
  window_title: 居間のエアコン
  parts[7]:
    - kind: image
      lines[2]:
        - [32]: -7.07,-7.07,-8.91,-4.54,-9.88,-1.56,-9.88,1.56,-8.91,4.54,-7.07,7.07,-4.54,8.91,-1.56,9.88,1.56,9.88,4.54,8.91,7.07,7.07,8.91,4.54,9.88,1.56,9.88,-1.56,8.91,-4.54,7.07,-7.07
        - [16]: -6.08,-6.08,-7.13,-4.81,-7.92,-3.35,-8.41,-1.78,-8.6,-0.14,-8.47,1.51,-8.02,3.1,-7.28,4.58
      dots[1]:
        - [3]: -8.47,5.32,1
      labels[5]{x,y,text}:
        -8.77,-8.77,"16"
        -11.01,6.92,"20"
        0,12,"23"
        8.77,-8.77,"30"
        0,0,暖房
      text: ◀ つまみを回して決める ▶
    - kind: text
      text: 20.0 ℃
      look: display
    - kind: text
      text: 暖房 · いまの室温 17.5 ℃ · 湿度 38%
      look: muted
    - kind: tabs
      look: segments
      items[4]: 自動,冷房,暖房,除湿
      selected: 3
    - kind: cells
      look: keys
      rows[2]:
        - [3]: 風量,風向,タイマー
        - [3]: 静か,内部乾燥,停止
      chosen[1]: 静か
    - kind: toggle
      text: 切タイマー 23:00
      on: true
    - kind: text
      text: いま 21:20 · あと 1 時間 40 分で止まります
      look: muted
~~~

---

**📺 テレビのリモコン**
部品はほぼ1枚の鍵盤だけ。数字・音量・十字キーが縦に続き、最後に4色のボタン

~~~toon
ui-mock:
  title: テレビのリモコン
  chrome: panel
  window_title: テレビ
  theme: dark
  parts[3]:
    - kind: cells
      look: keys
      rows[10]:
        - [3]: 電源,"",入力切換
        - [3]: 1,2,3
        - [3]: 4,5,6
        - [3]: 7,8,9
        - [3]: 10,11,12
        - [3]: 音量＋,消音,選局＋
        - [3]: 音量－,字幕,選局－
        - [3]: 番組表,▲,録画一覧
        - [3]: ◀,決定,▶
        - [3]: 戻る,▼,メニュー
      chosen[1]: 決定
      tones[1]{cell,tone}:
        電源,danger
    - kind: cells
      look: keys
      rows[1]:
        - [4]: 青,赤,緑,黄
      tones[4]{cell,tone}:
        青,info
        赤,danger
        緑,success
        黄,warning
    - kind: cells
      look: keys
      rows[1]:
        - [5]: ⏪,▶Ⅱ,⏩,■,●
      tones[1]{cell,tone}:
        ●,danger
~~~

---

**🍲 電子レンジ**
左に庫内の窓、右に残り時間と操作キー。本体を正面から見た形

~~~toon
ui-mock:
  title: 電子レンジ
  chrome: panel
  window_title: 電子レンジ
  parts[2]:
    - kind: columns
      items[2]:
        - title: 庫内
          wide: true
          parts[2]:
            - kind: image
              lines[8]:
                - [10]: 0,0,40,0,40,24,0,24,0,0
                - [32]: 34,5,32.79,6.06,29.37,6.93,24.33,7.47,18.54,7.59,13,7.25,8.67,6.53,6.31,5.54,6.31,4.46,8.67,3.47,13,2.75,18.54,2.41,24.33,2.53,29.37,3.07,32.79,3.94,34,5
                - [4]: 16.5,5.5,15,13
                - [4]: 23.5,5.5,25,13
                - [32]: 25,13,24.57,13.41,23.35,13.74,21.55,13.95,19.48,13.99,17.5,13.87,15.95,13.59,15.11,13.21,15.11,12.79,15.95,12.41,17.5,12.13,19.48,12.01,21.55,12.05,23.35,12.26,24.57,12.59,25,13
                - [8]: 24.7,11.5,28,11.5,28,8,24,8
                - [8]: 18,15.5,17,17.5,19,19,18,21
                - [8]: 22,15.5,21,17.5,23,19,22,21
            - kind: progress
              text: 牛乳をあたため中
              value: 60
        - title: 操作
          parts[4]:
            - kind: text
              text: "0:36"
              look: display
            - kind: text
              text: 500 W · 1 分 30 秒
              look: muted
            - kind: cells
              look: keys
              rows[3]:
                - [2]: あたため,解凍
                - [2]: 飲み物,お弁当
                - [2]: 10分,1分
              chosen[1]: 飲み物
            - kind: buttons
              items[2]{label,tone,mark}:
                とりけし,danger,
                スタート,success,
    - kind: text
      text: 容器が熱くなります。ミトンを使って取り出してください
      look: muted
~~~

---

**🧺 洗濯機**
残り時間を大きく出し、給水から仕上がりまでの行程を時刻つきの縦線でたどる

~~~toon
ui-mock:
  title: 洗濯機
  chrome: phone
  window_title: 洗濯機
  parts[6]:
    - kind: text
      text: 残り 19 分
      look: display
    - kind: text
      text: 標準コース · いま 07:31
      look: muted
    - kind: timeline
      items[5]{time,text,note,state}:
        "07:10",洗い,15 分,done
        "07:25",すすぎ 1 回目,8 分のうち 6 分まで,now
        "07:33",すすぎ 2 回目,8 分 · 柔軟剤はここで入ります,todo
        "07:41",脱水,9 分,todo
        "07:50",できあがり,ブザーでお知らせ,todo
    - kind: pairs
      items[3]{label,value,look}:
        洗濯物,4.5 kg,
        水の量,48 L,
        洗剤の目安,0.7 杯,
    - kind: toast
      icon: 🔒
      tone: warning
      text: ふたはロック中です
    - kind: buttons
      items[2]{label,tone,mark}:
        一時停止,accent,
        脱水を短く,neutral,
~~~

---

**🛁 給湯器のリモコン**
給湯とふろの温度を左右に並べ、お湯はりの進み具合と3つのスイッチを下に置く

~~~toon
ui-mock:
  title: 給湯器のリモコン
  chrome: panel
  window_title: 台所リモコン
  parts[7]:
    - kind: columns
      items[2]:
        - title: 給湯
          parts[2]:
            - kind: text
              text: 40 ℃
              look: display
            - kind: cells
              look: keys
              rows[1]:
                - [2]: ▼,▲
        - title: ふろ
          parts[2]:
            - kind: text
              text: 41 ℃
              look: display
            - kind: cells
              look: keys
              rows[1]:
                - [2]: ぬるく,あつく
    - kind: progress
      text: お湯はり中 · 117 L / 180 L
      value: 65
    - kind: toggle
      text: ふろ自動
      on: true
    - kind: toggle
      text: 追いだき
      on: false
    - kind: toggle
      text: 台所を優先
      on: true
    - kind: bubble
      side: left
      text: 🔊 あと 6 分ほどで、お風呂がわきます
    - kind: chip
      text: 📞 浴室から呼び出し
~~~

---

**🥬 冷蔵庫の中身**
棚板を区切り線、食べ物を札にして、扉を開けたときの段の順に並べる

~~~toon
ui-mock:
  title: 冷蔵庫の中身
  chrome: phone
  window_title: 冷蔵庫の中身
  theme: light
  parts[8]:
    - kind: toast
      icon: ⏰
      tone: warning
      text: きょう 12/28（月）まで：豆腐
    - kind: columns
      items[2]:
        - title: 冷蔵室
          wide: true
          parts[6]:
            - kind: chip
              text: 🍲 カレーの残り
            - kind: chip
              text: 🥛 ヨーグルト 3
            - kind: divider
              text: 下の段
            - kind: chip
              text: 豆腐 · きょうまで
            - kind: chip
              text: 🥓 ベーコン 1/4
            - kind: chip
              text: 🧀 チーズ 1/15
        - title: ドア
          parts[4]:
            - kind: chip
              text: 🥚 6 個
            - kind: chip
              text: 🧈 バター
            - kind: chip
              text: 🥛 牛乳 半分
            - kind: chip
              text: 🍶 しょうゆ
    - kind: divider
      text: 野菜室
    - kind: chip
      text: 🥕 にんじん 2
    - kind: chip
      text: 🥬 白菜 四分の一
    - kind: divider
      text: 冷凍室
    - kind: chip
      text: 🍚 ごはん 3 食
    - kind: chip
      text: 🧊 氷 満杯
~~~

---

**🏠 家の機器の一覧**

部屋のタブ、室温などの数、部屋ごとの機器の切り替えとつまみ、まとめて動かす場面のボタン

~~~toon
ui-mock:
  title: 家の機器の一覧
  chrome: browser
  window_title: わが家の機器（見本）
  parts[4]:
    - kind: tabs
      items[4]: 部屋,種類,自動化,記録
      selected: 1
    - kind: stats
      items[3]{label,value}:
        室温,22℃
        湿度,48%
        電力,320W
    - kind: columns
      items[4]:
        - title: 📺 居間
          wide: false
          parts[3]:
            - kind: toggle
              text: 天井の照明
              on: true
            - kind: toggle
              text: テレビ
              on: false
            - kind: slider
              text: 明るさ
              value: 70
        - title: 🍳 台所
          wide: false
          parts[3]:
            - kind: toggle
              text: 換気扇
              on: true
            - kind: toggle
              text: 手元の照明
              on: true
            - kind: text
              text: 冷蔵庫 3 ℃
              look: muted
        - title: 🌙 寝室
          wide: false
          parts[3]:
            - kind: toggle
              text: 加湿器
              on: true
            - kind: toggle
              text: 間接照明
              on: false
            - kind: text
              text: 19.5 ℃ · 45%
              look: muted
        - title: 🚪 玄関
          wide: false
          parts[3]:
            - kind: toggle
              text: 外灯
              on: true
            - kind: chip
              text: 🔒 施錠ずみ
              on: false
            - kind: text
              text: ドアの電池 18%
              look: muted
    - kind: buttons
      items[3]{label,tone,mark}:
        いってきます（全部消す）,accent,""
        ただいま,neutral,""
        おやすみ,neutral,""
~~~

---

**⚡ 電気の使用量**
1日の合計を大きく、3時間ごとの横棒で夕方の山を見せ、前の日との差を明細で

~~~toon
ui-mock:
  title: 電気の使用量
  chrome: phone
  window_title: 電気の使用量
  theme: dark
  parts[5]:
    - kind: tabs
      look: segments
      items[3]: 日,週,月
    - kind: text
      text: 8.4 kWh
      look: display
    - kind: text
      text: 12月27日（日） · 約 260 円（1 kWh 31 円の見本）
      look: muted
    - kind: bars
      items[8]{label,value,note,tone}:
        0〜3時,20,"0.5",info
        3〜6時,16,"0.4",info
        6〜9時,60,"1.5",accent
        9〜12時,32,"0.8",info
        12〜15時,36,"0.9",info
        15〜18時,28,"0.7",info
        18〜21時,88,"2.2",warning
        21〜24時,56,"1.4",accent
    - kind: pairs
      items[3]{label,value,look}:
        前の日,9.1 kWh,muted
        差,－0.7 kWh,
        12月ここまで,238 kWh,total
~~~

---

**🤖 掃除ロボットの地図**
間取りと通った道の線画が主役。部屋ごとの広さと進みを小さな表で添える

~~~toon
ui-mock:
  title: 掃除ロボットの地図
  chrome: phone
  window_title: 掃除中
  parts[5]:
    - kind: image
      lines[7]:
        - [10]: 0,0,80,0,80,40,0,40,0,0
        - [4]: 48,0,48,14
        - [4]: 48,22,48,40
        - [4]: 48,20,58,20
        - [4]: 68,20,80,20
        - [24]: 4,4,4,36,8,36,8,4,12,4,12,36,16,36,16,4,20,4,20,36,24,36,24,15
        - [8]: 42,40,42,36,47,36,47,40
      dots[1]:
        - [3]: 24,12,3
      labels[4]{x,y,text}:
        36,20,居間
        64,30,台所 ✓
        64,10,寝室
        35,35,充電台
      text: 丸が本体、折り返しの線が通った道
    - kind: progress
      text: 30 m² のうち 15 m²
      value: 50
    - kind: table
      rows[4]:
        - [3]: 部屋,広さ,状態
        - [3]: 台所,6 m²,✓ 済み
        - [3]: 居間,18 m²,◉ 半分まで
        - [3]: 寝室,6 m²,○ このあと
    - kind: stats
      items[3]{label,value}:
        時間,18 分
        電池,72%
        ごみ,ふつう
    - kind: buttons
      items[2]{label,tone,mark}:
        一時停止,accent,
        充電台へ戻す,neutral,
~~~

---

**🌏 世界時計**
針の時計を4つ横に並べ、同じ瞬間の4か国の時刻と日付のずれを見比べる

~~~toon
ui-mock:
  title: 世界時計
  chrome: tv
  theme: dark
  parts[2]:
    - kind: columns
      items[4]:
        - title: 日本
          parts[3]:
            - kind: image
              lines[10]:
                - [4]: 4.2,7.27,4.7,8.14
                - [4]: 7.27,4.2,8.14,4.7
                - [4]: 7.27,-4.2,8.14,-4.7
                - [4]: 4.2,-7.27,4.7,-8.14
                - [4]: -4.2,-7.27,-4.7,-8.14
                - [4]: -7.27,-4.2,-8.14,-4.7
                - [4]: -7.27,4.2,-8.14,4.7
                - [4]: -4.2,7.27,-4.7,8.14
                - [4]: 0,0,-3.21,-3.83
                - [4]: 0,0,6.41,-3.7
              dots[2]:
                - [3]: 0,0,10
                - [3]: 0,0,0.5
              labels[4]{x,y,text}:
                0,8,"12"
                8,0,"3"
                0,-8,"6"
                -8,0,"9"
            - kind: text
              text: "19:20"
              look: heading
            - kind: text
              text: 月曜 · 基準
              look: muted
        - title: インド
          parts[3]:
            - kind: image
              lines[10]:
                - [4]: 4.2,7.27,4.7,8.14
                - [4]: 7.27,4.2,8.14,4.7
                - [4]: 7.27,-4.2,8.14,-4.7
                - [4]: 4.2,-7.27,4.7,-8.14
                - [4]: -4.2,-7.27,-4.7,-8.14
                - [4]: -7.27,-4.2,-8.14,-4.7
                - [4]: -7.27,4.2,-8.14,4.7
                - [4]: -4.2,7.27,-4.7,8.14
                - [4]: 0,0,4.53,-2.11
                - [4]: 0,0,-6.41,3.7
              dots[2]:
                - [3]: 0,0,10
                - [3]: 0,0,0.5
              labels[4]{x,y,text}:
                0,8,"12"
                8,0,"3"
                0,-8,"6"
                -8,0,"9"
            - kind: text
              text: "15:50"
              look: heading
            - kind: text
              text: 月曜 · －3時間半
              look: muted
        - title: イギリス
          parts[3]:
            - kind: image
              lines[10]:
                - [4]: 4.2,7.27,4.7,8.14
                - [4]: 7.27,4.2,8.14,4.7
                - [4]: 7.27,-4.2,8.14,-4.7
                - [4]: 4.2,-7.27,4.7,-8.14
                - [4]: -4.2,-7.27,-4.7,-8.14
                - [4]: -7.27,-4.2,-8.14,-4.7
                - [4]: -7.27,4.2,-8.14,4.7
                - [4]: -4.2,7.27,-4.7,8.14
                - [4]: 0,0,-3.83,3.21
                - [4]: 0,0,6.41,-3.7
              dots[2]:
                - [3]: 0,0,10
                - [3]: 0,0,0.5
              labels[4]{x,y,text}:
                0,8,"12"
                8,0,"3"
                0,-8,"6"
                -8,0,"9"
            - kind: text
              text: "10:20"
              look: heading
            - kind: text
              text: 月曜 · －9時間
              look: muted
        - title: アメリカ東部
          parts[3]:
            - kind: image
              lines[10]:
                - [4]: 4.2,7.27,4.7,8.14
                - [4]: 7.27,4.2,8.14,4.7
                - [4]: 7.27,-4.2,8.14,-4.7
                - [4]: 4.2,-7.27,4.7,-8.14
                - [4]: -4.2,-7.27,-4.7,-8.14
                - [4]: -7.27,-4.2,-8.14,-4.7
                - [4]: -7.27,4.2,-8.14,4.7
                - [4]: -4.2,7.27,-4.7,8.14
                - [4]: 0,0,1.71,-4.7
                - [4]: 0,0,6.41,-3.7
              dots[2]:
                - [3]: 0,0,10
                - [3]: 0,0,0.5
              labels[4]{x,y,text}:
                0,8,"12"
                8,0,"3"
                0,-8,"6"
                -8,0,"9"
            - kind: text
              text: "05:20"
              look: heading
            - kind: text
              text: 月曜 · －14時間
              look: muted
    - kind: text
      text: 12月28日 · 冬時間
      look: muted
~~~

---

**⌚ 腕時計の文字盤**

針の文字盤、日付・天気・歩数の小さな印、活動の3本の棒、次の予定

~~~toon
ui-mock:
  title: 腕時計の文字盤
  chrome: watch
  theme: dark
  parts[6]:
    - kind: image
      broken: false
      lines[10]:
        - [4]: 4.2,7.27,4.7,8.14
        - [4]: 7.27,4.2,8.14,4.7
        - [4]: 7.27,-4.2,8.14,-4.7
        - [4]: 4.2,-7.27,4.7,-8.14
        - [4]: -4.2,-7.27,-4.7,-8.14
        - [4]: -7.27,-4.2,-8.14,-4.7
        - [4]: -7.27,4.2,-8.14,4.7
        - [4]: -4.2,7.27,-4.7,8.14
        - [4]: 0,0,-4.76,-1.55
        - [4]: 0,0,4.35,-5.99
      dots[2]:
        - [3]: 0,0,10
        - [3]: 0,0,0.5
      labels[4]{x,y,text}:
        0,8,"12"
        8,0,"3"
        0,-8,"6"
        -8,0,"9"
    - kind: chip
      text: 月 28
      on: false
    - kind: chip
      text: ☀ 6℃
      on: false
    - kind: chip
      text: 👟 2418
      on: false
    - kind: bars
      items[3]{label,note,from,value,tone}:
        🔥 ムーブ,410kcal,0,82,danger
        🏃 運動,18分,0,60,success
        🧍 立つ,9時間,0,75,info
    - kind: text
      text: "9:00 朝会 · あと 36 分"
      look: muted
~~~

---

**🛗 エレベーター**
左に階数の丸ボタン、右に現在の階と階の案内。かごの中の操作盤

~~~toon
ui-mock:
  title: エレベーター
  chrome: panel
  window_title: 1号機
  parts[2]:
    - kind: columns
      items[2]:
        - parts[2]:
            - kind: cells
              look: keys
              rows[5]:
                - [2]: 8,9
                - [2]: 6,7
                - [2]: 4,5
                - [2]: 2,3
                - [2]: B1,1
              chosen[2]: 5,7
              off[1]: 9
            - kind: cells
              look: keys
              rows[2]:
                - [2]: ◀｜▶ 開,▶｜◀ 閉
                - [2]: 🔔 非常呼,延長
              tones[1]{cell,tone}:
                🔔 非常呼,danger
        - wide: true
          parts[3]:
            - kind: text
              text: ▲ 3
              look: display
            - kind: pairs
              items[6]{label,value,look}:
                "9",関係者のみ,muted
                7 · 8,事務所,
                5 · 6,会議室,
                3 · 4,図書コーナー,
                1 · 2,受付 · 売店,
                B1,駐車場,
            - kind: toast
              icon: 🔊
              tone: info
              text: 上へまいります。次は 5 階です
    - kind: text
      text: 定員 11 名 · 積載 750 kg
      look: muted
~~~

---

**🥤 飲み物の自動販売機**
商品の窓を2段に並べ、上がつめたい、下があたたかい。投入した金額を下に大きく

~~~toon
ui-mock:
  title: 飲み物の自動販売機
  chrome: panel
  window_title: お飲みもの（見本）
  parts[9]:
    - kind: divider
      text: つめた〜い
    - kind: gallery
      columns: 4
      items[4]{title,note,art,tone}:
        緑茶,150 円,🍵,info
        水,120 円,💧,info
        麦茶,売り切れ,🌾,neutral
        炭酸水,140 円,🫧,info
    - kind: divider
      text: あたたか〜い
    - kind: gallery
      columns: 4
      items[4]{title,note,art,tone}:
        コーヒー,130 円,☕,danger
        ココア,140 円,🍫,danger
        スープ,150 円,🌽,danger
        おしるこ,売り切れ,🫘,neutral
    - kind: text
      text: 入れたお金
      look: muted
    - kind: text
      text: 200 円
      look: display
    - kind: pairs
      items[2]{label,value,look}:
        えらんだもの,緑茶 150 円,
        おつり,50 円,total
    - kind: chip
      text: 硬貨 · 千円札
    - kind: chip
      text: ↩ 返却レバー
~~~

---

**🏧 ATMの取引選択（見本）**
画面の左右に取引の大きなキー、まん中に案内。詐欺への注意を下の帯に

~~~toon
ui-mock:
  title: ATMの取引選択（見本）
  chrome: panel
  window_title: 見本のATM
  parts[4]:
    - kind: columns
      items[3]:
        - parts[1]:
            - kind: cells
              look: keys
              rows[4]:
                - [1]: お引き出し
                - [1]: お預け入れ
                - [1]: お振り込み
                - [1]: 残高照会
        - wide: true
          parts[4]:
            - kind: text
              text: いらっしゃいませ
              look: heading
            - kind: image
              art: 💴
            - kind: text
              text: ご希望のお取引を押してください
            - kind: text
              text: お取扱時間 8:00〜21:00
              look: muted
        - parts[1]:
            - kind: cells
              look: keys
              rows[4]:
                - [1]: 通帳記入
                - [1]: 定期預金
                - [1]: 暗証番号変更
                - [1]: English
    - kind: toast
      icon: ⚠
      tone: danger
      text: 電話をしながらの操作はおやめください。還付金の手続きは ATM ではできません
    - kind: chip
      text: 使える紙幣：一万円 · 五千円 · 千円
    - kind: text
      text: 見本の画面です。お金は動きません
      look: muted
~~~

---

**🧳 コインロッカー**
扉の並びをそのままます目にし、空き・使用中・選んだ番号を一目で見せる

~~~toon
ui-mock:
  title: コインロッカー
  chrome: panel
  window_title: みなと駅 東口（見本）
  theme: dark
  parts[5]:
    - kind: stepper
      items[4]: 扉を選ぶ,荷物を入れる,支払い,控えを取る
      selected: 1
    - kind: cells
      look: grid
      header: true
      rows[6]:
        - [6]: 大きさ,A列,B列,C列,D列,E列
        - [6]: 小,1,2,3,4,5
        - [6]: 小,6,7,8,9,10
        - [6]: 中,11,12,13,14,15
        - [6]: 中,16,17,18,19,20
        - [6]: 大,21,22,23,24,25
      chosen[1]: 13
      off[14]: "1","3","4","7","8","10","12","15","16","19","21","22","23","25"
      tones[11]{cell,tone}:
        "13",accent
        "2",success
        "5",success
        "6",success
        "9",success
        "11",success
        "14",success
        "17",success
        "18",success
        "20",success
        "24",success
    - kind: stats
      items[3]{label,value}:
        小 400 円,空き 4
        中 600 円,空き 6
        大 800 円,空き 1
    - kind: pairs
      items[2]{label,value,look}:
        13番 · 中 · 1日,600 円,
        お支払い,600 円,total
    - kind: text
      text: 夜 0 時をすぎると 1 日分が加わります。生き物は入れられません
      look: muted
~~~

---

**⛽ 給油機**
金額・量・単価の3つの表示と油の種類、給油前の確かめを縦に置いたセルフの機械

~~~toon
ui-mock:
  title: 給油機
  chrome: panel
  window_title: セルフ 3番（見本）
  parts[7]:
    - kind: text
      text: 4,788 円
      look: display
    - kind: pairs
      items[2]{label,value,look}:
        給油量,28.50 L,
        単価,168 円 / L,
    - kind: cells
      look: grid
      header: true
      rows[2]:
        - [3]: レギュラー,ハイオク,軽油
        - [3]: 168円,179円,147円
      chosen[1]: 168円
      tones[6]{cell,tone}:
        レギュラー,danger
        168円,danger
        ハイオク,warning
        179円,warning
        軽油,success
        147円,success
    - kind: checklist
      items[3]{text,checked}:
        エンジンを止めた,true
        静電気除去シートにさわった,true
        給油口のふたを閉めた,false
    - kind: radio
      items[3]: 満タン,金額で決める,量で決める
      selected: 1
    - kind: toast
      icon: 🔥
      tone: danger
      text: 給油中 · 火気厳禁
    - kind: buttons
      items[2]{label,tone,mark}:
        店員を呼ぶ,neutral,
        レシート,accent,
~~~

---

**🚗 車のメーター**
左右に針の計器、まん中に速度の数字とギア。横長の運転席の表示

~~~toon
ui-mock:
  title: 車のメーター
  chrome: tv
  theme: dark
  parts[4]:
    - kind: chip
      text: ← 左折
    - kind: chip
      text: 💡 ライト
    - kind: chip
      text: 外 3 ℃ ❄
    - kind: columns
      items[3]:
        - title: 速度
          parts[2]:
            - kind: image
              lines[12]:
                - [32]: -7.07,-7.07,-8.91,-4.54,-9.88,-1.56,-9.88,1.56,-8.91,4.54,-7.07,7.07,-4.54,8.91,-1.56,9.88,1.56,9.88,4.54,8.91,7.07,7.07,8.91,4.54,9.88,1.56,9.88,-1.56,8.91,-4.54,7.07,-7.07
                - [4]: -5.87,-5.87,-6.79,-6.79
                - [4]: -8.02,-2.15,-9.27,-2.48
                - [4]: -8.02,2.15,-9.27,2.48
                - [4]: -5.87,5.87,-6.79,6.79
                - [4]: -2.15,8.02,-2.48,9.27
                - [4]: 2.15,8.02,2.48,9.27
                - [4]: 5.87,5.87,6.79,6.79
                - [4]: 8.02,2.15,9.27,2.48
                - [4]: 8.02,-2.15,9.27,-2.48
                - [4]: 5.87,-5.87,6.79,-6.79
                - [4]: 0,0,-6.59,3.36
              dots[1]:
                - [3]: 0,0,1
              labels[10]{x,y,text}:
                -8.63,-8.63,"0"
                -11.78,-3.16,"20"
                -11.78,3.16,"40"
                -8.63,8.63,"60"
                -3.16,11.78,"80"
                3.16,11.78,"100"
                9.53,8.63,"120"
                12.68,3.16,"140"
                12.68,-3.16,"160"
                8.63,-8.63,"180"
            - kind: text
              text: km/h
              look: muted
        - parts[5]:
            - kind: text
              text: 48 km/h
              look: display
            - kind: cells
              rows[1]:
                - [4]: P,R,N,D
              chosen[1]: D
            - kind: progress
              text: ⛽ 燃料
              value: 62
            - kind: pairs
              items[3]{label,value,look}:
                走れる距離,約 390 km,
                区間 A,126.4 km,
                総距離,"24,180 km",muted
            - kind: text
              text: 平均 15.2 km/L
              look: muted
        - title: 回転
          parts[2]:
            - kind: image
              lines[11]:
                - [32]: -7.07,-7.07,-8.91,-4.54,-9.88,-1.56,-9.88,1.56,-8.91,4.54,-7.07,7.07,-4.54,8.91,-1.56,9.88,1.56,9.88,4.54,8.91,7.07,7.07,8.91,4.54,9.88,1.56,9.88,-1.56,8.91,-4.54,7.07,-7.07
                - [4]: -5.87,-5.87,-6.79,-6.79
                - [4]: -8.14,-1.62,-9.42,-1.87
                - [4]: -7.67,3.18,-8.87,3.67
                - [4]: -4.61,6.9,-5.33,7.98
                - [4]: 0,8.3,0,9.6
                - [4]: 4.61,6.9,5.33,7.98
                - [4]: 7.67,3.18,8.87,3.67
                - [4]: 8.14,-1.62,9.42,-1.87
                - [4]: 5.87,-5.87,6.79,-6.79
                - [4]: 0,0,-7.31,1.16
              dots[1]:
                - [3]: 0,0,1
              labels[9]{x,y,text}:
                -8.49,-8.49,"0"
                -11.77,-2.34,"1"
                -11.09,4.59,"2"
                -6.67,9.98,"3"
                0,12,"4"
                6.67,9.98,"5"
                11.09,4.59,"6"
                11.77,-2.34,"7"
                8.49,-8.49,"8"
            - kind: text
              text: ×1000 回転 / 分
              look: muted
~~~

---

**📷 デジタルカメラの撮影画面**
三分割の線と顔の枠を重ねた構図が主役。露出の目盛りと設定値を下に1列

~~~toon
ui-mock:
  title: デジタルカメラの撮影画面
  chrome: window
  window_title: ファインダー
  theme: dark
  parts[8]:
    - kind: chip
      text: M
    - kind: chip
      text: 顔を追う AF
    - kind: chip
      text: RAW＋JPG
    - kind: chip
      text: 🔋 84%
    - kind: image
      lines[12]:
        - [10]: 0,0,36,0,36,24,0,24,0,0
        - [4]: 12,0,12,24
        - [4]: 24,0,24,24
        - [4]: 0,8,36,8
        - [4]: 0,16,36,16
        - [10]: 0,9,5,14,9,11,15,18,20,12
        - [6]: 28,10,33,13,36,11
        - [12]: 21,0,21,5,22.5,7.5,25.5,7.5,27,5,27,0
        - [6]: 20,13,20,15,22,15
        - [6]: 26,15,28,15,28,13
        - [6]: 28,8.5,28,6.5,26,6.5
        - [6]: 22,6.5,20,6.5,20,8.5
      dots[1]:
        - [3]: 31,20,1.6
      faces[1]:
        - [3]: 24,10.6,2.6
      text: 山と人。顔は右の三分割線の上
    - kind: canvas
      lines[2]: "-3..2..1..0..1..2..3+","           ^"
      text: 露出 ＋1/3 段
    - kind: stats
      items[4]{label,value}:
        速さ,1/250
        絞り,F4.0
        ISO,"400"
        残り,812 枚
    - kind: slider
      text: ズーム 24〜120 mm（いま 72 mm）
      value: 50
~~~

---

**🎥 監視カメラの4画面**
2×2 の線画の映像。1台は信号が切れて、下の経過にその時刻が残る

~~~toon
ui-mock:
  title: 監視カメラの4画面
  chrome: window
  window_title: 監視カメラ（見本） 21:04
  theme: dark
  parts[4]:
    - kind: columns
      items[2]:
        - title: 1 入口
          parts[2]:
            - kind: image
              lines[6]:
                - [10]: 0,0,40,0,40,24,0,24,0,0
                - [8]: 8,0,8,19,24,19,24,0
                - [4]: 16,0,16,19
                - [6]: 31,9,31,4,29,0
                - [4]: 31,4,33,0
                - [6]: 28,6,31,8,34,6
              dots[3]:
                - [3]: 31,11,2
                - [3]: 14,9,0.6
                - [3]: 18,9,0.6
            - kind: text
              text: ● 録画中 · 動きあり
              look: muted
        - title: 2 駐車場
          parts[2]:
            - kind: image
              lines[7]:
                - [10]: 0,0,40,0,40,24,0,24,0,0
                - [4]: 4,0,10,16
                - [4]: 14,0,17,16
                - [4]: 24,0,24,16
                - [4]: 34,0,31,16
                - [4]: 10,16,31,16
                - [18]: 15.5,3,15.5,6.5,17,7,18.2,10,21.4,10,22.6,7,23.4,6.5,23.4,3,15.5,3
              dots[2]:
                - [3]: 17.4,2.8,1
                - [3]: 21.5,2.8,1
            - kind: text
              text: ● 録画中
              look: muted
    - kind: columns
      items[2]:
        - title: 3 通路
          parts[2]:
            - kind: image
              lines[7]:
                - [10]: 0,0,40,0,40,24,0,24,0,0
                - [8]: 0,0,15,9,15,16,0,24
                - [8]: 40,0,25,9,25,16,40,24
                - [4]: 15,9,25,9
                - [4]: 15,16,25,16
                - [8]: 5,3,5,17,9,16,9,5.4
                - [8]: 35,3,35,17,31,16,31,5.4
            - kind: text
              text: ● 録画中
              look: muted
        - title: 4 倉庫
          parts[2]:
            - kind: image
              broken: true
            - kind: text
              text: 映像なし
              look: muted
    - kind: timeline
      items[3]{time,text,note,state}:
        "20:47",駐車場に車が 1 台入る,カメラ 2,done
        "21:02",倉庫の映像が切れる,カメラ 4 · 配線を確認,now
        "21:04",入口に人,カメラ 1,done
    - kind: progress
      text: 保存先 2 TB のうち 1.5 TB · 古い順に上書き
      value: 75
~~~

---

**🍅 ポモドーロタイマー**

残り時間、何回目か、集中と休憩の切り替え、今日やること

~~~toon
ui-mock:
  title: ポモドーロタイマー
  chrome: plain
  parts[6]:
    - kind: text
      text: "18:24"
      look: heading
    - kind: progress
      text: 集中 3 回目 / 4
      value: 26
    - kind: tabs
      look: segments
      items[3]: 集中 25 分,小休憩 5 分,長休憩 15 分
      selected: 1
    - kind: checklist
      items[3]{text,checked}:
        メールの返信,true
        企画書の下書き,false
        経費の申請,false
    - kind: buttons
      items[3]{label,tone,mark}:
        一時停止,neutral,""
        スキップ,neutral,""
        リセット,danger,""
    - kind: stats
      items[2]{label,value}:
        今日の集中,1 時間 15 分
        連続,6 日
~~~
---
**⚡ EV充電スタンド**

コネクタの選択、充電の量、出力、経過時間

~~~toon
ui-mock:
  title: EV充電スタンド
  chrome: panel
  window_title: ⚡ 充電器 3 番（見本）
  theme: dark
  parts[8]:
    - kind: radio
      selected: 1
      items[2]: 急速 50kW,普通 6kW
    - kind: text
      text: 64%
      look: display
    - kind: progress
      text: 充電中
      value: 64
    - kind: stats
      items[4]{label,value}:
        出力,48 kW
        経過,18分
        充電量,14.2 kWh
        料金,781円
    - kind: image
      lines[2]:
        - [6]: 0,60,0,0,180,0
        - [12]: 0,5,12,40,30,50,120,50,150,49,180,48
      dots[1]:
        - [3]: 180,48,3
      labels[4]{x,y,text}:
        6,-8,0分
        90,-8,9分
        172,-8,18分
        160,38,48 kW
      text: 出力の推移（kW）
    - kind: slider
      text: ここまで充電する
      value: 80
    - kind: toast
      icon: ⏳
      tone: info
      text: 80% まで あと約9分
    - kind: buttons
      items[1]{label,tone,mark}:
        ■ 充電を止める,danger,cursor
~~~
---
**👆 EV充電スタンド**

動くところ: タブで切り替える

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: ⚡ EV充電スタンド
    blocks[3]:
      - type: tabs
        look: segments
        tabs[2]:
          - label: ⚡ 急速 50kW
            blocks[2]:
              - type: progress
                shape: ring
                label: 充電中
                value: 64
                maximum: 100
              - type: stats
                items[4]:
                  - [2]: 出力,48 kW
                  - [2]: 経過,18分
                  - [2]: 充電量,14.2 kWh
                  - [2]: 料金,781円
          - label: 🔌 普通 6kW
            blocks[1]:
              - type: notice
                tone: info
                title: 空いています
                text: コネクターを差すと始まります。
      - type: output
        text: "50┤  ╭──────────╮\n40┤ ╭╯          ╰──╮\n30┤╭╯              ╰──●\n  └┬─────┬─────┬─────┬──\n   0     6     12    18 分"
      - type: notice
        tone: info
        title: もうすぐ
        text: 80% まで あと約9分です。
~~~
---
**🏧 ATMの引き出し**

取引の段、金額の欄、画面の上の数字のボタン

~~~toon
ui-mock:
  title: ATMの引き出し
  chrome: panel
  window_title: みかん銀行 ATM（見本）
  theme: light
  parts[8]:
    - kind: stepper
      selected: 3
      items[4]: カード,暗証番号,金額,受け取り
    - kind: text
      text: お引き出しの金額を入力してください
      look: heading
    - kind: text
      text: "30,000 円"
      look: display
    - kind: text
      text: 1回 50万円まで・手数料 0円
      look: muted
    - kind: cells
      look: keys
      rows[4]:
        - [4]: 7,8,9,万
        - [4]: 4,5,6,千
        - [4]: 1,2,3,円
        - [4]: 0,00,訂正,確認
      chosen[1]: 確認
      tones[2]{cell,tone}:
        訂正,warning
        確認,success
    - kind: chip
      text: 1万円
    - kind: chip
      text: 3万円
    - kind: buttons
      items[2]{label,tone,mark}:
        とりけし,danger,
        確認,success,cursor
~~~
---
**👆 ATMの引き出し**

動くところ: 選ぶと数と合計が変わる・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 🏧 ATMの引き出し
    blocks[3]:
      - type: stepper
        label: お引き出しの流れ
        current: 3
        steps[4]{label,note}:
          カード,済み
          暗証番号,済み
          金額,お札の枚数で決める
          受け取り,
      - type: tally
        label: 💴 引き出す金額
        unit: 円
        note: 銀行も口座も架空の見本です。お金は動きません
        items[2]{icon,text,note,value,most,count}:
          💴,1万円札,9枚まで,10000,9,3
          💵,千円札,9枚まで,1000,9,
      - type: notice
        tone: info
        title: 手数料
        text: この時間の手数料は 0円です。
~~~
---
**📷 カメラの撮影画面**

構図の升目とピントの枠、倍率のチップ、モードの切り替え、シャッターの行

~~~toon
ui-mock:
  title: カメラの撮影画面
  chrome: phone
  theme: dark
  parts[8]:
    - kind: appbar
      leading: ⚡
      title: 写真
      actions[3]: ◐,⏱,⚙
    - kind: image
      lines[7]:
        - [10]: 0,0,120,0,120,90,0,90,0,0
        - [4]: 40,0,40,90
        - [4]: 80,0,80,90
        - [4]: 0,30,120,30
        - [4]: 0,60,120,60
        - [10]: 48,34,72,34,72,56,48,56,48,34
        - [12]: 0,18,22,26,40,16,66,24,92,14,120,22
      labels[2]{x,y,text}:
        60,45,🌷
        60,76,☁
      text: 3分割の構図ガイドとピント枠
    - kind: chip
      text: "0.5"
    - kind: chip
      text: 1x ●
    - kind: chip
      text: "3"
    - kind: tabs
      look: segments
      selected: 2
      items[4]: 動画,写真,ポートレート,パノラマ
    - kind: buttons
      items[3]{label,tone,mark}:
        🖼,neutral,
        ◉ 撮影,accent,cursor
        ⟲,neutral,
    - kind: slider
      text: 明るさ補正
      value: 55
~~~
---
**🗣 音声アシスタント**

聞き取った言葉、波形、答えのカード、続けて頼めること

~~~toon
ui-mock:
  title: 音声アシスタント
  chrome: phone
  theme: dark
  parts[8]:
    - kind: statusbar
      time: "7:02"
      icons[3]: 📶,🛜,🔋
    - kind: text
      text: 聞き取り中…
      look: muted
    - kind: bubble
      text: 明日の朝7時に起こして
      side: right
    - kind: canvas
      tone: accent
      lines[3]:
        - "   ▂▄▆█▆▄▂ ▁▃▅▇▅▃▁ ▂▄▆█▆▄▂ ▁▃▅▃▁   "
        - "──────────────── 🎙 ────────────────"
        - "   ▔▀▀█▀▀▔ ▔▔▀▀▀▔▔ ▔▀▀█▀▀▔ ▔▔▀▔▔   "
    - kind: card
      title: ⏰ 7:00 にアラームをセットしました
      text: 明日（火）・1回だけ
      action: 変更
      tone: success
    - kind: chip
      text: 6時半にして
    - kind: chip
      text: 明日の天気は？
    - kind: buttons
      items[3]{label,tone,mark}:
        ⌨,neutral,
        🎙,accent,cursor
        ✕,neutral,
~~~
---
**🔒 ロック画面**

大きな時計、重なった通知、数字のボタン

~~~toon
ui-mock:
  title: ロック画面
  chrome: phone
  theme: dark
  parts[8]:
    - kind: statusbar
      time: "7:42"
      icons[3]: 📶,🛜,🔋
    - kind: text
      text: "7:42"
      look: display
    - kind: text
      text: 12月28日 月曜日 ☁ 6℃
      look: muted
    - kind: toast
      icon: ✉
      tone: info
      text: メール 2件の新着
    - kind: toast
      icon: 📅
      tone: neutral
      text: "10:00 定例の打ち合わせ"
    - kind: text
      text: パスコードを入力　● ● ○ ○ ○ ○
      look: muted
    - kind: cells
      look: keys
      rows[4]:
        - [3]: 1,2,3
        - [3]: 4,5,6
        - [3]: 7,8,9
        - [3]: 緊急,0,⌫
      tones[1]{cell,tone}:
        緊急,danger
    - kind: buttons
      items[2]{label,tone,mark}:
        🔦,neutral,
        📷,neutral,
~~~
---
**📱 ホーム画面のアプリ一覧**

アプリのアイコンの升目、検索、下の常設の行

~~~toon
ui-mock:
  title: ホーム画面のアプリ一覧
  chrome: phone
  theme: light
  parts[5]:
    - kind: statusbar
      time: "9:05"
      icons[3]: 📶,🛜,🔋
    - kind: gallery
      columns: 4
      items[8]{title,note,art,tone}:
        メール,"3",✉,info
        予定,,📅,neutral
        写真,,🖼,neutral
        地図,,🗺,success
        メモ,,📝,warning
        時計,,⏰,neutral
        天気,,⛅,info
        設定,"1",⚙,neutral
    - kind: input
      leading: 🔍
      text: 検索
      trailing: 🎙
    - kind: divider
      text: "● ○ ○"
    - kind: nav
      items[4]{label,icon}:
        ,📞
        ,💬
        ,🌐
        ,🎵
~~~
---
**👆 ホーム画面のアプリ一覧**

動くところ: 札で絞り込む

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 📱 ホーム画面のアプリ一覧
    blocks[2]:
      - type: filter
        label: フォルダ
        one: true
        tags[3]: 💬 連絡,🧰 道具,🎨 楽しむ
        items[8]{icon,text,tags}:
          ✉,メール,💬 連絡
          📞,電話,💬 連絡
          📅,予定,🧰 道具
          📝,メモ,🧰 道具
          ⏰,時計,🧰 道具
          ⚙,設定,🧰 道具
          🖼,写真,🎨 楽しむ
          🎵,音楽,🎨 楽しむ
      - type: badges
        items[2]:
          - text: メール 3
            status: fail
          - 設定 1
~~~
---
**🔢 電卓**

途中の式を小さく、答えを大きく。モードの切り替えと、色で役目を分けた4列5段のキー、下に履歴

~~~toon
ui-mock:
  title: 電卓
  chrome: phone
  theme: dark
  parts[5]:
    - kind: tabs
      look: segments
      items[3]: 標準,関数,換算
      selected: 1
    - kind: text
      text: 1280 × 1.1 =
      look: muted
    - kind: text
      text: "1,408"
      look: display
    - kind: cells
      rows[5]:
        - [4]: AC,±,%,÷
        - [4]: "7","8","9",×
        - [4]: "4","5","6",−
        - [4]: "1","2","3",＋
        - [4]: "0","00",.,＝
      header: false
      chosen[1]: ＝
      off: []
      tones[6]{cell,tone}:
        AC,danger
        ÷,warning
        ×,warning
        −,warning
        ＋,warning
        ＝,accent
      look: keys
    - kind: chip
      text: 🕘 履歴 3件
      on: false
~~~
---
**⏰ 時計とアラーム**

時刻ごとのアラームの切り替え、次に鳴るまでの時間、動いているタイマー、下に時計の機能

~~~toon
ui-mock:
  title: 時計とアラーム
  chrome: phone
  theme: dark
  parts[10]:
    - kind: statusbar
      time: "22:40"
      icons[3]: 📶,🛜,🔋
    - kind: appbar
      title: アラーム
      actions[2]: ＋,⋯
    - kind: toggle
      text: "6:30 平日"
      on: true
    - kind: toggle
      text: "7:15 ごみの日（火・金）"
      on: true
    - kind: toggle
      text: "9:00 休日"
      on: false
    - kind: toast
      text: 次のアラームまで 10時間48分
      icon: ⏰
      tone: info
    - kind: text
      text: "03:12"
      look: display
    - kind: progress
      text: ⏳ タイマー（5分のうち残り 64%）
      value: 64
    - kind: buttons
      items[2]{label,tone,mark}:
        ⏸ 一時停止,accent,cursor
        ✕ 取消,neutral,""
    - kind: nav
      items[4]{label,icon}:
        アラーム,⏰
        世界時計,🌐
        タイマー,⏳
        計測,⏱
      selected: 1
~~~
---
**👆 時計とアラーム**

動くところ: タブで切り替える・スイッチで出し分ける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: ⏰ 時計とアラーム
    blocks[1]:
      - type: tabs
        tabs[4]:
          - label: ⏰ アラーム
            blocks[3]:
              - type: switch
                label: "6:30 平日"
                blocks[1]{type,text}:
                  text,🔔 月〜金に鳴ります
                off[1]{type,text,muted}:
                  text,鳴りません,true
              - type: switch
                label: "7:15 ごみの日"
                blocks[1]{type,text}:
                  text,🔔 火・金に鳴ります
                off[1]{type,text,muted}:
                  text,鳴りません,true
              - type: notice
                tone: info
                title: 次のアラーム
                text: あと 10時間48分
          - label: 🌐 世界時計
            blocks[1]:
              - type: table
                caption: いまの時刻
                headers[3]: 都市,時刻,時差
                rows[3]:
                  - [3]: みかん市,"20:42",今日
                  - [3]: 北の港町,"11:42",−9時間
                  - [3]: 西の岬,"06:42",−14時間
          - label: ⏳ タイマー
            blocks[2]:
              - type: progress
                shape: ring
                label: 残り 03:12
                value: 64
                maximum: 100
              - type: badges
                items[3]:
                  - 1分
                  - 3分
                  - 5分
          - label: ⏱ 計測
            blocks[1]:
              - type: table
                caption: ラップ
                headers[2]: 周,時間
                rows[3]:
                  - [2]: 1周め,"01:12.4"
                  - [2]: 2周め,"01:09.8"
                  - [2]: 3周め,"01:15.1"
~~~
---
**🛍 アプリストアの詳細**

アイコン、入手のボタン、評価のタイル、画面の写真、たためる詳細

~~~toon
ui-mock:
  title: アプリストアの詳細
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ‹
      title: アプリ
      actions[1]: ⇪
    - kind: card
      title: 🍊 みかんメモ
      text: さっと書ける、かんたんメモ帳
      note: 仕事効率化 ・ アプリ内課金なし
      action: 入手
      tone: accent
    - kind: stats
      items[3]{label,value}:
        評価,"4.6"
        年齢,4+
        サイズ,24MB
    - kind: columns
      items[2]:
        - parts[3]:
            - kind: text
              text: "4.6"
              look: display
            - kind: rating
              value: 5
            - kind: text
              text: "1,280件の評価"
              look: muted
        - wide: true
          parts[1]:
            - kind: bars
              items[5]{label,value,note,tone}:
                ★5,72,922件,success
                ★4,19,243件,success
                ★3,5,64件,warning
                ★2,2,26件,danger
                ★1,2,25件,danger
    - kind: gallery
      columns: 3
      items[3]{title,note,art,tone}:
        一覧,,☰,neutral
        編集,,✎,neutral
        検索,,🔍,neutral
    - kind: accordion
      items[3]{text,open}:
        新機能 2.4,true
        プライバシー,false
        情報,false
    - kind: nav
      selected: 3
      items[4]{label,icon}:
        今日,☀
        ゲーム,🎮
        アプリ,▦
        検索,🔍
~~~
---
**👆 アプリストアの詳細**

動くところ: タブで切り替える・開け閉めする・横に送る

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🛍️ アプリストアの詳細
    blocks[6]:
      - type: card
        title: 🍊 みかんメモ
        text: さっと書ける、かんたんメモ帳
        note: 仕事効率化 ・ アプリ内課金なし
        action: 入手
        href: "#"
      - type: stats
        items[3]:
          - [2]: 評価,"4.6"
          - [2]: 年齢,4+
          - [2]: サイズ,24MB
      - type: tabs
        look: segments
        tabs[2]:
          - label: ★ 星ごとの件数
            blocks[5]{type,shape,label,value,maximum}:
              progress,bar,★5,922,1280
              progress,bar,★4,243,1280
              progress,bar,★3,64,1280
              progress,bar,★2,26,1280
              progress,bar,★1,25,1280
          - label: 🔎 項目ごと
            blocks[1]:
              - type: rating
                items[3]{label,value,note}:
                  使いやすさ,4.5,""
                  見た目,5,""
                  安定性,4,1280件
      - type: gallery
        label: 画面の写真
        items[3]{art,title,note}:
          ☰,一覧,メモが並ぶ
          ✎,編集,書いてすぐ保存
          🔍,検索,言葉で探す
      - type: accordion
        items[3]{text,note,open}:
          新機能 2.4,フォルダの色分けと、検索の速さを直しました。,true
          プライバシー,集めるデータはありません。,
          情報,提供元 みかん工房 ・ 24MB ・ 日本語,
      - type: text
        text: 評価も件数も架空の見本です
        muted: true
~~~
---
**📺 テレビのホーム**

大きなおすすめ、作品のタイルの列、入力の切り替え

~~~toon
ui-mock:
  title: テレビのホーム
  chrome: tv
  theme: dark
  parts[6]:
    - kind: tabs
      selected: 1
      items[5]: ホーム,映画,番組,アプリ,入力切替
    - kind: card
      title: 🎬 今夜のおすすめ「海辺の灯台」
      text: ドラマ ・ 全8話 ・ 字幕
      note: 続きから 第3話 12:40
      action: ▶ 再生
      tone: accent
    - kind: divider
      text: 続きを見る
    - kind: gallery
      columns: 4
      items[4]{title,note,art,tone}:
        海辺の灯台,第3話,🌊,accent
        森の食堂,第1話,🍲,neutral
        星空さんぽ,45分,✨,neutral
        ねこ日和,第7話,🐈,neutral
    - kind: gallery
      columns: 4
      items[4]{title,note,art,tone}:
        動画,,▶,info
        音楽,,♪,success
        写真,,🖼,neutral
        設定,,⚙,neutral
    - kind: text
      text: ◀ ▶ で選ぶ ・ 決定で開く ・ 戻るで閉じる
      look: muted
~~~
---
**👆 テレビのホーム**

動くところ: タブで切り替える・横に送る

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 📺 テレビのホーム
    blocks[1]:
      - type: tabs
        tabs[4]:
          - label: ⌂ ホーム
            blocks[2]:
              - type: card
                title: 🎬 今夜のおすすめ「海辺の灯台」
                text: ドラマ ・ 全8話 ・ 字幕
                note: 続きから 第3話 12:40
                action: ▶ 再生
                href: "#"
              - type: gallery
                label: 続きを見る
                items[4]{art,title,note}:
                  🌊,海辺の灯台,第3話
                  🍲,森の食堂,第1話
                  ✨,星空さんぽ,45分
                  🐈,ねこ日和,第7話
          - label: 🎬 映画
            blocks[1]:
              - type: gallery
                label: 新着の映画
                items[3]{art,title,note}:
                  🚂,夜行列車の約束,112分
                  🏔,雪山のパン屋,98分
                  🎈,風船の旅,87分
          - label: ▦ アプリ
            blocks[1]:
              - type: gallery
                label: アプリ
                items[4]{art,title,note}:
                  ▶,動画,
                  ♪,音楽,
                  🖼,写真,
                  ⚙,設定,
          - label: 🔌 入力切替
            blocks[1]:
              - type: list
                items[3]{icon,text,note}:
                  📡,放送,視聴中
                  🎮,入力1,ゲーム機
                  💻,入力2,未接続
~~~
---
**💾 ストレージの使用量**

全体の棒、内訳の帯、片づけの提案

~~~toon
ui-mock:
  title: ストレージの使用量
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ‹
      title: ストレージ
    - kind: progress
      text: 98GB / 128GB 使用中
      value: 77
    - kind: bars
      items[5]{label,from,value,note,tone}:
        🖼 写真と動画,0,36,46GB,accent
        ▦ アプリ,36,23,30GB,info
        📄 書類,59,11,14GB,success
        ⚙ システム,70,7,8GB,neutral
        空き,77,23,30GB,
    - kind: toast
      icon: 💡
      tone: info
      text: 整理すると 12GB 空けられます
    - kind: checklist
      items[3]{text,checked}:
        ごみ箱を空にする（3.2GB）,true
        重複した写真（5.1GB）,true
        使っていないアプリ（3.7GB）,false
    - kind: pairs
      items[2]{label,value,look}:
        選んだ 2件で空く量,8.3GB,total
        整理したあとの空き,38.3GB,muted
    - kind: buttons
      items[1]{label,tone,mark}:
        🧹 選んだものを整理,accent,cursor
    - kind: text
      text: 最終確認 今日 9:12
      look: muted
~~~
---
**👆 ストレージの使用量**

動くところ: 選ぶと数と合計が変わる・タブで切り替える

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 💾 ストレージの使用量
    blocks[4]:
      - type: progress
        shape: bar
        label: 使用中（GB）
        value: 98
        maximum: 128
      - type: tabs
        look: segments
        tabs[2]:
          - label: 📊 内訳
            blocks[4]{type,shape,label,value,maximum}:
              progress,bar,🖼 写真と動画（GB）,46,128
              progress,bar,▦ アプリ（GB）,30,128
              progress,bar,📄 書類（GB）,14,128
              progress,bar,⚙ システム（GB）,8,128
          - label: ▦ 升目
            blocks[1]:
              - type: progress
                shape: waffle
                label: 使用中（%）
                value: 77
                maximum: 100
      - type: tally
        label: 🧹 整理するものを選ぶ
        unit: MB
        note: 選ぶと、空く量の合計が変わります（1GB = 1000MB の見本）。何も消しません
        items[5]{icon,text,note,value,count}:
          🗑,ごみ箱を空にする,30日より前のもの,3200,1
          🖼,重複した写真,412枚,5100,1
          ▦,使っていないアプリ,半年開いていない 6個,3700,
          ⬇,受け取ったままのファイル,28個,1900,
          💬,古いやりとりの添付,1年より前,2400,
      - type: notice
        tone: info
        title: ヒント
        text: 上の3つで 12GB 空けられます。
~~~
---
**🌧 雨雲レーダー**

雲の地図、時刻のつまみ、表示の切り替え、雨の知らせ

~~~toon
ui-mock:
  title: 雨雲レーダー
  chrome: phone
  theme: dark
  parts[7]:
    - kind: appbar
      leading: ‹
      title: みどり市の雨雲
      actions[2]: ◎,▦
    - kind: tabs
      look: segments
      selected: 1
      items[3]: 雨,雷,風
    - kind: canvas
      text: "15:40 の予想"
      tone: info
      lines[8]:
        - "  ░░░▒▒▒░░            ·   北"
        - " ░░▒▒▓▓▓▒▒░░               ↑"
        - "░░▒▒▓▓██▓▓▒▒░░    ~~~~~"
        - " ░▒▒▓▓██▓▓▒░░   ~~ 湾 ~~"
        - "  ░░▒▒▓▓▒▒░  ◎ いま ~~~"
        - "    ░░▒▒░░  ───┬───"
        - "      ░░       │ 駅"
        - "弱 ░ ▒ ▓ █ 強"
    - kind: cells
      rows[1]:
        - [7]: "15:00","15:10","15:20","15:30","15:40","15:50","16:00"
      chosen[1]: "15:40"
      tones[2]{cell,tone}:
        "15:50",warning
        "16:00",warning
    - kind: buttons
      items[3]{label,tone,mark}:
        ⏮,neutral,
        ▶,accent,cursor
        ⏭,neutral,
    - kind: chip
      text: ☔ 10分後に降りはじめ
    - kind: toast
      icon: ☔
      tone: warning
      text: 15:50 ごろから 30分ほど強い雨
~~~
---
**👆 雨雲レーダー**

動くところ: タブで切り替える・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: ☔ 雨雲レーダー
    blocks[2]:
      - type: notice
        tone: warn
        title: みどり市
        text: 15:50 ごろから 30分ほど強い雨になりそうです（見本）。
      - type: tabs
        look: segments
        tabs[3]:
          - label: 雨
            blocks[1]:
              - type: stepper
                look: timeline
                label: これからの雨
                current: 2
                steps[5]{time,label,note}:
                  "15:30",☁ くもり,降っていない
                  "15:40",🌦 ぱらつく,1時間に 1mm ほど
                  "15:50",🌧 強い雨,1時間に 20mm ほど
                  "16:10",🌧 強い雨,1時間に 15mm ほど
                  "16:20",🌥 やむ,西から明るくなる
          - label: 雷
            blocks[1]:
              - type: stepper
                look: timeline
                label: これからの雷
                current: 1
                steps[3]{time,label,note}:
                  "15:40",⚪ 心配なし,
                  "15:50",⚡ 遠くで鳴る,建物の中へ
                  "16:20",⚪ 心配なし,
          - label: 風
            blocks[1]:
              - type: stepper
                look: timeline
                label: これからの風
                current: 1
                steps[3]{time,label,note}:
                  "15:40",🍃 南の風 3m,
                  "15:50",💨 西の風 8m,かさが差しにくい
                  "16:20",🍃 西の風 4m,
~~~

---

**📶 Wi-Fiの接続設定カード**

設定の説明とオンのスイッチ、選択中の接続先と詳細、共有回線、その他のネットワーク、接続確認。端末名はすべて架空。ネットワーク操作はしない。

~~~toon
ui-mock:
  title: Wi-Fiの接続設定カード
  chrome: phone
  theme: light
  parts[6]:
    - kind: appbar
      leading: ‹
      title: Wi-Fi
      actions[1]: ✎
    - kind: card
      title: 📶 Wi-Fi
      parts[4]:
        - kind: text
          text: 接続先や近くのネットワークを管理します。詳しい情報…
          look: muted
        - kind: toggle
          text: Wi-Fi
          on: true
        - kind: divider
        - kind: rows
          items[1]{text,icon,note}:
            デモ端末A,✓,🔒 ⓘ
    - kind: card
      title: インターネット共有
      parts[1]:
        - kind: rows
          items[1]{text,icon,note}:
            デモ端末B,↗,4G ▰
    - kind: card
      title: ネットワーク
      parts[1]:
        - kind: rows
          items[1]{text,icon,note}:
            その他…,,
    - kind: pairs
      items[1]{label,value}:
        接続を確認,確認 ›
    - kind: text
      text: 保存済みのネットワークに自動で接続する設定の見本です。
      look: muted
~~~
:::
::::

## 👥 人・お金・住まい・読みもの・写真

- 👆 貯金のますを塗る・ちがう所だけくらべる・内見で見る所・ビデオ会議・家計簿の月まとめ・サブスクの管理・ニュースの一覧・電子書籍の本棚・投票のダイアログ・画像生成の作成画面・動画編集のタイムライン・コメント欄・イベント告知ページ・植物の水やり・株価ボード（架空の銘柄）・為替レートの換算・保険の契約一覧・寄付の申し込み・子どもの見守り
- 🖼 掲示板のスレッド・イベントの募集ページ・出欠の調整表・ビデオ会議・腕時計の着信・留守番電話・翻訳・投票の結果・満足度の調査・家計簿の月まとめ・割り勘・塗りつぶし貯金シート・不動産の検索結果・間取り図・物件の比較・初期費用の見積書・新聞の一面・漫画の読み方向・写真の編集・年賀状の宛名・家系図・寄せ書き・送金する・電子マネーのチャージ・メッセージの一覧・連絡先の詳細・短文投稿のタイムライン・動画配信のホーム・家事の分担表・サブスクの管理・定期契約の詳細と次回請求・クリエイターの支援会員カード・応援メッセージの記入とプレビュー・ニュースの一覧・電子書籍の本棚・ポッドキャスト・写真の一覧・ストーリーの閲覧・ライブ配信・投票のダイアログ・画像生成の作成画面・動画編集のタイムライン・コメント欄・イベント告知ページ・日記の入力・植物の水やり・株価ボード（架空の銘柄）・為替レートの換算・保険の契約一覧・寄付の申し込み・子どもの見守り

::::details 👥 人・お金・住まい・読みもの・写真（絵 51・動く版 19）
:::samples 👥 人・お金・住まい・読みもの・写真（絵 51・動く版 19）
**👆 貯金のますを塗る**

入れた額のますを押すと色がつき、塗った数とたまった金額が出る（1ます ＝ 数字 × 100 円）

~~~toon
blocks[1]:
  - type: tally
    label: 🐷 旅行の貯金（全部塗ると 46500 円）
    look: cells
    columns: 6
    unit: 円
    items[30]{text,value}:
      "1",100
      "2",200
      "3",300
      "4",400
      "5",500
      "6",600
      "7",700
      "8",800
      "9",900
      "10",1000
      "11",1100
      "12",1200
      "13",1300
      "14",1400
      "15",1500
      "16",1600
      "17",1700
      "18",1800
      "19",1900
      "20",2000
      "21",2100
      "22",2200
      "23",2300
      "24",2400
      "25",2500
      "26",2600
      "27",2700
      "28",2800
      "29",2900
      "30",3000
~~~

---

**👆 ちがう所だけくらべる**

スイッチを入れると、3 件で同じ項目が消えて、決め手になる項目だけが残る

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: 部屋くらべ（見本）
    blocks[1]:
      - type: switch
        label: 🔍 ちがう項目だけ見る
        note: 架空の 3 件
        blocks[2]:
          - type: table
            headers[4]: 項目,🏢 青葉台ハイツ,🏠 みなと荘,🏬 駅前タワー
            rows[5]:
              - [4]: 月の合計,"82,000 円","◎ 78,000 円","93,000 円"
              - [4]: 広さ,◎ 45㎡,38㎡,44㎡
              - [4]: 駅まで,8 分,14 分,◎ 3 分
              - [4]: 築,12 年,28 年,◎ 5 年
              - [4]: 洗濯機,室内,ベランダ,室内
          - type: text
            text: ◎ は 3 件でいちばん良い値。同じだった 4 項目をかくしています
        off[1]:
          - type: table
            headers[4]: 項目,🏢 青葉台ハイツ,🏠 みなと荘,🏬 駅前タワー
            rows[9]:
              - [4]: 月の合計,"82,000 円","78,000 円","93,000 円"
              - [4]: 間取り,1LDK,1LDK,1LDK
              - [4]: 広さ,45㎡,38㎡,44㎡
              - [4]: 駅まで,8 分,14 分,3 分
              - [4]: 築,12 年,28 年,5 年
              - [4]: バス・トイレ,別,別,別
              - [4]: 洗濯機,室内,ベランダ,室内
              - [4]: エアコン,あり,あり,あり
              - [4]: ペット,不可,不可,不可
~~~

---

**👆 内見で見る所**

場所を選ぶと見る所の一覧が替わり、印をつけるとその場所の済んだ数が増える

~~~toon
blocks[1]:
  - type: tabs
    look: segments
    tabs[4]:
      - label: 🛋️ 部屋
        blocks[1]:
          - type: checklist
            title: 🛋️ 部屋
            items[5]{text,note}:
              コンセントの数と場所,机とベッドを置く側にあるか
              カーテンの幅と高さ,巻き尺で測る
              窓を開けた時の音,窓を閉めた時ともくらべる
              携帯の電波,部屋のすみでも見る
              収納の奥行き,布団や衣装箱が入るか
      - label: 🚿 水まわり
        blocks[1]:
          - type: checklist
            title: 🚿 水まわり
            items[4]{text,note}:
              洗濯機置き場の幅,防水の皿の内のりを測る
              冷蔵庫置き場の幅,扉が開く向きも見る
              排水口のにおい,台所・洗面・浴室
              換気扇の音,回して聞く
      - label: 🚪 玄関と通路
        blocks[1]:
          - type: checklist
            title: 🚪 玄関と通路
            items[4]{text,note}:
              扉と廊下の幅,大きな家具が通るか
              げた箱の大きさ,長靴や傘も入るか
              エレベーターの奥行き,冷蔵庫を運べるか
              荷物の受け取り箱,数と大きさ
      - label: 🏘️ 建物のまわり
        blocks[1]:
          - type: checklist
            title: 🏘️ 建物のまわり
            items[4]{text,note}:
              ごみ置き場,場所・出せる日・片づき具合
              駅までの夜道,明るさと坂
              自転車置き場,空きと屋根
              買い物できる店,閉まる時刻も
~~~

---

**💬 掲示板のスレッド**
番号つきの書き込みが縦に続き、返事は「>>番号」でつながる。下にページ送りと書き込み欄。

~~~toon
ui-mock:
  title: 掲示板のスレッド
  chrome: browser
  window_title: みなと掲示板（見本）
  parts[7]:
    - kind: breadcrumb
      items[3]: 板の一覧,くらし,ベランダ菜園
    - kind: text
      text: 冬のベランダで育つ野菜を教えて
      look: heading
    - kind: text
      text: 書き込み 5 件・見た人 214 人・最後の書き込み 12/27 21:40
      look: muted
    - kind: timeline
      items[5]{time,text,note}:
        "1",はじめてです。日当たりは午前だけ。何がよいですか？,名無しの双葉・12/26 18:02
        "2",">>1 小松菜。寒さに強いし、すぐ食べられます",名無しの鉢植え・12/26 18:30
        "3",">>2 うちは虫に全部やられた。冬なら平気？",名無しのじょうろ・12/26 20:11
        "4",">>3 真冬は虫がほぼ来ない。不織布をかければ安心",名無しの鉢植え・12/27 08:15
        "5",">>4 ありがとう！ 週末に種を買ってきます",名無しの双葉（スレ主）・12/27 21:40
    - kind: pagination
      count: 2
      selected: 1
    - kind: input
      leading: ✎
      text: ">>5 に返事を書く"
    - kind: checklist
      items[1]{text,checked}:
        上に上げない（sage）,true
~~~

---

**🎪 イベントの募集ページ**
広い左に絵と当日の流れ、細い右に日時・残り席・申し込みを置く。

~~~toon
ui-mock:
  title: イベントの募集ページ
  chrome: browser
  theme: light
  window_title: あつまる帳（見本）
  parts[3]:
    - kind: text
      text: はじめての製本ワークショップ
      look: heading
    - kind: columns
      items[2]:
        - title: 当日の流れ
          wide: true
          parts[4]:
            - kind: image
              art: 📖🧵✂
              text: 糸でとじる文庫サイズのノート
            - kind: timeline
              items[4]{time,text,note}:
                "13:00",受け付け,青葉台 市民工房 2階
                "13:15",紙を折る・穴をあける,道具は貸し出し
                "14:30",糸でとじる,
                "16:00",見せ合い・解散,
            - kind: chip
              text: 手ぶらでよい
            - kind: chip
              text: 小学4年生から
        - title: 参加する
          parts[5]:
            - kind: pairs
              items[3]{label,value}:
                日にち,2/7（日）
                時間,"13:00〜16:00"
                参加費,"1,500 円"
            - kind: progress
              value: 80
              text: 申し込み 32 / 40 人
            - kind: toast
              text: 残り 8 席
              icon: ⏳
              tone: warning
            - kind: buttons
              items[1]{label,tone,mark}:
                申し込む,accent,cursor
            - kind: buttons
              items[1]{label}:
                ☆ 気になる
    - kind: text
      text: 取り消しは 2/5（金）まで無料
      look: muted
~~~

---

**🗳 出欠の調整表**

題としめきり、名前と候補日の升目、いちばん合う日の知らせ、ひとこと、自分の答え、日を決めるボタン

~~~toon
ui-mock:
  title: 出欠の調整表
  chrome: browser
  window_title: 日程あわせ（見本）
  parts[8]:
    - kind: text
      text: 新年会の日程
      look: heading
    - kind: text
      text: 幹事 石田・回答 5 人・しめきり 1/8（金）
      look: muted
    - kind: cells
      rows[7]:
        - [5]: 名前,1/23 土,1/24 日,1/30 土,1/31 日
        - [5]: 青木,◯,✕,◯,△
        - [5]: 石田,◯,◯,◯,✕
        - [5]: 上野,△,◯,◯,◯
        - [5]: 江口,✕,△,◯,◯
        - [5]: 大原,◯,✕,△,◯
        - [5]: ◯の数,"3","2","4","3"
      header: true
      chosen[1]: r7c4
      off: []
      tones[4]{cell,tone}:
        ◯,success
        △,warning
        ✕,danger
        r7c4,success
      look: grid
    - kind: toast
      text: いちばん合うのは 1/30（土）です
      icon: ✨
      tone: success
    - kind: bubble
      text: 大原：1/30 は 19 時からなら行けます
      side: left
    - kind: radio
      items[3]: ◯ 行ける,△ 未定,✕ 行けない
      selected: 1
    - kind: field
      text: 19 時からなら行けます
      label: ひとこと
      invalid: false
    - kind: buttons
      items[2]{label,tone,mark}:
        1/30（土）に決める,accent,cursor
        催促する,neutral,""
~~~

---

**🎥 ビデオ会議**

録画中と人数の印、参加者と字幕の2列、マイクが切れたままの知らせ、通話の操作の升目

~~~toon
ui-mock:
  title: ビデオ会議
  chrome: window
  theme: dark
  window_title: "週の打ち合わせ — 00:24:18"
  parts[5]:
    - kind: chip
      text: 🔴 録画中
      on: false
    - kind: chip
      text: 👥 4人
      on: false
    - kind: columns
      items[2]:
        - title: ""
          wide: true
          parts[1]:
            - kind: gallery
              columns: 3
              thumb: image
              items[6]{title,note,art,tone}:
                上野,🔊 話しています,👩,success
                青木,🔇,👨,neutral
                江口,🔇 カメラ停止,江,neutral
                石田,✋ 挙手 1番目,🧑,warning
                大原,📱 電話で参加,☎,neutral
                自分,🔇,🙂,accent
        - title: 会話
          wide: false
          parts[4]:
            - kind: bubble
              text: 資料の 3 ページです
              side: left
            - kind: bubble
              text: 見えました
              reaction: 👍
              side: right
              tone: accent
            - kind: text
              text: 石田さんが手を挙げました
              look: muted
            - kind: input
              text: 全員へ送る
    - kind: toast
      text: マイクが切れたまま話しています
      icon: 🔇
      tone: warning
    - kind: cells
      rows[1]:
        - [6]: 🔇 解除,📷 停止,💻 共有,✋ 挙手,😀 反応,📞 退出
      header: false
      chosen[1]: 🔇 解除
      off: []
      tones[2]{cell,tone}:
        🔇 解除,warning
        📞 退出,danger
      look: keys
~~~
---
**👆 ビデオ会議**

動くところ: スイッチで出し分ける・横に送る

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 🎥 ビデオ会議
    blocks[4]:
      - type: badges
        items[3]:
          - 🔴 録画中
          - 👥 4人
          - "00:24:10"
      - type: gallery
        label: 参加者
        items[4]{art,title,note}:
          웃,田中,🎙 話し中
          웃,鈴木,🔇 ミュート
          ▤,佐藤,🖥 画面を共有
          웃,高橋,✋ 挙手
      - type: bubbles
        items[2]{who,text,side,reaction}:
          高橋,資料の3枚目をもう一度見せてください,,👍
          佐藤,共有し直します,right,
      - type: switch
        label: 🎙 マイク
        on: false
        blocks[1]:
          - type: notice
            tone: info
            title: マイクはオン
            text: あなたの声が全員に届きます。
        off[1]:
          - type: text
            text: ミュート中です。話すときはオンにします。
            muted: true
~~~

---

**⌚ 腕時計の着信**
手首の小さな面に、名前・応答と拒否・ひとこと返信だけ。

~~~toon
ui-mock:
  title: 腕時計の着信
  chrome: watch
  theme: dark
  parts[4]:
    - kind: text
      text: 📳 着信中
      look: muted
    - kind: text
      text: 上野さん
      look: display
    - kind: buttons
      items[2]{label,tone,mark}:
        ✕,danger,
        📞,success,cursor
    - kind: chip
      text: あとでかけます
~~~

---

**📼 留守番電話**
選んだ1件だけが波形・再生位置・文字起こしに開き、残りは長さだけの一覧。

~~~toon
ui-mock:
  title: 留守番電話
  chrome: phone
  window_title: 留守番電話（新着 2）
  parts[7]:
    - kind: card
      title: ひかり歯科（見本）
      text: 今日 10:42・0:30
      tone: accent
    - kind: canvas
      lines[2]: ▁▃▆▂▅▇▃▁▂▅▃▁ ▁▂▄▂▁▃▅▂▁▁▂▃▁,"0:12 ────────●───────────── 0:30"
    - kind: bubble
      text: あすの予約の確認です。変更があれば、夕方までに折り返しください
    - kind: text
      text: 自動の文字起こし。聞き違いがあります
      look: muted
    - kind: buttons
      items[3]{label,tone,mark}:
        ⏸,accent,cursor
        📞 折り返す,success,
        消す,danger,
    - kind: divider
      text: ほかの伝言
    - kind: rows
      items[3]{text,icon,note}:
        青木さん,●,"きのう 0:08"
        非通知,,"12/25 0:03"
        みなと配送（見本）,,"12/24 0:21"
~~~

---

**🌐 翻訳**

原文と訳の2列、ていねいな表現の切り替え、言いかえの並び、オフラインでも使える知らせ

~~~toon
ui-mock:
  title: 翻訳
  chrome: window
  window_title: ことばの橋（見本）
  parts[5]:
    - kind: columns
      items[2]:
        - title: 日本語（自動で判別）▾
          wide: false
          parts[4]:
            - kind: text
              text: 駅までの道を教えてください。
              look: heading
            - kind: text
              text: 14 / 5000 字
              look: muted
            - kind: chip
              text: 🎤 話す
              on: false
            - kind: chip
              text: 📷 写す
              on: false
        - title: ⇄ 英語 ▾
          wide: false
          parts[4]:
            - kind: text
              text: Could you tell me the way to the station?
              look: heading
            - kind: tabs
              look: segments
              items[3]: くだけた,ふつう,丁寧
              selected: 3
            - kind: chip
              text: 🔊 聞く
              on: false
            - kind: chip
              text: ⧉ 写しを取る
              on: false
    - kind: toggle
      text: ていねいな表現にする
      on: true
    - kind: divider
      text: 言いかえ
    - kind: pairs
      items[3]{label,value,look}:
        How do I get to the station?,行き方を聞く・ふつう,""
        Which way is the station?,方角を聞く・短い,""
        Where's the station?,場所を聞く・くだけた,""
    - kind: toast
      text: 英語はオフラインでも使えます
      icon: ⬇
      tone: neutral
~~~

---

**📊 投票の結果**
テレビの大画面に横棒と票数。首位だけ色が変わり、しめきりまでの時間が大きく出る。

~~~toon
ui-mock:
  title: 投票の結果
  chrome: tv
  theme: dark
  parts[4]:
    - kind: text
      text: 春の遠足、どこへ行く？
      look: heading
    - kind: bars
      items[4]{label,value,note,tone}:
        🐟 水族館,40,96 票・40%,accent
        🌿 植物園,25,60 票・25%,neutral
        🗻 山歩き,20,48 票・20%,neutral
        🏭 工場見学,15,36 票・15%,neutral
    - kind: columns
      items[3]:
        - title: しめきりまで
          parts[1]:
            - kind: text
              text: "02:15"
              look: display
        - title: 投票ずみ
          parts[1]:
            - kind: text
              text: 240 / 300 人
              look: display
        - title: スマホで投票（見本）
          parts[1]:
            - kind: barcode
              look: qr
              text: 読み取れません
    - kind: text
      text: 途中経過。しめきりまで票は入れかえできます
      look: muted
~~~

---

**📝 満足度の調査**
項目×5段階の割合をます目に並べ、行ごとに合わせて100。いちばん多い答えが浮き上がる。

~~~toon
ui-mock:
  title: 満足度の調査
  chrome: window
  window_title: 講演会アンケートの集計
  parts[5]:
    - kind: stats
      items[3]{label,value}:
        配った数,"250"
        回答,200（80%）
        全体の平均,3.9 / 5
    - kind: tabs
      items[3]: 割合,人数,自由記述
      selected: 1
    - kind: cells
      look: grid
      header: true
      rows[6]:
        - [7]: ％,とても良い,良い,ふつう,悪い,とても悪い,平均
        - [7]: 会場,42,35,15,6,2,"4.1"
        - [7]: 受け付け,28,40,22,7,3,"3.8"
        - [7]: 内容,55,30,10,4,1,"4.3"
        - [7]: 食事,18,27,31,16,8,"3.3"
        - [7]: 案内,33,38,19,8,2,"3.9"
      chosen[5]: 42,40,55,31,38
      tones[4]{cell,tone}:
        r5c5,warning
        r5c6,warning
        r5c7,warning
        r4c7,success
    - kind: toast
      text: 食事だけ「悪い」以下が 24%（48 人）
      icon: 🍱
      tone: warning
    - kind: bubble
      text: 話は最高。お弁当が冷たかった
~~~

---

**📒 家計簿の月まとめ**

今月の残りを大きく、収入と支出、費目ごとの棒、食費の予算の進みと超えた知らせ、最近の記録

~~~toon
ui-mock:
  title: 家計簿の月まとめ
  chrome: phone
  window_title: ‹ 2026年12月 ›
  parts[10]:
    - kind: appbar
      title: 12月
      leading: ‹
      actions[2]: ›,📅
    - kind: text
      text: 今月のこり
      look: muted
    - kind: text
      text: "＋95,000 円"
      look: display
    - kind: pairs
      items[3]{label,value,look}:
        収入,"285,000 円",""
        支出,"−190,000 円",""
        のこり,"95,000 円",total
    - kind: divider
      text: 支出のうちわけ
    - kind: bars
      items[6]{label,note,from,value,tone}:
        🏠 家賃,"82,000",0,43,neutral
        🍚 食費,"48,200",0,25,warning
        🎁 交際,"21,000",0,11,neutral
        💡 光熱,"16,300",0,9,neutral
        📱 通信,"7,500",0,4,neutral
        🧺 その他,"15,000",0,8,neutral
    - kind: progress
      text: "食費 48,200円 ／ 予算 45,000円"
      value: 100
    - kind: toast
      text: "食費が目安の 45,000 円を 3,200 円こえました"
      icon: 🍚
      tone: warning
    - kind: rows
      items[3]{text,icon,note}:
        スーパー,🛒,"－¥2,340"
        電気料金,💡,"－¥6,820"
        給与,💼,"＋¥248,000"
    - kind: nav
      items[4]{label,icon}:
        まとめ,◔
        入力,✎
        予算,🎯
        設定,⚙
      selected: 1
~~~
---
**👆 家計簿の月まとめ**

動くところ: タブで切り替える・札で絞り込む

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 📒 家計簿の月まとめ
    blocks[2]:
      - type: tabs
        look: segments
        tabs[2]:
          - label: 12月
            blocks[7]:
              - type: stats
                items[3]:
                  - [2]: 収入,"¥248,000"
                  - [2]: 支出,"¥176,400"
                  - [2]: 残り,"¥71,600"
              - type: progress
                label: 🏠 住まい（予算 ¥72,000）
                value: 72000
                maximum: 72000
              - type: progress
                label: 🍚 食費（予算 ¥45,000）
                value: 43800
                maximum: 45000
              - type: progress
                label: 💡 光熱（予算 ¥18,000）
                value: 15200
                maximum: 18000
              - type: progress
                label: 🚃 交通（予算 ¥12,000）
                value: 11400
                maximum: 12000
              - type: progress
                label: 🎈 娯楽（予算 ¥15,000）
                value: 15000
                maximum: 15000
              - type: notice
                tone: warn
                title: ⚠ 娯楽
                text: "¥19,000 を使い、予算 ¥15,000 を ¥4,000 こえています。"
          - label: 11月
            blocks[2]:
              - type: stats
                items[3]:
                  - [2]: 収入,"¥248,000"
                  - [2]: 支出,"¥162,900"
                  - [2]: 残り,"¥85,100"
              - type: progress
                label: 食費の予算
                value: 39600
                maximum: 45000
      - type: filter
        label: 最近の記録
        one: true
        tags[3]: 🍚 食費,💡 光熱,💼 収入
        items[5]{icon,text,tags,href}:
          🛒,"スーパー －¥2,340",🍚 食費,
          🥐,パン屋 －¥620,🍚 食費,
          💡,"電気料金 －¥6,820",💡 光熱,
          🚿,"水道料金 －¥3,180",💡 光熱,
          💼,"給与 ＋¥248,000",💼 収入,
~~~

---

**🍻 割り勘**
合計と人数から1人分を出し、払った人に印をつける。幹事の端数まで足すと元の合計に戻る。

~~~toon
ui-mock:
  title: 割り勘
  chrome: note
  parts[7]:
    - kind: text
      text: 12/27 忘年会 🍻
      look: heading
    - kind: pairs
      items[4]{label,value,look}:
        お店（幹事が立て替え）,"23,400 円",
        ÷ 5 人,"4,680 円",muted
        4 人は 100 円に切り上げ,"4,700 円",
        幹事,"4,600 円",
    - kind: divider
      text: もらった？
    - kind: checklist
      items[4]{text,checked}:
        "青木 4,700",true
        "上野 4,700",true
        "江口 4,700",false
        "大原 4,700",true
    - kind: progress
      value: 75
      text: "あつまった 14,100 / 18,800 円"
    - kind: text
      text: "のこり 4,700 円は江口さん"
    - kind: chip
      text: 💌 江口さんに知らせる
~~~

---

**🐷 塗りつぶし貯金シート**
1〜50のますを、入れた額だけ塗っていく紙。塗ったますの合計がそのまま貯金額。

~~~toon
ui-mock:
  title: 塗りつぶし貯金シート
  chrome: paper
  parts[5]:
    - kind: text
      text: 🐷 旅行の貯金シート
      look: heading
    - kind: text
      text: 1ます ＝ 数字 × 100 円。入れた日に塗る
      look: muted
    - kind: cells
      look: grid
      rows[5]:
        - [10]: 1,2,3,4,5,6,7,8,9,10
        - [10]: 11,12,13,14,15,16,17,18,19,20
        - [10]: 21,22,23,24,25,26,27,28,29,30
        - [10]: 31,32,33,34,35,36,37,38,39,40
        - [10]: 41,42,43,44,45,46,47,48,49,50
      chosen[16]: 3,5,7,8,12,15,18,20,21,26,30,33,38,41,44,50
      tones[16]{cell,tone}:
        "3",success
        "5",success
        "7",success
        "8",success
        "12",success
        "15",success
        "18",success
        "20",success
        "21",success
        "26",success
        "30",success
        "33",success
        "38",success
        "41",success
        "44",success
        "50",success
    - kind: progress
      value: 29
      text: 16 / 50 ます
    - kind: pairs
      items[3]{label,value,look}:
        たまった,"37,100 円",
        あと,"90,400 円",
        全部塗ると,"127,500 円",total
~~~

---

**🏘 不動産の検索結果**

場所のパンくず、選んでいる条件のチップ、しぼり込みと物件の2列、ページ送り

~~~toon
ui-mock:
  title: 不動産の検索結果
  chrome: browser
  window_title: すまい探し（見本）
  parts[7]:
    - kind: breadcrumb
      items[3]: 賃貸,みなと線,青葉台駅
    - kind: chip
      text: 1LDK
      on: false
    - kind: chip
      text: 8万円まで
      on: false
    - kind: chip
      text: 2階より上
      on: false
    - kind: columns
      items[2]:
        - title: しぼり込み
          wide: false
          parts[4]:
            - kind: select
              text: 間取り
              items[1]: 1LDK
            - kind: slider
              text: 家賃の上限 9.5 万円
              value: 48
            - kind: slider
              text: 徒歩 15 分まで
              value: 50
            - kind: checklist
              items[4]{text,checked}:
                バス・トイレ別,true
                2階以上,true
                ペット可,false
                駐車場あり,false
        - title: 24 件
          wide: true
          parts[3]:
            - kind: image
              text: 大きい丸が駅、小さい丸が物件（月の家賃）
              broken: false
              lines[3]:
                - [8]: 0,10,30,14,60,14,100,22
                - [8]: 20,0,24,20,22,34,26,46
                - [6]: 0,34,50,36,100,40
              dots[4]:
                - [3]: 50,14,5
                - [3]: 34,24,2.2
                - [3]: 72,30,2.2
                - [3]: 4,40.5,2.2
              labels[5]{x,y,text}:
                64,8,青葉台駅
                98,28,みなと線
                40,30,9.3万
                78,23.5,8.2万
                14.5,41,7.8万
            - kind: select
              items[1]: 安い順
            - kind: rows
              items[3]{text,icon,note}:
                1LDK 38㎡・徒歩 14 分・築 28 年,🏠,7.8 万円
                1LDK 45㎡・徒歩 8 分・築 12 年,🏢,8.2 万円
                1LDK 44㎡・徒歩 3 分・築 5 年,🏬,9.3 万円
    - kind: pagination
      count: 8
      selected: 1
    - kind: text
      text: 家賃は管理費こみ。1 ページに 3 件
      look: muted
~~~

---

**📐 間取り図**
壁・扉・ベランダの線に部屋の名前をのせ、寸法と広さを下の表で引く。

~~~toon
ui-mock:
  title: 間取り図
  chrome: plain
  parts[5]:
    - kind: text
      text: 青葉台ハイツ 203（見本）・1LDK・45㎡
      look: heading
    - kind: image
      text: 左がベランダ（南）、右下が玄関
      lines[12]:
        - [10]: 0,0,90,0,90,50,0,50,0,0
        - [4]: 0,26,28,26
        - [4]: 36,26,90,26
        - [4]: 38,26,38,50
        - [4]: 56,26,56,50
        - [4]: 74,26,74,50
        - [8]: 56,0,56,18,70,18,70,0
        - [12]: 28,26,28,18,31.1,18.6,33.7,20.3,35.4,22.9,36,26
        - [12]: 90,12,98,12,97.4,8.9,95.7,6.3,93.1,4.6,90,4
        - [8]: 0,0,-10,0,-10,50,0,50
        - [6]: 40,0,40,6,56,6
        - [10]: 77,39,87,39,87,47,77,47,77,39
      dots[3]:
        - [3]: 65,44.5,3
        - [3]: 44,3,1.5
        - [3]: 49,3,1.5
      labels[12]{x,y,text}:
        18,13,LDK
        19,38,洋室
        47,38,納戸
        65,34,洗面
        82,32,浴室
        63,9,WC
        80,9,玄関
        63,22,廊下
        -5,37,ベ
        -5,29,ラ
        -5,21,ン
        -5,13,ダ
    - kind: cells
      look: grid
      header: true
      rows[4]:
        - [3]: 部屋,寸法,広さ
        - [3]: LDK,5.6×2.6 m,約 9.0 帖
        - [3]: 洋室,3.8×2.4 m,約 5.6 帖
        - [3]: 納戸,1.8×2.4 m,約 2.7 帖
    - kind: text
      text: 寸法は壁の芯から。1 帖 1.62㎡ で計算
      look: muted
    - kind: chip
      text: ⤢ 家具を置いてみる
~~~

---

**⚖️ 物件の比較**
物件を3本の列に立て、月々の合計を大きく、同じ順の明細を横に見比べる。

~~~toon
ui-mock:
  title: 物件の比較
  chrome: browser
  theme: light
  window_title: くらべる（3 / 3 件・見本）
  parts[3]:
    - kind: columns
      items[3]:
        - title: 青葉台ハイツ
          parts[5]:
            - kind: image
              art: 🏢
            - kind: text
              text: 8.2 万円
              look: display
            - kind: pairs
              items[5]{label,value}:
                家賃,"78,000"
                管理費,"4,000"
                広さ,45㎡
                駅まで,8 分
                築,12 年
            - kind: rating
              value: 4
            - kind: chip
              text: ◎ 広さ
        - title: みなと荘
          parts[5]:
            - kind: image
              art: 🏠
            - kind: text
              text: 7.8 万円
              look: display
            - kind: pairs
              items[5]{label,value}:
                家賃,"72,000"
                管理費,"6,000"
                広さ,38㎡
                駅まで,14 分
                築,28 年
            - kind: rating
              value: 3
            - kind: chip
              text: ◎ 安さ
        - title: 駅前タワー
          parts[5]:
            - kind: image
              art: 🏬
            - kind: text
              text: 9.3 万円
              look: display
            - kind: pairs
              items[5]{label,value}:
                家賃,"88,000"
                管理費,"5,000"
                広さ,44㎡
                駅まで,3 分
                築,5 年
            - kind: rating
              value: 4
            - kind: chip
              text: ◎ 近さ・新しさ
    - kind: toggle
      text: ちがう項目だけ出す
      on: false
    - kind: buttons
      items[1]{label,tone,mark}:
        3 件まとめて内見を申し込む,accent,cursor
~~~

---

**🧾 初期費用の見積書**
費目を上から足していく紙の明細。合計に線、戻ってくるお金は欄外に書く。

~~~toon
ui-mock:
  title: 初期費用の見積書
  chrome: paper
  parts[6]:
    - kind: text
      text: お見積書（見本）
      look: heading
    - kind: text
      text: 青葉台ハイツ 203・見本 花子 様・2027年2月1日入居
      look: muted
    - kind: pairs
      items[7]{label,value,look}:
        敷金（1か月）,"78,000 円",
        礼金（1か月）,"78,000 円",
        2月分の家賃＋管理費,"82,000 円",
        仲介手数料（税こみ）,"42,900 円",
        火災保険（2年）,"18,000 円",
        かぎの交換,"22,000 円",
        合計,"320,900 円",total
    - kind: divider
      text: 覚え書き
    - kind: text
      text: 敷金は、退去のときに修理代を引いて返します
    - kind: text
      text: 見本のため、契約や支払いには使えません
      look: muted
~~~

---

**🗞️ 新聞の一面**
題字の下を段に割り、広い段に大見出しと写真、細い段に短い記事と天気。

~~~toon
ui-mock:
  title: 新聞の一面
  chrome: paper
  parts[5]:
    - kind: text
      text: みなと日報
      look: display
    - kind: text
      text: 2026年12月28日（月曜日）・第 4821 号・見本紙
      look: muted
    - kind: columns
      items[3]:
        - title: 灯台、百年ぶりに塗りかえ
          wide: true
          parts[4]:
            - kind: image
              text: 足場に囲まれた灯台（絵）
              lines[7]:
                - [10]: 42,8,45,46,55,46,58,8,42,8
                - [10]: 44,46,44,54,56,54,56,46,44,46
                - [6]: 43,54,50,61,57,54
                - [16]: 34,8,34,40,66,40,66,8,66,24,34,24,34,40,66,24
                - [8]: 0,8,30,10,70,10,100,6
                - [10]: 0,2,20,4,40,1,60,4,100,1
                - [4]: 60,50,92,58
              dots[1]:
                - [3]: 86,44,5
            - kind: text
              text: 岬の灯台で塗りかえが始まった。
            - kind: text
              text: 足場は三月まで。中には入れない。
            - kind: lines
              count: 3
        - title: 駅前の朝市、冬も続く
          parts[3]:
            - kind: text
              text: 出店 18 軒。汁物が人気
            - kind: lines
              count: 4
            - kind: text
              text: 3 面に続く
              look: muted
        - title: きょうの天気
          parts[3]:
            - kind: pairs
              items[3]{label,value}:
                朝,🌞 3℃
                昼,⛅ 9℃
                夜,🌙 5℃
            - kind: divider
              text: 岬のひとこと
            - kind: text
              text: 白は霧の日によく見える
    - kind: divider
      text: 広告（見本）
    - kind: card
      title: ひかり商店の年越しそば
      text: 予約は 29 日まで。店先でどうぞ
~~~

---

**📖 漫画の読み方向**
コマの順番を番号と矢印の絵で見せ、右とじ・左とじを選ばせる最初の案内。

~~~toon
ui-mock:
  title: 漫画の読み方向
  chrome: dialog
  window_title: 読む向き
  parts[6]:
    - kind: text
      text: 1 → 2 → 3 の順に、右上から左下へ読みます
    - kind: image
      lines[8]:
        - [10]: 0,0,60,0,60,80,0,80,0,0
        - [10]: 25,54,57,54,57,77,25,77,25,54
        - [10]: 3,54,21,54,21,77,3,77,3,54
        - [10]: 3,29,57,29,57,50,3,50,3,29
        - [10]: 33,3,57,3,57,25,33,25,33,3
        - [10]: 3,3,29,3,29,25,3,25,3,3
        - [10]: 28,57,17,57,20,59.5,17,57,20,54.5
        - [10]: 36,6,25,6,28,8.5,25,6,28,3.5
      labels[5]{x,y,text}:
        42,67,"1"
        11,67,"2"
        30,39.5,"3"
        46,15,"4"
        15,15,"5"
    - kind: radio
      items[3]: ← 右とじ（日本の漫画）,→ 左とじ（海外の漫画）,↓ 縦に流す
      selected: 1
    - kind: toggle
      text: 横向きのときは見開き
      on: true
    - kind: text
      text: あとから画面のまん中を押すと変えられます
      look: muted
    - kind: buttons
      items[1]{label,tone,mark}:
        この向きで読む,accent,cursor
~~~

---

**🎚️ 写真の編集**
広い面に絵と補助線、横に効き具合のつまみ。元に戻すと、くらべるを下に置く。

~~~toon
ui-mock:
  title: 写真の編集
  chrome: window
  theme: dark
  window_title: 山と湖.jpg — 編集中
  parts[3]:
    - kind: columns
      items[2]:
        - wide: true
          parts[3]:
            - kind: image
              text: 三分割の線で水平を合わせる
              lines[9]:
                - [10]: 0,0,90,0,90,60,0,60,0,0
                - [4]: 30,0,30,60
                - [4]: 60,0,60,60
                - [4]: 0,20,90,20
                - [4]: 0,40,90,40
                - [14]: 0,24,14,38,22,31,38,52,50,36,60,43,90,22
                - [6]: 32,44,38,46,43,45
                - [8]: 8,12,24,14,40,12,56,14
                - [6]: 46,6,62,8,82,6
              dots[1]:
                - [3]: 74,50,4
            - kind: slider
              text: 傾き −1.5°
              value: 47
            - kind: tabs
              look: segments
              items[3]: 編集前,左右でくらべる,編集後
              selected: 3
        - title: 調整
          parts[6]:
            - kind: tabs
              items[3]: 明るさ,色,切り抜き
              selected: 1
            - kind: slider
              text: 明るさ
              value: 62
            - kind: slider
              text: 明暗の差
              value: 55
            - kind: slider
              text: 影を持ち上げる
              value: 30
            - kind: slider
              text: くっきり
              value: 18
            - kind: chip
              text: ✨ おまかせ
    - kind: cells
      look: keys
      rows[1]:
        - [6]: 元の色,あさ,ゆうやけ,フィルム,しろくろ,せぴあ
      chosen[1]: フィルム
    - kind: buttons
      items[3]{label,tone,mark}:
        ↺ 元に戻す,neutral,
        ↻ やり直す,neutral,
        別名で保存,accent,cursor
~~~

---

**🎍 年賀状の宛名**
郵便番号のますの下に、右から住所・宛名・差出人を縦書きで置く紙。

~~~toon
ui-mock:
  title: 年賀状の宛名
  chrome: paper
  parts[4]:
    - kind: text
      text: 年賀はがき（見本）
      look: heading
    - kind: cells
      rows[1]:
        - [9]: 〒,0,0,0,"",0,0,0,0
    - kind: cells
      rows[9]:
        - [5]: "","","","",見
        - [5]: "","",見,"",本
        - [5]: "","",本,"",県
        - [5]: "","","","",青
        - [5]: 見,"",花,"",葉
        - [5]: 本,"",子,"",台
        - [5]: "","","","",見
        - [5]: 太,"",様,"",本
        - [5]: 郎,"","","",町
    - kind: text
      text: くじ番号 見本組 000000・届きません
      look: muted
~~~

---

**🌳 家系図**
顔と名前を線でつないだ三代の図。押した人が線の枠で囲まれ、下にその人のことが開く。

~~~toon
ui-mock:
  title: 家系図
  chrome: window
  window_title: 見本家の家系図（三代・8 人）
  parts[4]:
    - kind: image
      faces[8]:
        - [3]: 40,48,4.5
        - [3]: 60,48,4.5
        - [3]: 14,26,4.5
        - [3]: 70,26,4.5
        - [3]: 94,26,4.5
        - [3]: 52,4,4.5
        - [3]: 82,4,4.5
        - [3]: 112,4,4.5
      lines[7]:
        - [4]: 44.5,48,55.5,48
        - [4]: 50,48,50,37
        - [8]: 14,30.5,14,37,70,37,70,30.5
        - [4]: 74.5,26,89.5,26
        - [4]: 82,26,82,8.5
        - [8]: 52,8.5,52,15,112,15,112,8.5
        - [10]: 45,-3,73,-3,73,11.5,45,11.5,45,-3
      labels[8]{x,y,text}:
        27,48,一郎
        73,48,うめ
        30.5,26,さくら
        57,26,太郎
        110,26,あおい
        64.5,4,花子
        94.5,4,次郎
        124.5,4,三郎
    - kind: table
      rows[4]:
        - [3]: 段,名前,生まれた年
        - [3]: 祖父母,一郎・うめ,1948・1950
        - [3]: 親,太郎・あおい・さくら（おば）,1975・1977・1979
        - [3]: 子,花子・次郎・三郎,2008・2011・2014
    - kind: card
      title: 見本 花子
      text: 太郎とあおいの子・三人きょうだいの一番上
      action: 写真と思い出を見る
      tone: accent
    - kind: buttons
      items[2]{label,tone,mark}:
        ＋ 家族を足す,accent,cursor
        印刷する,neutral,
~~~

---

**💐 寄せ書き**
まん中の宛名を、色ちがいの短いことばが囲む。書き手ごとに場所と色が変わる。

~~~toon
ui-mock:
  title: 寄せ書き
  chrome: plain
  theme: light
  parts[3]:
    - kind: columns
      items[3]:
        - parts[3]:
            - kind: card
              title: 7 年間ありがとう！
              note: 青木
              tone: accent
            - kind: bubble
              text: お茶の一声に救われました 🍵
              tone: success
            - kind: card
              title: 釣りの続き、待ってます 🎣
              note: 江口
              tone: info
        - wide: true
          parts[4]:
            - kind: image
              art: 💐
            - kind: text
              text: 石田さんへ
              look: display
            - kind: text
              text: おつかれさまでした
              look: heading
            - kind: text
              text: 総務のみんなより・2026年12月
              look: muted
        - parts[3]:
            - kind: bubble
              text: 引き継ぎ帳は宝物です 📒
              tone: warning
              side: right
            - kind: card
              title: また昼休みに将棋を ♟
              note: 大原
              tone: neutral
            - kind: card
              title: 次の町でもお元気で
              note: 上野
              tone: danger
    - kind: progress
      value: 75
      text: 6 / 8 人が書きました
    - kind: buttons
      items[2]{label,tone,mark}:
        ✎ ことばを書く,accent,cursor
        🎁 色紙にする,neutral,
~~~

---

**💸 送金する**

相手、金額とよく使う額、ひとこと、手数料と残高

~~~toon
ui-mock:
  title: 送金する
  chrome: phone
  window_title: 送金（見本）
  parts[10]:
    - kind: statusbar
      time: "9:41"
      icons[3]: 📶,🛜,🔋
    - kind: appbar
      title: 送る
      leading: ‹
    - kind: rows
      items[1]{text,icon,note}:
        さとう はな,◯,最近
    - kind: field
      text: "¥3,000"
      label: 金額
      invalid: false
    - kind: chip
      text: "¥1,000"
    - kind: chip
      text: "¥3,000"
    - kind: chip
      text: "¥5,000"
    - kind: field
      text: ランチ代です 🍜
      label: メッセージ
      invalid: false
    - kind: stats
      items[2]{label,value}:
        手数料,¥0
        送金後の残高,"¥9,480"
    - kind: buttons
      items[2]{label,tone,mark}:
        やめる,neutral,""
        送る,accent,cursor
~~~

---

**👛 電子マネーのチャージ**

いまの残高、額の選択、支払い元、自動チャージの切り替え

~~~toon
ui-mock:
  title: 電子マネーのチャージ
  chrome: dialog
  window_title: チャージ（見本）
  parts[6]:
    - kind: stats
      items[1]{label,value}:
        いまの残高,¥480
    - kind: tabs
      look: segments
      items[4]: "¥1,000","¥3,000","¥5,000","¥10,000"
      selected: 2
    - kind: select
      text: 支払い元
      items[1]: 銀行口座 ****1234
    - kind: toggle
      text: "残高が ¥1,000 を下回ったら自動でチャージ"
      on: false
    - kind: stats
      items[1]{label,value}:
        チャージ後,"¥3,480"
    - kind: buttons
      items[2]{label,tone,mark}:
        やめる,neutral,""
        チャージする,accent,cursor
~~~

---

**✉ メッセージの一覧**

検索、相手ごとの行と最後の時刻、未読の知らせ

~~~toon
ui-mock:
  title: メッセージの一覧
  chrome: phone
  parts[6]:
    - kind: statusbar
      time: "9:41"
      icons[3]: 📶,🛜,🔋
    - kind: appbar
      title: メッセージ
      actions[1]: ✎
    - kind: input
      text: 検索
      leading: ⌕
    - kind: rows
      items[5]{text,icon,note}:
        家族,👪,いま
        たなか,◯,5 分
        読書会,📚,1 時間
        さとう,◯,昨日
        自転車部,🚲,月曜
    - kind: toast
      text: 未読が 3 件あります
      icon: ●
      tone: info
    - kind: nav
      items[4]{label,icon}:
        連絡先,☺
        トーク,💬
        通話,☎
        設定,⚙
      selected: 2
~~~

---

**📇 連絡先の詳細**

通話・メッセージ・メールのボタン、番号や誕生日の行、切り替え

~~~toon
ui-mock:
  title: 連絡先の詳細
  chrome: phone
  theme: light
  parts[7]:
    - kind: statusbar
      time: "9:41"
      icons[3]: 📶,🛜,🔋
    - kind: appbar
      title: 連絡先
      leading: ‹
      actions[1]: ✎
    - kind: image
      text: さとう はな
      broken: false
      art: 🙂
    - kind: buttons
      items[3]{label,tone,mark}:
        ☎ 通話,accent,""
        💬 メッセージ,neutral,""
        ✉ メール,neutral,""
    - kind: rows
      items[3]{text,icon,note}:
        携帯,☎,090-0000-0000
        メール,✉,hana@example.com
        誕生日,🎂,4 月 12 日
    - kind: toggle
      text: お気に入り
      on: true
    - kind: toggle
      text: この人からの通知を止める
      on: false
~~~

---

**🐤 短文投稿のタイムライン**

おすすめとフォロー中、投稿のカードと反応の数、書くボタン

~~~toon
ui-mock:
  title: 短文投稿のタイムライン
  chrome: phone
  parts[7]:
    - kind: statusbar
      time: "9:41"
      icons[3]: 📶,🛜,🔋
    - kind: appbar
      title: ホーム
      leading: ◯
      actions[1]: ✦
    - kind: tabs
      items[2]: おすすめ,フォロー中
      selected: 1
    - kind: card
      text: 冬の朝は自転車のブレーキが冷たい。
      note: 💬 4　⟲ 12　❤ 98
      title: はな @hana
      tone: neutral
    - kind: card
      text: 今夜 21 時ごろ、東の空に木星が見えます。
      note: 💬 9　⟲ 140　❤ 512
      title: 天文部 @tenmon
      tone: info
    - kind: fab
      icon: ✎
      tone: accent
    - kind: nav
      items[4]{label,icon}:
        "",⌂
        "",⌕
        "",🔔
        "",✉
      selected: 1
~~~

---

**🎬 動画配信のホーム**

大きなおすすめ、再生とマイリスト、続きから見る並び

~~~toon
ui-mock:
  title: 動画配信のホーム
  chrome: phone
  theme: dark
  parts[7]:
    - kind: statusbar
      time: "9:41"
      icons[3]: 📶,🛜,🔋
    - kind: appbar
      title: ホーム
      actions[2]: ⌕,◯
    - kind: image
      text: 港町の探偵　新シーズン配信中
      broken: false
      art: 🎬
    - kind: buttons
      items[2]{label,tone,mark}:
        ▶ 再生,accent,""
        ＋ マイリスト,neutral,""
    - kind: divider
      text: 続きから見る
    - kind: gallery
      columns: 3
      thumb: image
      items[3]{title,note,art,tone}:
        星の記録,残り 12 分,🌌,neutral
        台所の旅,第 4 話,🍳,neutral
        森の音,残り 40 分,🌲,neutral
    - kind: nav
      items[4]{label,icon}:
        ホーム,⌂
        さがす,⌕
        ダウンロード,⇩
        マイページ,◯
      selected: 1
~~~

---

**🧽 家事の分担表**

曜日ごとの当番の表、今週のチェック、回数の合計

~~~toon
ui-mock:
  title: 家事の分担表
  chrome: window
  window_title: わが家の当番
  parts[4]:
    - kind: table
      rows[4]:
        - [4]: 家事,月,水,金
        - [4]: ごみ出し,みょん,はな,みょん
        - [4]: 洗濯,はな,みょん,はな
        - [4]: 風呂掃除,みょん,みょん,はな
    - kind: checklist
      items[3]{text,checked}:
        燃えるごみ（月）,true
        洗濯（月）,true
        風呂掃除（月）,false
    - kind: stats
      items[2]{label,value}:
        みょん,5 回
        はな,4 回
    - kind: toast
      text: 今週は「風呂掃除」が 1 件残っています
      icon: 🧽
      tone: warning
~~~
---
**🔄 サブスクの管理**

契約中のプランと次の請求日、月の合計、解約への入口

~~~toon
ui-mock:
  title: サブスクの管理
  chrome: phone
  theme: dark
  parts[8]:
    - kind: appbar
      leading: ‹
      title: 定期購入
      actions[1]: ＋
    - kind: stats
      items[2]{label,value}:
        毎月の合計,"¥3,460"
        契約中,4件
    - kind: rows
      items[4]{text,icon,note}:
        🎬 えいがの森 ¥980,▶,1/05 更新
        🎵 おとの泉 ¥780,♪,1/12 更新
        ☁ そら保管 200GB ¥400,☁,1/20 更新
        📰 あさ刊デジタル ¥1300,✎,無料期間 あと3日
    - kind: toast
      icon: ⏳
      tone: warning
      text: "あさ刊デジタルは 12/31 から有料になります"
    - kind: divider
      text: 🎬 えいがの森
    - kind: toggle
      text: 更新の3日前に知らせる
      on: true
    - kind: select
      text: プラン
      items[1]: スタンダード（月払い）
    - kind: buttons
      items[2]{label,tone,mark}:
        一時停止,neutral,
        解約する,danger,
~~~
---
**👆 サブスクの管理**

動くところ: 選ぶと数と合計が変わる・スイッチで出し分ける・開け閉めする

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🔁 サブスクの管理
    blocks[5]:
      - type: stats
        items[2]:
          - [2]: 毎月の合計,"¥3,460"
          - [2]: 契約中,4件
      - type: tally
        label: 🔁 続けるサービス
        unit: 円
        note: 外すと、毎月の合計がいくらになるかを試せます。解約はされません
        items[4]{icon,text,note,value,count}:
          🎬,えいがの森,1/05 更新,980,1
          🎵,おとの泉,1/12 更新,780,1
          ☁,そら保管 200GB,1/20 更新,400,1
          📰,あさ刊デジタル,無料期間 あと3日,1300,1
      - type: notice
        tone: warn
        title: ⏳ 無料期間がもうすぐ終わります
        text: "あさ刊デジタルは 12/31 から月 ¥1,300 になります。"
      - type: switch
        label: 🔔 更新の3日前に知らせる
        blocks[1]{type,text}:
          text,更新日の3日前の朝に通知します。
        off[1]{type,text,muted}:
          text,通知しません。更新日はこの画面で確かめられます。,true
      - type: accordion
        one: true
        items[3]{text,note,open}:
          解約するとどうなる？,次の更新日まではそのまま使えます。日割りの返金はありません。,
          一時停止とは？,最長3か月、請求を止められます。保存したものは残ります。,
          年払いに変えると？,月払いより約2か月分お得になります。,
~~~
---
**📆 定期契約の詳細と次回請求**

アカウントの一覧から契約へ移り、更新の状態・年額・次回請求・支払方法を同じカードで確認する見本。金額と日付は架空の表示用で、変更や契約は実行されません。

~~~toon
ui-mock:
  title: 定期契約の詳細と次回請求
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ☰
      title: アカウント
      avatar: 見
      actions[1]: ？
    - kind: text
      text: サブスクリプション
      look: heading
    - kind: rows
      items[2]{text,icon,note}:
        契約を管理,▣,
        サービスを開く,↗,
    - kind: card
      title: みほんクラウド 年間プラン
      text: 次回の請求 20XX/10/1
      note: 展開中 ・ メニュー ⋮
      tone: info
    - kind: text
      text: 定期請求 オン
      look: heading
    - kind: text
      text: ¥9,600 / 年
      look: display
    - kind: pairs
      items[1]{label,value,look}:
        支払い方法,テストカード（見本）,muted
    - kind: buttons
      items[2]{label,tone,mark}:
        支払い方法を変更,accent,
        契約の設定,neutral,
~~~
---
**🎫 クリエイターの支援会員カード**

お知らせ、支援中の件数と並び順、会員証の図、期間・プラン・特典の一覧をまとめる。人物と会員番号は架空の記号です。

~~~toon
ui-mock:
  title: クリエイターの支援会員カード
  chrome: phone
  theme: light
  parts[9]:
    - kind: appbar
      leading: ‹
      title: 支援メンバー
      actions[1]: ☰
    - kind: toast
      icon: ℹ
      tone: info
      text: 会員向けのお知らせがあります
    - kind: select
      text: 1件 支援中
      items[1]: 支援歴が短い順
    - kind: rows
      items[1]{text,icon,note}:
        アトリエ 紺（架空）,◉,見本ID
    - kind: gallery
      columns: 1
      items[1]{title,note,art,tone}:
        支援会員証（見本）,アトリエ 紺 ・ SAMPLE,✦,neutral
    - kind: pairs
      items[2]{label,value,look}:
        支援期間,3か月,
        現在のプラン,おたより,
    - kind: buttons
      items[2]{label,tone,mark}:
        支援実績,neutral,
        プラン変更,neutral,
    - kind: rows
      items[2]{text,icon,note}:
        特典のおたより,✉,見る
        会員限定の特典,★,確認
    - kind: text
      text: 見本 ・ 登録内容を変更
      look: muted
~~~
---
**✉ 応援メッセージの記入とプレビュー**

本文の入力欄、文字数の目安、匿名表示と注意書き、送信前のプレビューを並べた見本。本文も状態も例示で、投稿されません。

~~~toon
ui-mock:
  title: 応援メッセージの記入とプレビュー
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ‹
      title: おたより
      actions[1]: 🔔
    - kind: text
      text: 本文
      look: heading
    - kind: field
      label: 20/50 文字
      text: いつも素敵な作品をありがとうございます。
    - kind: lines
      count: 3
    - kind: text
      text: 読み手に配慮した言葉を選んでください
      look: muted
    - kind: divider
      text: 名前とアイコンの表示
    - kind: checklist
      items[1]{text,checked}:
        匿名で表示する,true
    - kind: buttons
      items[1]{label,tone,mark}:
        プレビュー,accent,
~~~
---
**🗞 ニュースの一覧**

分野のタブ、大きな記事、見出しの並び、ページ送り

~~~toon
ui-mock:
  title: ニュースの一覧
  chrome: browser
  window_title: news.example.com/top
  theme: light
  parts[5]:
    - kind: tabs
      selected: 1
      items[5]: 主要,国内,経済,スポーツ,科学
    - kind: toast
      icon: ⚡
      tone: danger
      text: 速報　みかん市で初雪を観測
    - kind: columns
      items[2]:
        - title: 主要
          wide: true
          parts[2]:
            - kind: card
              title: 新しい市立図書館が来春オープン
              text: 蔵書は30万冊、屋上に読書テラスを設置
              note: 12分前・くらし
              action: 続きを読む
              tone: info
            - kind: rows
              items[4]{text,icon,note}:
                商店街で冬の灯りまつり始まる,🏮,1時間前
                路線バスが新ダイヤへ,🚌,2時間前
                地元チームが3連勝,⚽,3時間前
                流星群は今夜が見ごろ,🌠,5時間前
        - title: ランキング
          parts[2]:
            - kind: pairs
              items[3]{label,value}:
                1 流星群は今夜が見ごろ,"8,204"
                2 図書館が来春オープン,"6,518"
                3 バスが新ダイヤへ,"3,977"
            - kind: chip
              text: "# 冬のイベント"
    - kind: pagination
      count: 5
      selected: 1
    - kind: text
      text: 12月28日（月）9:40 更新
      look: muted
~~~
---
**👆 ニュースの一覧**

動くところ: タブで切り替える

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: 📰 ニュースの一覧
    blocks[3]:
      - type: notice
        tone: warn
        title: ⚡ 速報
        text: みかん市で初雪を観測
      - type: tabs
        tabs[3]:
          - label: 主要
            blocks[2]:
              - type: card
                title: 新しい市立図書館が来春オープン
                text: 蔵書は30万冊、屋上に読書テラスを設置
                note: 12分前・くらし
              - type: list
                items[3]{icon,text,note}:
                  🏮,商店街で冬の灯りまつり始まる,1時間前
                  🚌,路線バスが新ダイヤへ,2時間前
                  🌠,流星群は今夜が見ごろ,5時間前
          - label: スポーツ
            blocks[1]:
              - type: list
                items[2]{icon,text,note}:
                  ⚽,地元チームが3連勝,3時間前
                  🏃,市民マラソンの受付始まる,昨日
          - label: 科学
            blocks[1]:
              - type: list
                items[2]{icon,text,note}:
                  🌠,流星群は今夜が見ごろ,5時間前
                  🔭,天文台が冬の観望会を開催,昨日
      - type: table
        caption: 閲覧ランキング
        headers[3]: 順位,見出し,閲覧
        rows[3]:
          - [3]: "1",流星群は今夜が見ごろ,"8,204"
          - [3]: "2",図書館が来春オープン,"6,518"
          - [3]: "3",バスが新ダイヤへ,"3,977"
~~~
---
**📚 電子書籍の本棚**

続きを読む棒、棚の切り替え、表紙の並び

~~~toon
ui-mock:
  title: 電子書籍の本棚
  chrome: phone
  window_title: 本棚
  theme: light
  parts[8]:
    - kind: statusbar
      time: "22:14"
      icons[2]: 🛜,🔋
    - kind: appbar
      title: 本棚
      actions[2]: 🔍,⇅
    - kind: tabs
      look: segments
      selected: 1
      items[3]: すべて,読みかけ,読了
    - kind: card
      title: 続きを読む　雨の日の喫茶店
      text: 第4章　窓ぎわの席
      note: 残り 約38分
      action: 開く
      tone: accent
    - kind: progress
      text: 雨の日の喫茶店
      value: 62
    - kind: gallery
      columns: 3
      items[6]{title,note,art,tone}:
        雨の日の喫茶店,62%,☕,accent
        星をよむ本,読了,✦,success
        はじめての園芸,18%,🌱,info
        猫と暮らす,未読,🐈,neutral
        山歩き入門,読了,⛰,success
        夜のレシピ,5%,🍲,info
    - kind: chip
      text: ⬇ 端末に保存 4冊
    - kind: nav
      selected: 1
      items[4]{label,icon}:
        本棚,📚
        ストア,🛍
        検索,🔍
        設定,⚙
~~~
---
**👆 電子書籍の本棚**

動くところ: 札で絞り込む

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 📚 電子書籍の本棚
    blocks[3]:
      - type: progress
        label: 続きを読む　雨の日の喫茶店
        value: 62
        maximum: 100
      - type: filter
        label: 棚
        one: true
        tags[3]: 📖 読みかけ,✅ 読了,🆕 未読
        items[6]{icon,text,tags}:
          ☕,雨の日の喫茶店,📖 読みかけ
          ✦,星をよむ本,✅ 読了
          🌱,はじめての園芸,📖 読みかけ
          🐈,猫と暮らす,🆕 未読
          ⛰,山歩き入門,✅ 読了
          🍲,夜のレシピ,📖 読みかけ
      - type: stats
        items[3]:
          - [2]: 蔵書,6
          - [2]: 読了,2
          - [2]: 端末に保存,4
~~~
---
**🎧 ポッドキャスト**

番組の表紙とフォロー、評価、回の一覧、再生中の位置と速さ、巻き戻し・再生・早送り

~~~toon
ui-mock:
  title: ポッドキャスト
  chrome: phone
  theme: dark
  window_title: 番組
  parts[10]:
    - kind: appbar
      title: 番組
      leading: ‹
      actions[2]: ⤴,⋯
    - kind: image
      text: ゆるっと科学ラジオ
      broken: false
      art: 🎙
    - kind: text
      text: 毎週木曜 更新・全48話
      look: muted
    - kind: buttons
      items[2]{label,tone,mark}:
        ＋ フォロー,accent,cursor
        ▶ 最新話,neutral,""
    - kind: rating
      text: 4.5（312件）
      value: 4
    - kind: rows
      items[3]{text,icon,note}:
        "#48 雪の結晶はなぜ六角形",▶,24分
        "#47 眠気と昼ごはん",▶,31分
        "#46 渡り鳥の地図",⬇,28分
    - kind: divider
      text: 再生中
    - kind: slider
      text: "#48　08:12 / 24:05"
      value: 34
    - kind: tabs
      look: segments
      items[4]: 1.0×,1.2×,1.5×,2.0×
      selected: 2
    - kind: buttons
      items[3]{label,tone,mark}:
        ↺15,neutral,""
        ⏸,accent,""
        1.2倍,neutral,""
~~~
---
**🖼 写真の一覧**

日・月・年の切り替え、日付と場所ごとの写真の並び、月ごとの小さな升目、バックアップの知らせ

~~~toon
ui-mock:
  title: 写真の一覧
  chrome: phone
  theme: light
  window_title: 写真
  parts[8]:
    - kind: appbar
      title: 写真
      actions[2]: 🔍,☑
    - kind: tabs
      look: segments
      items[3]: 日,月,年
      selected: 1
    - kind: divider
      text: 12月27日・みなと公園
    - kind: gallery
      columns: 4
      thumb: image
      items[8]{title,note,art,tone}:
        波,"",🌊,neutral
        ヨット,"",⛵,neutral
        かもめ,"",🐦,neutral
        夕焼け,☆,🌅,accent
        おにぎり,"",🍙,neutral
        散歩,"",🐕,neutral
        動画,"▶ 0:12",🎞,info
        月,"",🌙,neutral
    - kind: divider
      text: 2026年12月（12 枚）
    - kind: cells
      rows[3]:
        - [4]: 🎄,🍰,⛄,🎂
        - [4]: 🐈,🌃,🍜,🎁
        - [4]: 🌅,🚉,🧣,☕
      header: false
      chosen[2]: 🎄,🍰
      off: []
      tones: []
    - kind: toast
      text: 12枚をバックアップしました
      icon: ☁
      tone: info
    - kind: nav
      items[4]{label,icon}:
        写真,🖼
        アルバム,▦
        思い出,✦
        検索,🔍
      selected: 1
~~~
---
**⏳ ストーリーの閲覧**

上の区切られた進み、投稿者と消えるまでの時間、写真、場所とタグ、返信の欄、すぐ押せる反応

~~~toon
ui-mock:
  title: ストーリーの閲覧
  chrome: phone
  theme: dark
  parts[8]:
    - kind: canvas
      text: 3枚中 2枚目
      tone: neutral
      lines[1]: ━━━━━━━━━━━━  ━━━━━━──────  ────────────
    - kind: appbar
      title: ぺんぎん食堂
      avatar: 🐧
      actions[2]: ⏸,✕
    - kind: text
      text: 5時間前・あと19時間で消えます
      look: muted
    - kind: image
      text: 本日のまかない　味噌バターコーン
      broken: false
      art: 🍜
    - kind: chip
      text: 📍 みかん町
      on: false
    - kind: chip
      text: "# 今日のごはん"
      on: false
    - kind: input
      text: メッセージを送信
      trailing: ❤
    - kind: buttons
      items[3]{label,tone,mark}:
        😍,neutral,""
        👏,neutral,""
        🔥,neutral,""
~~~
---
**📡 ライブ配信**

LIVE の印・視聴者数・経過時間、映像、流れるコメントと配信者の返事、贈り物の知らせ、コメントの欄

~~~toon
ui-mock:
  title: ライブ配信
  chrome: phone
  theme: dark
  parts[10]:
    - kind: appbar
      title: 夜ふかし弾き語り
      avatar: 🎸
      actions[2]: ⤴,✕
    - kind: chip
      text: 🔴 LIVE
      on: false
    - kind: chip
      text: "👁 1,284"
      on: false
    - kind: chip
      text: "⏱ 42:10"
      on: false
    - kind: image
      text: リクエスト曲を演奏中
      broken: false
      art: 🎤
    - kind: bubble
      text: 音がきれい！
      side: left
    - kind: bubble
      text: 次は冬の曲をお願いします
      reaction: 👍
      side: left
    - kind: bubble
      text: ありがとう！次は冬の曲をやります
      side: right
      tone: accent
    - kind: toast
      text: そらまめ さんが 花束 を贈りました
      icon: 🎁
      tone: accent
    - kind: input
      text: コメントする
      leading: 💬
      trailing: 🎁
~~~
---
**📊 投票のダイアログ**

1 つの質問と選択肢、いまの結果の棒、投票のボタン

~~~toon
ui-mock:
  title: 投票のダイアログ
  chrome: dialog
  window_title: みんなの投票
  theme: light
  parts[7]:
    - kind: text
      text: 忘年会の料理、どれがいい？
      look: heading
    - kind: text
      text: 1つ選択・あと2日・84人が投票
      look: muted
    - kind: radio
      selected: 2
      items[4]: 🍲 鍋,🍣 すし,🍕 ピザ,🥗 おまかせ
    - kind: divider
      text: 途中経過
    - kind: bars
      items[4]{label,value,note,tone}:
        🍲 鍋,45,38票,success
        🍣 すし,30,25票,accent
        🍕 ピザ,17,14票,
        🥗 おまかせ,8,7票,
    - kind: toggle
      text: 名前を出さずに投票
      on: true
    - kind: buttons
      items[2]{label,tone,mark}:
        あとで,neutral,
        投票する,accent,cursor
~~~
---
**👆 投票のダイアログ**

動くところ: 選ぶと数と合計が変わる・スイッチで出し分ける・確認を開く

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🗳 投票
    blocks[5]:
      - type: card
        title: 忘年会の料理、どれがいい？
        text: 1つ選択・あと2日・84人が投票
      - type: tally
        label: 🗳 1つ選ぶ
        unit: 票
        one: true
        note: 選びなおせます。票は送られません
        items[4]{icon,text,value,count}:
          🍲,鍋,1,
          🍣,すし,1,1
          🍕,ピザ,1,
          🥗,おまかせ,1,
      - type: switch
        label: 📊 途中経過を見る
        blocks[4]{type,label,value,maximum}:
          progress,🍲 鍋,38,84
          progress,🍣 すし,25,84
          progress,🍕 ピザ,14,84
          progress,🥗 おまかせ,7,84
        off[1]{type,text,muted}:
          text,投票すると途中経過が見られます。,true
      - type: tally
        label: 📅 行ける日を選ぶ（いくつでも）
        unit: 日
        look: cells
        columns: 3
        items[3]{text,note,value,count}:
          12/29（火）,,1,1
          12/30（水）,,1,
          1/8（金）,新年会に変更,1,
      - type: dialog
        label: ℹ️ 投票のきまり
        title: 投票のきまり
        note: 投票は1人1回です。締め切りまでは選びなおせます。結果は締め切り後に全員へ公開されます。
~~~
---
**🎨 画像生成の作成画面**

指示の欄、作風と大きさ、細かさのスライダー、4 枚の結果

~~~toon
ui-mock:
  title: 画像生成の作成画面
  chrome: window
  window_title: おえかきAI
  theme: dark
  parts[2]:
    - kind: columns
      items[2]:
        - title: 指示
          parts[4]:
            - kind: field
              label: どんな絵を作りますか
              text: 雪の森を歩く白いきつね、水彩、朝の光
              note: 入れたくないもの　文字、枠
            - kind: select
              text: 画風・大きさ
              items[3]: 水彩,正方形,4枚
            - kind: slider
              text: 細かさ
              value: 72
            - kind: buttons
              items[2]{label,tone,mark}:
                🎲 おまかせ,neutral,
                ✨ 生成する,accent,cursor
        - title: 今回の4枚
          wide: true
          parts[4]:
            - kind: progress
              text: 生成中　3 / 4 枚
              value: 75
            - kind: gallery
              columns: 2
              items[4]{title,note,art,tone}:
                案1,完了,🦊,success
                案2,完了,🌲,success
                案3,完了,❄,success
                案4,生成中,…,neutral
            - kind: chip
              text: ⬇ 保存
            - kind: chip
              text: ⤢ 高画質にする
    - kind: text
      text: 今月の残り 46 回・生成した絵はAI生成と表示されます
      look: muted
~~~
---
**👆 画像生成の作成画面**

動くところ: タブで切り替える・横に送る

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 🎨 画像生成の作成画面
    blocks[4]:
      - type: card
        title: 📝 指示
        text: 雪の森を歩く白いきつね、水彩、朝の光
        note: 入れたくないもの　文字、枠
      - type: progress
        label: 生成中
        value: 3
        maximum: 4
      - type: tabs
        look: segments
        tabs[2]:
          - label: ✨ 今回の4枚
            blocks[1]:
              - type: gallery
                label: 今回の4枚
                items[4]{art,title,note}:
                  🦊,案1,完了
                  🌲,案2,完了
                  ❄,案3,完了
                  …,案4,生成中
          - label: 🕘 履歴
            blocks[1]:
              - type: list
                items[3]{icon,text,note}:
                  🌊,夏の海と灯台、切り絵,昨日
                  🐈,窓辺でねむる猫、色えんぴつ,12/25
                  🏔,夕焼けの山なみ、油絵,12/20
      - type: kv
        rows[3]:
          - [2]: 画風,水彩
          - [2]: 大きさ,正方形
          - [2]: 今月の残り,46回
~~~
---
**🎬 動画編集のタイムライン**

プレビュー、再生の操作、再生位置のある複数の帯

~~~toon
ui-mock:
  title: 動画編集のタイムライン
  chrome: window
  window_title: 旅のまとめ.proj ― 動画編集
  theme: dark
  parts[7]:
    - kind: tabs
      selected: 2
      items[4]: 素材,編集,文字,書き出し
    - kind: columns
      items[2]:
        - title: 素材
          parts[1]:
            - kind: rows
              items[3]{text,icon,note}:
                出発.mp4,🎞,0:09
                海辺.mp4,🎞,0:10
                夕食.jpg,🖼,0:05
        - title: プレビュー
          wide: true
          parts[2]:
            - kind: image
              art: 🎬
              text: 00:07 / 00:24
            - kind: buttons
              items[3]{label,tone,mark}:
                ⏮,neutral,
                ▶,accent,cursor
                ✂ 分割,neutral,
    - kind: bars
      items[8]{label,from,value,note,tone}:
        文字 題名,12,21,3〜8秒,info
        文字 おわり,88,12,21〜24秒,info
        映像 出発,0,38,0〜9秒,accent
        映像 海辺,38,41,9〜19秒,accent
        映像 夕食,79,21,19〜24秒,accent
        BGM 冬の朝,0,100,0〜24秒,success
        声 語り1,12,25,3〜9秒,warning
        声 語り2,54,25,13〜19秒,warning
    - kind: text
      text: 左端が0秒、右端が24秒。再生ヘッドは 7秒（出発の途中）
      look: muted
    - kind: slider
      text: 拡大
      value: 40
    - kind: toggle
      text: クリップを吸着
      on: true
    - kind: toast
      icon: 💾
      tone: success
      text: 自動保存しました
~~~
---
**👆 動画編集のタイムライン**

動くところ: 手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 🎬 動画編集のタイムライン
    blocks[3]:
      - type: media-timeline
        label: 旅のまとめ
        duration_us: 24000000
        position_us: 7000000
        tracks[4]:
          - id: title
            label: 文字
            clips[2]{id,label,start_us,duration_us}:
              t1,題名,3000000,5000000
              t2,おわり,21000000,3000000
          - id: video
            label: 映像
            clips[3]{id,label,start_us,duration_us}:
              v1,出発,0,9000000
              v2,海辺,9000000,10000000
              v3,夕食,19000000,5000000
          - id: bgm
            label: BGM
            clips[1]{id,label,start_us,duration_us}:
              b1,冬の朝,0,24000000
          - id: voice
            label: 声
            clips[2]{id,label,start_us,duration_us}:
              n1,語り1,3000000,6000000
              n2,語り2,13000000,6000000
      - type: list
        items[3]{icon,text,note}:
          🎞,出発.mp4,0:09
          🎞,海辺.mp4,0:10
          🖼,夕食.jpg,0:05
      - type: stepper
        label: 仕上げまで
        current: 2
        steps[4]{label,note}:
          素材,3本を読みこみ
          編集,並べて切る
          文字,題名を入れる
          書き出し,動画ファイルにする
~~~
---
**💬 コメント欄**

件数と並び順、いいねつきの返信の連なり、固定されたコメント、入力の欄

~~~toon
ui-mock:
  title: コメント欄
  chrome: phone
  window_title: コメント
  theme: light
  parts[9]:
    - kind: appbar
      leading: ⌄
      title: コメント 128
      actions[1]: ⇅
    - kind: tabs
      look: segments
      selected: 1
      items[2]: 人気順,新着順
    - kind: toast
      icon: 📌
      tone: info
      text: 投稿者が固定：レシピは概要欄にあります
    - kind: bubble
      text: 焼き色がきれい！オーブンは何度ですか？
      side: left
      reaction: ❤
    - kind: bubble
      text: 180度で25分です。ありがとう！
      side: right
      tone: accent
    - kind: bubble
      text: 週末に作ってみます
      side: left
    - kind: accordion
      items[1]{text,open}:
        返信 6件を表示,false
    - kind: chip
      text: 🚩 報告
    - kind: input
      leading: 🙂
      text: コメントを追加
      trailing: ➤
~~~
---
**👆 コメント欄**

動くところ: タブで切り替える・開け閉めする

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 💬 コメント欄
    blocks[3]:
      - type: notice
        tone: info
        title: 📌 投稿者が固定
        text: レシピは概要欄にあります。
      - type: tabs
        look: segments
        tabs[2]:
          - label: 🔥 人気順
            blocks[2]:
              - type: bubbles
                items[3]{who,text,side,reaction}:
                  もなか,焼き色がきれい！オーブンは何度ですか？,,❤️
                  投稿者,180度で25分です。ありがとう！,right,
                  くるみ,週末に作ってみます,,
              - type: accordion
                items[1]{text,note,open}:
                  返信 6件を表示,バターは無塩ですか？／型は18cmで合っていますか？／冷凍できますか？ ほか,
          - label: 🕘 新着順
            blocks[1]:
              - type: bubbles
                items[3]{who,text,side,reaction}:
                  あずき,いま見ました。おいしそう,,
                  くるみ,週末に作ってみます,,
                  もなか,焼き色がきれい！オーブンは何度ですか？,,❤️
      - type: stats
        items[2]:
          - [2]: コメント,128
          - [2]: いいね,"1,902"
~~~
---
**📣 イベント告知ページ**

大きな帯、日時・場所・参加費、残り日数、進行表、申し込みのボタン

~~~toon
ui-mock:
  title: イベント告知ページ
  chrome: browser
  window_title: event.example.com/winter-market
  theme: light
  parts[10]:
    - kind: image
      art: 🎪
      text: みかん町　冬の手づくり市
    - kind: chip
      text: 参加無料
    - kind: chip
      text: 雨天決行
    - kind: text
      text: あと19日
      look: display
    - kind: rows
      items[3]{text,icon,note}:
        "1月16日（土）10:00〜16:00",📅,
        みかん町 中央広場,📍,駅から徒歩8分
        出店 42・ワークショップ 5,🛍,
    - kind: stats
      items[2]{label,value}:
        参加予定,"312"
        残り席,"24"
    - kind: timeline
      items[4]{time,text,note}:
        "10:00",開場・朝市,広場
        "13:00",リース作り教室,テントA・材料費 800円
        "15:00",弾き語りライブ,ステージ
        "16:00",閉場,
    - kind: accordion
      items[2]{text,open}:
        持ち物・注意,false
        よくある質問,false
    - kind: progress
      text: ワークショップの申し込み 26 / 50
      value: 52
    - kind: buttons
      items[2]{label,tone,mark}:
        📅 予定に追加,neutral,
        参加を申し込む,accent,cursor
~~~
---
**👆 イベント告知ページ**

動くところ: 選ぶと数と合計が変わる・開け閉めする・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: 🎪 イベント告知ページ
    blocks[7]:
      - type: card
        title: みかん町　冬の手づくり市
        text: 手づくりの品と、あたたかい食べものがならぶ1日です。
        note: 参加無料・雨天決行
      - type: kv
        rows[3]:
          - [2]: 📅 日時,1月16日（土）10:00〜16:00
          - [2]: 📍 場所,みかん町 中央広場（駅から徒歩8分）
          - [2]: 🛍 規模,出店 42・ワークショップ 5
      - type: stats
        items[3]:
          - [2]: 開催まで,19日
          - [2]: 参加予定,312
          - [2]: 残り席,24
      - type: stepper
        look: timeline
        label: 当日の流れ
        steps[4]{time,label,note}:
          "10:00",🧺 開場・朝市,広場
          "13:00",🎄 リース作り教室,テントA
          "15:00",🎸 弾き語りライブ,ステージ
          "16:00",👋 閉場,
      - type: tally
        label: 🎨 ワークショップを選ぶ
        unit: 円
        note: 材料費の見本です。人数を選ぶと合計が変わります。申し込みは送られません
        items[5]{icon,text,note,value,most,count,off}:
          🎄,リース作り,13:00 テントA,800,4,2,
          🕯,ろうそく作り,11:00 テントB,600,4,,
          🧶,指あみのマフラー,14:00 テントB,500,4,,
          🍪,クッキーの絵付け,11:30 テントA・満席,400,,,true
          🪵,木のスプーンけずり,10:30 テントC,900,2,,
      - type: accordion
        one: true
        items[2]{text,note,open}:
          持ち物・注意,あたたかい服装でお越しください。買い物ぶくろがあると便利です。,
          よくある質問,駐車場はありません。ベビーカーでも入れます。,
      - type: progress
        label: ワークショップの申し込み
        value: 26
        maximum: 50
~~~
---
**📔 日記の入力**

付箋の上に、日付、気分の行、手書きの文、写真

~~~toon
ui-mock:
  title: 日記の入力
  chrome: note
  parts[6]:
    - kind: text
      text: 12月28日（月）くもり
      look: heading
    - kind: cells
      look: keys
      rows[1]:
        - [4]: 😄 よい,😐 ふつう,🙁 いまいち,😴 ねむい
      chosen[1]: 😄 よい
    - kind: text
      text: 大掃除の一日目。窓をふいたら部屋が明るくなった。
    - kind: lines
      count: 4
    - kind: image
      art: 🪟
      text: ぴかぴかの窓
    - kind: text
      text: 328文字 ・ 下書きを保存しました
      look: muted
~~~
---
**🪴 植物の水やり**

鉢ごとのカード、土の湿り気、知らせの切り替え

~~~toon
ui-mock:
  title: 植物の水やり
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ☰
      title: わたしの鉢
      actions[1]: 🔍
    - kind: select
      text: 置き場所
      items[2]: 窓ぎわ,すべての鉢
    - kind: gallery
      columns: 2
      items[4]{title,note,art,tone}:
        モンステラ,きょう水やり,🪴,warning
        サボテン,あと12日,🌵,success
        バジル,あと1日,🌿,info
        シクラメン,きょう水やり,🌸,warning
    - kind: bars
      items[4]{label,value,note,tone}:
        🪴 モンステラ,22,かわき気味,danger
        🌸 シクラメン,28,かわき気味,warning
        🌿 バジル,46,あと1日,info
        🌵 サボテン,70,あと12日,success
    - kind: toggle
      text: 朝8時に知らせる
      on: true
    - kind: buttons
      items[2]{label,tone,mark}:
        💧 水をあげた,accent,cursor
        あとで,neutral,
    - kind: fab
      icon: ＋
      label: 鉢を足す
      tone: accent
~~~
---
**👆 植物の水やり**

動くところ: 札で絞り込む・スイッチで出し分ける・印を付ける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🪴 植物の水やり
    blocks[7]:
      - type: filter
        label: いつ水やり？
        one: true
        tags[3]: 💧 きょう,🌤 あした,🗓 来週より先
        items[4]{icon,text,tags}:
          🪴,モンステラ,💧 きょう
          🌸,シクラメン,💧 きょう
          🌿,バジル,🌤 あした
          🌵,サボテン,🗓 来週より先
      - type: progress
        shape: tank
        label: モンステラの土の水分
        value: 22
        maximum: 100
      - type: progress
        label: シクラメンの土の水分
        value: 28
        maximum: 100
      - type: progress
        label: バジルの土の水分
        value: 46
        maximum: 100
      - type: progress
        label: サボテンの土の水分
        value: 70
        maximum: 100
      - type: switch
        label: 🔔 朝8時に知らせる
        blocks[1]{type,text}:
          text,水やりの日の朝8時に知らせます。
        off[1]{type,text,muted}:
          text,お知らせはオフです。,true
      - type: checklist
        title: きょうの水やり
        items[2]{text,checked,note}:
          モンステラ,,コップ1杯
          シクラメン,,受け皿から
~~~
---
**📈 株価ボード（架空の銘柄）**

お気に入りなどのタブ、指数のタイル、銘柄の表、その日の値動きの線、期間の切り替え。銘柄も数字も架空

~~~toon
ui-mock:
  title: 株価ボード（架空の銘柄）
  chrome: window
  theme: dark
  window_title: かぶ板 — お気に入り
  parts[6]:
    - kind: tabs
      items[4]: お気に入り,値上がり,値下がり,出来高
      selected: 1
    - kind: stats
      items[3]{label,value}:
        みかん平均,"28,410"
        前日比,+0.42%
        出来高,12.6億株
    - kind: cells
      rows[5]:
        - [4]: 銘柄,現在値,前日比,出来高
        - [4]: 9901 みかん電機,"1,248",▲ 12,82万
        - [4]: 9902 あおぞら食品,"3,015",▼ 40,31万
        - [4]: 9903 こもれび運輸,"862",▲ 3,120万
        - [4]: 9904 ひだまり薬局,"2,430",— 0,18万
      header: true
      chosen[1]: 9901 みかん電機
      off: []
      tones[3]{cell,tone}:
        ▲ 12,success
        ▲ 3,success
        ▼ 40,danger
      look: grid
    - kind: canvas
      text: 9901 みかん電機（きょうの動き）
      tone: info
      lines[6]: 1260 |            ╭─╮,1250 |      ╭─╮  ╭╯ ╰╮       ╭──,1240 |  ╭───╯ ╰──╯    ╰─╮  ╭─╯,1230 |──╯                ╰──╯,"     +------+------+------+-----","     9:00   11:30  12:30  15:00"
    - kind: tabs
      look: segments
      items[4]: 1日,1週,1か月,1年
      selected: 1
    - kind: text
      text: 表示はすべて架空の見本です。20分おくれの値として描いています。
      look: muted
~~~
---
**👆 株価ボード（架空の銘柄）**

動くところ: タブで切り替える

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 📈 株価ボード（架空の銘柄）
    blocks[3]:
      - type: stats
        items[3]:
          - [2]: みかん平均,"28,410"
          - [2]: 前日比,+0.42%
          - [2]: 出来高,12.6億株
      - type: tabs
        tabs[3]:
          - label: お気に入り
            blocks[1]:
              - type: table
                headers[4]: 銘柄,現在値,前日比,出来高
                rows[4]:
                  - [4]: 9901 みかん電機,"1,248",▲ 12,82万
                  - [4]: 9902 あおぞら食品,"3,015",▼ 40,31万
                  - [4]: 9903 こもれび運輸,"862",▲ 3,120万
                  - [4]: 9904 ひだまり薬局,"2,430",— 0,18万
          - label: 値上がり
            blocks[1]:
              - type: table
                headers[3]: 銘柄,現在値,前日比
                rows[2]:
                  - [3]: 9901 みかん電機,"1,248",▲ 12
                  - [3]: 9903 こもれび運輸,"862",▲ 3
          - label: 値下がり
            blocks[1]:
              - type: table
                headers[3]: 銘柄,現在値,前日比
                rows[1]:
                  - [3]: 9902 あおぞら食品,"3,015",▼ 40
      - type: text
        text: 表示はすべて架空の見本です。
        muted: true
~~~
---
**💱 為替レートの換算**

金額の欄、通貨の組、レートの表、数字のボタン

~~~toon
ui-mock:
  title: 為替レートの換算
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ‹
      title: 換算
      actions[1]: ↻
    - kind: select
      text: 通貨
      items[2]: 円 → ドル,手数料なし
    - kind: field
      label: 金額（円）
      text: "10,000"
      note: 1ドル = 150.00円（見本のレート）
    - kind: text
      text: 66.67 ドル
      look: display
    - kind: table
      rows[4]:
        - [3]: 通貨,1単位,前日比
        - [3]: ドル,150.00円,"+0.20"
        - [3]: ユーロ,165.00円,"-0.35"
        - [3]: ポンド,190.00円,"+0.10"
    - kind: cells
      look: keys
      rows[4]:
        - [4]: 7,8,9,⌫
        - [4]: 4,5,6,C
        - [4]: 1,2,3,⇅
        - [4]: 0,"00",.,換算
      tones[1]{cell,tone}:
        換算,accent
    - kind: text
      text: レートは架空の見本です
      look: muted
~~~
---
**👆 為替レートの換算**

動くところ: 選ぶと数と合計が変わる・タブで切り替える

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 💱 為替レートの換算
    blocks[4]:
      - type: tally
        label: 💱 外貨をいくら受け取るか
        unit: 円
        note: 数を足すと、払う円の合計が変わります。レートは架空の見本で、両替はされません
        items[3]{icon,text,note,value,most,count}:
          💵,10ドル,1ドル = 150.00円,1500,9,6
          💶,10ユーロ,1ユーロ = 165.00円,1650,9,
          💷,10ポンド,1ポンド = 190.00円,1900,9,
      - type: text
        text: 下は 10,000円を換算した見本です。通貨を選びます。
      - type: tabs
        look: select
        tabs[3]:
          - label: 円 → ドル
            blocks[1]:
              - type: kv
                rows[3]:
                  - [2]: 見本のレート,1ドル = 150.00円
                  - [2]: 金額,"10,000円"
                  - [2]: 結果,66.67 ドル
          - label: 円 → ユーロ
            blocks[1]:
              - type: kv
                rows[3]:
                  - [2]: 見本のレート,1ユーロ = 165.00円
                  - [2]: 金額,"10,000円"
                  - [2]: 結果,60.61 ユーロ
          - label: 円 → ポンド
            blocks[1]:
              - type: kv
                rows[3]:
                  - [2]: 見本のレート,1ポンド = 190.00円
                  - [2]: 金額,"10,000円"
                  - [2]: 結果,52.63 ポンド
      - type: text
        text: レートは架空の見本です。
        muted: true
~~~
---
**☂ 保険の契約一覧**

パンくず、契約ごとの折りたたみ、支払いの表、ページ送り

~~~toon
ui-mock:
  title: 保険の契約一覧
  chrome: browser
  window_title: member.example.com/policies
  theme: light
  parts[7]:
    - kind: breadcrumb
      items[3]: マイページ,ご契約,一覧
    - kind: text
      text: ご契約の一覧（3件）
      look: heading
    - kind: accordion
      items[3]{text,open}:
        自動車のほけん ・ 契約中,true
        火災のほけん ・ 契約中,false
        旅行のほけん ・ 満了,false
    - kind: pairs
      items[5]{label,value,look}:
        証券番号,A-000-0000,
        保険期間,2027/03/31 まで（1年）,
        払込の方法,口座振替・月払い,muted
        次の払込日,2027/01/27,
        次の払込額,"4,980円",total
    - kind: toast
      icon: 🔔
      tone: warning
      text: 更新のご案内が1件あります
    - kind: buttons
      items[3]{label,tone,mark}:
        証券を表示,accent,
        住所の変更,neutral,
        問い合わせ,neutral,
    - kind: pagination
      count: 2
      selected: 1
~~~
---
**👆 保険の契約一覧**

動くところ: 開け閉めする・確認を開く

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: 🛡 保険の契約一覧
    blocks[5]:
      - type: breadcrumb
        items[3]{label,href}:
          マイページ,"#"
          ご契約,"#"
          一覧,""
      - type: notice
        tone: warn
        title: お知らせ
        text: 更新のご案内が1件あります。
      - type: accordion
        one: true
        items[3]{text,note,open}:
          自動車のほけん ・ 契約中,証券番号 A-000-0000。期間は 2027/03/31 まで。次の払込は 2027/01/27 の口座振替です。,true
          火災のほけん ・ 契約中,証券番号 B-000-0000。期間は 2030/09/30 まで。5年分を払込済みです。,
          旅行のほけん ・ 満了,証券番号 C-000-0000。2026/08/20 に満了しました。,
      - type: kv
        rows[4]:
          - [2]: 証券番号,A-000-0000
          - [2]: 保険期間,2027/03/31 まで（1年）
          - [2]: 次の払込日,2027/01/27（口座振替）
          - [2]: 次の払込額,"4,980円"
      - type: dialog
        label: 📄 証券を表示
        title: 自動車のほけん
        note: 証券番号 A-000-0000 ・ 保険期間 2026/04/01 〜 2027/03/31（見本）
~~~
---
**🎁 寄付の申し込み**

決まった額、1 回・毎月の切り替え、名前の欄、匿名の切り替え

~~~toon
ui-mock:
  title: 寄付の申し込み
  chrome: dialog
  window_title: 図書館の本を増やす
  theme: light
  parts[8]:
    - kind: progress
      text: 目標 100万円のうち 64万円
      value: 64
    - kind: tabs
      look: segments
      selected: 1
      items[2]: 今回だけ,毎月
    - kind: cells
      look: keys
      rows[1]:
        - [4]: "1,000円","3,000円","5,000円",金額を書く
      chosen[1]: "3,000円"
    - kind: field
      label: お名前（芳名帳にのせる名前）
      text: 山田 はな
      note: 30文字まで
    - kind: toggle
      text: 名前をのせない
      on: false
    - kind: checklist
      items[1]{text,checked}:
        受領証をメールで受け取る,true
    - kind: pairs
      items[2]{label,value,look}:
        絵本が2冊ふえます,今回だけ,muted
        寄付する金額,"3,000円",total
    - kind: buttons
      items[2]{label,tone,mark}:
        やめる,neutral,
        確認へ進む,accent,cursor
~~~
---
**👆 寄付の申し込み**

動くところ: 選ぶと数と合計が変わる・スイッチで出し分ける・印を付ける

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 📚 寄付の申し込み
    blocks[4]:
      - type: progress
        label: 目標 100万円のうち 64万円
        value: 64
        maximum: 100
      - type: tally
        label: 🎁 寄付する口数
        unit: 円
        note: 口数を足すと合計が変わります。見本なので、申し込みは送られません
        items[3]{icon,text,note,value,most,count}:
          📗,"1,000円の口",文庫本が1冊,1000,9,
          📚,"3,000円の口",絵本が2冊,3000,9,1
          🗄,"5,000円の口",図鑑が1冊,5000,9,
      - type: switch
        label: 🙈 名前をのせない
        on: false
        blocks[1]{type,text,muted}:
          text,芳名帳には「匿名」とのります。,true
        off[1]{type,text}:
          text,芳名帳に「山田 はな」とのります。
      - type: checklist
        title: 受け取るもの
        items[2]{text,checked,note}:
          受領証をメールで受け取る,true,
          活動の報告を年に1回受け取る,,
~~~
---
**👧 子どもの見守り**

小さな地図、着いた記録、到着の知らせの切り替え、電話のボタン

~~~toon
ui-mock:
  title: 子どもの見守り
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ‹
      title: はるとのいま
      avatar: は
      actions[1]: ⚙
    - kind: image
      lines[5]:
        - [4]: 0,60,160,60
        - [4]: 0,24,160,24
        - [4]: 48,0,48,80
        - [4]: 120,0,120,80
        - [8]: 20,60,48,60,48,24,104,24
      dots[3]:
        - [3]: 20,60,4
        - [3]: 104,24,7
        - [3]: 120,24,4
      labels[5]{x,y,text}:
        20,71,学校
        92,70,公園
        20,10,いえ
        134,12,塾
        100,38,はると
      text: いまの場所 ・ 2分前
    - kind: timeline
      items[4]{time,text,note,state}:
        "07:48",いえを出ました,,done
        "08:05",学校に着きました,,done
        "15:32",学校を出ました,塾へ向かっています,now
        "16:00",塾に着く予定,,todo
    - kind: toggle
      text: 塾に着いたら知らせる
      on: true
    - kind: progress
      text: 端末の電池
      value: 68
    - kind: buttons
      items[2]{label,tone,mark}:
        📞 電話する,accent,
        💬 メッセージ,neutral,
    - kind: toast
      icon: 📍
      tone: success
      text: 塾の近くにいます
~~~
---
**👆 子どもの見守り**

動くところ: スイッチで出し分ける・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 📍 子どもの見守り
    blocks[4]:
      - type: notice
        tone: info
        title: いまの場所
        text: 塾の近くにいます（2分前）。
      - type: stepper
        look: timeline
        label: きょうの足どり
        current: 3
        steps[4]{time,label,note}:
          "07:48",🏠 いえを出ました,
          "08:05",🏫 学校に着きました,
          "15:32",🏫 学校を出ました,塾へ向かっています
          "16:00",📚 塾に着く予定,
      - type: switch
        label: 🔔 塾に着いたら知らせる
        blocks[1]{type,text}:
          text,塾に着いたら家族に知らせます。
        off[1]{type,text,muted}:
          text,到着のお知らせはオフです。,true
      - type: progress
        label: 端末の電池
        value: 68
        maximum: 100
~~~
:::
::::

## 🫙 どのアプリにもある画面

- 👆 ブラウザーの近道さがし・クッキーを切ると何が変わる・同じ一覧の4つの状態・ページが見つからない（404）・検索結果・パスワード管理・アップデートの案内
- 🖼 空の本棚・検索結果なし・ページが見つからない（404）・通信できない・読み込み中の骨組み・工事中のお知らせ・マイクの使用許可・クッキーの選択・確認コードの入力（見本）・腕時計の更新中・アップロードの進み具合・ごみ箱と元に戻す・完全に削除する確認・書きかけの続き・入力エラーのまとめ・絞り込みの引き出し・期間の選択・キーボードの近道・通知の届け方・版の比較・印刷の設定・満足度のひと押し・よくある質問・ランディングページ・お問い合わせフォーム・会員登録の完了・利用規約の同意・検索結果・パスワード管理・読み込み中のスケルトン・アップデートの案内・設定のグループ一覧と下部検索

::::details 🫙 どのアプリにもある画面（絵 32・動く版 7）
:::samples 🫙 どのアプリにもある画面（絵 32・動く版 7）
**👆 ブラウザーの近道さがし**

札を1つ押すと、その用途のキーだけが残り、件数も変わる

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: ⌨️ キーの早見（見本）
    blocks[2]:
      - type: filter
        label: したいこと
        one: true
        tags[5]: 移る,書く,直す,見る,残す
        items[16]{icon,text,note,value,tags}:
          🔍,ページの中を探す,,Ctrl F,移る|見る
          📍,住所の欄へ移る,そのまま打てる,Ctrl L,移る
          ➡️,次のタブへ,,Ctrl Tab,移る
          ➕,新しいタブを開く,,Ctrl T,移る
          📋,写しを取る,先に範囲を選ぶ,Ctrl C,書く
          📌,貼り付ける,,Ctrl V,書く
          🧹,文字だけを貼る,色や大きさを持ち込まない,Ctrl Shift V,書く
          🔲,全部を選ぶ,,Ctrl A,書く
          ↩️,1つ前に戻す,,Ctrl Z,直す
          🗂️,閉じたタブを開き直す,続けて押すと順に戻る,Ctrl Shift T,直す|移る
          🔄,読み込み直す,,Ctrl R,直す|見る
          🔎,大きくする,,Ctrl ＋,見る
          🔬,小さくする,,Ctrl −,見る
          🎯,元の大きさに戻す,,Ctrl 0,見る|直す
          💾,ページを保存する,,Ctrl S,残す
          🖨️,印刷・PDFにする,,Ctrl P,残す
      - type: text
        muted: true
        text: Windows の多くのブラウザーで使える組み合わせ。Mac では多くが Ctrl の代わりに ⌘。
~~~

---

**👆 クッキーを切ると何が変わる**

切り替えると、覚えられるものと、切ったときの困りごとが入れ替わる

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🍪 港の台所だより（見本）
    blocks[5]:
      - type: notice
        title: 必須は切れません
        text: 買い物かごの中身を、買い終わるまで覚えます
      - type: switch
        label: 🔠 好みの記憶
        blocks[1]:
          - type: kv
            rows[3]:
              - [2]: 覚えるもの,文字の大きさ・地域
              - [2]: 渡す先,なし（この店だけ）
              - [2]: 残る長さ,6か月
        off[1]:
          - type: list
            items[2]{icon,text,note}:
              ↺,開くたびに選び直す,文字は標準の大きさ
              ✓,記事はすべて読める,
      - type: switch
        label: 📊 利用の集計
        blocks[1]:
          - type: kv
            rows[3]:
              - [2]: 覚えるもの,読んだページと時刻
              - [2]: 渡す先,集計を頼んだ会社
              - [2]: 残る長さ,3か月
        off[1]:
          - type: list
            items[2]{icon,text,note}:
              －,数に入らない,店は読まれ方を知れない
              ✓,見た目も中身も同じ,
      - type: switch
        label: 📣 広告
        blocks[1]:
          - type: kv
            rows[3]:
              - [2]: 覚えるもの,見た料理と品物
              - [2]: 渡す先,広告の会社
              - [2]: 残る長さ,1か月
        off[1]:
          - type: list
            items[2]{icon,text,note}:
              📣,広告の数は変わらない,好みに合わせなくなる
              ✓,広告の会社へ渡さない,
      - type: text
        muted: true
        text: 説明のための見本。切り替えても何も保存しません。
~~~

---

**👆 同じ一覧の4つの状態**

上の4つを押すと、同じ写真の一覧が、空・途中・失敗・完了の姿に替わる

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 🖼️ 写真の整理（見本）
    blocks[1]:
      - type: tabs
        look: segments
        tabs[4]:
          - label: 📭 空
            blocks[3]:
              - type: heading
                level: 4
                text: まだ写真がありません
              - type: list
                items[3]{icon,text,note}:
                  📷,撮って入れる,1枚ずつ
                  📁,フォルダーから選ぶ,まとめて
                  🤝,家族の棚から写す,相手の写真は減らない
              - type: text
                muted: true
                text: "画面の決めごと: 「0件」で終えず、最初の1手を見せる"
          - label: ⏳ 途中
            blocks[3]:
              - type: progress
                label: 40枚のうち 10枚を読み込みました
                value: 10
                maximum: 40
              - type: list
                items[3]{icon,text,note}:
                  🌊,港の朝,もう開けます
                  🌉,みなと橋,もう開けます
                  ▒,▒▒▒▒,読み込み中
              - type: text
                muted: true
                text: "画面の決めごと: 読めた分から使わせ、残りは同じ高さの骨組みで待つ"
          - label: ⚠️ 失敗
            blocks[4]:
              - type: notice
                tone: warn
                title: 通信が切れました
                text: 27枚は読めています。残り 13枚は、つながってから続きます
              - type: progress
                label: 27枚で止まっています
                value: 27
                maximum: 40
              - type: accordion
                items[2]{text,note}:
                  自分で確かめること,ほかのページは開けるか、機内モードになっていないか
                  消えていないもの,読めた 27枚と、付けた名前
              - type: text
                muted: true
                text: "画面の決めごと: 何が起きたか・何が無事か・次の1手の順に書く"
          - label: ✅ 完了
            blocks[3]:
              - type: stats
                items[3]:
                  - [2]: 全体,40枚
                  - [2]: 新しい,6枚
                  - [2]: 似た写真,2組
              - type: checklist
                title: 片づけの続き
                items[3]{text,note}:
                  似た写真を見比べる,2組
                  新しい写真に名前を付ける,6枚
                  要らない写真をごみ箱へ,30日は戻せる
              - type: text
                muted: true
                text: "画面の決めごと: 「できました」は短く、次にすることへ場所をゆずる"
~~~

---

**🫙 空の本棚**

棚のタブ、空の絵、最初の一歩のひとことと主なボタン、ほかの入れ方、下に行き先

~~~toon
ui-mock:
  title: 空の本棚
  chrome: phone
  window_title: わたしの本棚
  parts[9]:
    - kind: tabs
      items[3]: 読みたい 0,読書中 0,読み終えた 0
      selected: 1
    - kind: image
      text: 棚はまだ空です
      broken: false
      lines[6]:
        - [10]: 0,0,0,60,80,60,80,0,0,0
        - [4]: 0,20,80,20
        - [4]: 0,40,80,40
        - [8]: 8,20,8,34,12,34,12,20
        - [8]: 14,20,22,33,25,31,18,20
        - [4]: 60,40,60,40.5
    - kind: text
      text: 最初の1冊を置きましょう
      look: heading
    - kind: text
      text: 気になった本を入れておくと、読んだ日と感想を残せます。
    - kind: buttons
      items[1]{label,tone,mark}:
        ＋ 本を追加,accent,cursor
    - kind: divider
      text: ほかの入れ方
    - kind: chip
      text: 📷 裏表紙を写す
      on: false
    - kind: chip
      text: 📄 一覧から取り込む
      on: false
    - kind: nav
      items[4]{label,icon}:
        ホーム,⌂
        探す,🔍
        お気に入り,☆
        自分,◯
      selected: 3
~~~

---

**🔍 検索結果なし**
言い換えの候補と、「どの条件を外すと何件出るか」の表で行き止まりにしない。

~~~toon
ui-mock:
  title: 検索結果なし
  chrome: browser
  window_title: kagu.example/search
  parts[9]:
    - kind: input
      leading: 🔍
      text: 青い 折りたたみ つくえ 幅48cm
      trailing: ✕
    - kind: text
      text: ぴったりの品は 0件でした
      look: heading
    - kind: text
      text: 言い換えて探す
      look: muted
    - kind: chip
      text: 折りたたみ 机
    - kind: chip
      text: 折りたたみ デスク
    - kind: chip
      text: 作業台
    - kind: table
      rows[4]:
        - [3]: 外す条件,見つかる数,近い品
        - [3]: 幅48cm,3件,幅50cm の青い机
        - [3]: 青い,14件,白・木目が中心
        - [3]: 青い ＋ 幅48cm,52件,折りたたみ机すべて
    - kind: toggle
      text: 入荷したら知らせる
      on: false
    - kind: text
      text: 漢字とひらがなの違いは、まとめて探しています。
      look: muted
~~~

---

**🧭 ページが見つからない（404）**

大きな 404、通れない道の絵、わけの説明、近い題の提案、探し直す欄、トップへ戻るボタン、リンク切れの知らせ方

~~~toon
ui-mock:
  title: ページが見つからない（404）
  chrome: browser
  window_title: sanpo-note.example/kiji/haru-no-michi
  parts[8]:
    - kind: text
      text: "404"
      look: display
    - kind: image
      text: この道は、いま通れません
      broken: false
      lines[6]:
        - [12]: 14,46,66,46,76,57,66,68,14,68,14,46
        - [12]: 66,16,14,16,4,27,14,38,66,38,66,16
        - [4]: 38,38,38,46
        - [4]: 42,38,42,46
        - [6]: 38,16,38,2,30,0
        - [6]: 42,16,42,2,50,0
      labels[2]{x,y,text}:
        41,57,春の道 ✕
        38,27,← 記事の一覧
    - kind: text
      text: 記事が引っ越したか、住所の打ちまちがいかもしれません。
    - kind: card
      text: 2026年11月に「季節の散歩」へ移りました
      title: 「春の道」をお探しですか
      action: 移った先を開く
      tone: info
    - kind: input
      text: ことばで探し直す
      leading: 🔍
      trailing: →
    - kind: buttons
      items[2]{label,tone,mark}:
        ⌂ トップへ,accent,cursor
        ‹ 前のページ,neutral,""
    - kind: breadcrumb
      items[3]: ホーム,記事の一覧,季節の散歩
    - kind: text
      text: "リンク切れを知らせる: 押すと、この住所だけを送ります"
      look: muted
~~~
---
**👆 ページが見つからない（404）**

本物の部品で並べた画面

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: 🧭 ページが見つからない（404）
    blocks[4]:
      - type: output
        text: "404  ページが見つかりません"
      - type: notice
        tone: warn
        title: 見つかりません
        text: 移動したか、アドレスが違うようです。
      - type: links
        look: buttons
        items[2]{label,href}:
          ⌂ トップへ,"#"
          ‹ 前のページ,"#"
      - type: list
        items[3]{icon,text,note,href}:
          📣,お知らせ,新着,"#"
          ❓,よくある質問,12件,"#"
          ✉,お問い合わせ,,"#"
~~~

---

**📴 通信できない**

保存した内容を見せている知らせ、読めるもの、送信待ちの並び、機内モードの切り替え、つなぎ直すボタン

~~~toon
ui-mock:
  title: 通信できない
  chrome: phone
  theme: dark
  window_title: 現場ノート
  parts[8]:
    - kind: statusbar
      time: "9:10"
      icons[2]: ✈,🔋
    - kind: toast
      text: "通信できません。8:42 に保存した内容を表示中"
      icon: ⚠
      tone: warning
    - kind: rows
      items[3]{text,icon,note}:
        きょうの点検表,📋,見られます
        倉庫の配置図,🧭,見られます
        共有の動画,🎬,通信が必要
    - kind: divider
      text: 送信待ち 2件
    - kind: timeline
      items[4]{text,note,time,state}:
        最後の同期,18件すべて送信ずみ,"8:42",done
        点検の写真 3枚,端末に保存,"8:55",todo
        申し送りメモ,端末に保存,"9:03",todo
        つながるのを待っています,つながれば自動で送ります,"9:10",now
    - kind: toggle
      text: ✈ 機内モード
      on: true
    - kind: buttons
      items[1]{label,tone,mark}:
        ↻ もう一度つなぐ,accent,cursor
    - kind: text
      text: アプリを閉じても、送信待ちは消えません。
      look: muted
~~~

---

**⏳ 読み込み中の骨組み**
出てくる画面と同じ区切りで灰色の線を置く。読めた列から先に中身を入れる。

~~~toon
ui-mock:
  title: 読み込み中の骨組み
  chrome: window
  window_title: 記録の一覧
  parts[3]:
    - kind: columns
      items[3]:
        - title: 棚
          parts[1]:
            - kind: menu
              items[3]: すべて,ことし,昨年
              selected: 2
        - title: 一覧
          wide: true
          parts[4]:
            - kind: image
              art: ▒▒▒▒
            - kind: lines
              count: 3
            - kind: divider
            - kind: lines
              count: 3
        - title: 詳細
          parts[2]:
            - kind: image
              art: ▒▒
            - kind: lines
              count: 5
    - kind: progress
      text: ◌ 40件のうち 10件を読み込みました
      value: 25
    - kind: chip
      text: ✕ 読み込みをやめる
~~~

---

**🚧 工事中のお知らせ**
再開の時刻をいちばん大きく。夜中の作業を時間の帯で並べ、いまの位置を示す。

~~~toon
ui-mock:
  title: 工事中のお知らせ
  chrome: plain
  theme: dark
  parts[8]:
    - kind: text
      text: 🚧 ただいま工事中です
      look: heading
    - kind: text
      text: "5:00"
      look: display
    - kind: text
      text: 再開の予定　2027年2月10日（水）　いま 2:15・あと 2時間45分
    - kind: bars
      items[4]{label,from,value,note,tone}:
        ✓ 停止と退避,0,15,"0:00–0:45",success
        ◉ 機器の交換,15,45,"0:45–3:00",warning
        ○ 動作の確認,60,30,"3:00–4:30",neutral
        ○ 順に再開,90,10,"4:30–5:00",neutral
    - kind: divider
      text: 工事のあいだ
    - kind: pairs
      items[3]{label,value,look}:
        予約の確認,控えのメールで見られます,
        新しい予約,再開してから受け付けます,
        書きかけの内容,残っています,
    - kind: chip
      text: 🔔 再開を知らせる
    - kind: text
      text: 2:00 更新　次のお知らせは 3:00 ごろ
      look: muted
~~~

---

**🎙 マイクの使用許可**

だれが何を使おうとしているか、目的と使う範囲、3つの選択、細かさの切り替え、あとで変えられる案内

~~~toon
ui-mock:
  title: マイクの使用許可
  chrome: dialog
  window_title: 許可の確認
  parts[7]:
    - kind: image
      broken: false
      art: 🎤
    - kind: text
      text: 「まちの音メモ」がマイクを使おうとしています
      look: heading
    - kind: pairs
      items[4]{label,value,look}:
        使う目的,音のメモを録る,""
        使うとき,録音ボタンを押している間,""
        保存する場所,この端末の中だけ,""
        外への送信,しません,""
    - kind: radio
      items[3]: 今回だけ許可,アプリを使っている間だけ許可,許可しない
      selected: 1
    - kind: toggle
      text: 録音中は画面の上に印を出す
      on: true
    - kind: buttons
      items[2]{label,tone,mark}:
        あとで決める,neutral,""
        これで決定,accent,cursor
    - kind: text
      text: あとから「設定 › 許可」で変えられます。
      look: muted
~~~

---

**🍪 クッキーの選択**

ページの下から出る帯に、種類ごとの切り替え、必須だけ・選んだものだけ・すべての3つのボタン、覚えている期間

~~~toon
ui-mock:
  title: クッキーの選択
  chrome: phone
  window_title: 港の台所だより（見本）
  parts[10]:
    - kind: image
      broken: false
      art: 🍲
    - kind: lines
      count: 2
    - kind: divider
      text: ⌃ クッキーの選択
    - kind: text
      text: 使ってよいものを選んでください
      look: heading
    - kind: toggle
      text: 必須（買い物かごの保持・切れません）
      on: true
    - kind: toggle
      text: 好みの記憶（文字の大きさ・地域）
      on: false
    - kind: toggle
      text: 利用の集計（読まれたページの数）
      on: false
    - kind: toggle
      text: 広告（ほかのサイトでの表示）
      on: false
    - kind: buttons
      items[3]{label,tone,mark}:
        必須だけ,neutral,""
        選んだ分だけ,neutral,""
        すべて許可,neutral,""
    - kind: text
      text: 選んだ内容は 6か月覚えます。ページの下からいつでも変えられます。
      look: muted
~~~

---

**🔢 確認コードの入力（見本）**

手続きの段、6けたの箱、有効な時間、数字のキー、この端末を信頼するチェック、届かないときの方法

~~~toon
ui-mock:
  title: 確認コードの入力（見本）
  chrome: phone
  theme: light
  window_title: 二段階の確認（見本）
  parts[10]:
    - kind: stepper
      items[3]: 合言葉,コード,完了
      selected: 2
    - kind: text
      text: 6けたのコードを入れてください
      look: heading
    - kind: text
      text: mi＊＊＊＊@example.jp に送りました（見本）
      look: muted
    - kind: cells
      rows[1]:
        - [6]: "4","0","7",・,・,・
      header: false
      chosen[1]: r1c4
      off: []
      tones: []
      look: grid
    - kind: progress
      text: "有効な時間　あと 3:30（5:00 のうち）"
      value: 70
    - kind: cells
      rows[4]:
        - [3]: "1","2","3"
        - [3]: "4","5","6"
        - [3]: "7","8","9"
        - [3]: 送り直す,"0",⌫
      header: false
      chosen: []
      off[1]: 送り直す
      tones: []
      look: keys
    - kind: checklist
      items[1]{text,checked}:
        この端末を30日間信頼する,false
    - kind: text
      text: "送り直しは 0:24 後から。コードは誰にも教えないでください。"
      look: muted
    - kind: divider
      text: 届かないとき
    - kind: rows
      items[2]{text,icon,note}:
        メールで受け取る,✉,u***@example.com
        予備コードを使う,🔑,残り8個
~~~

---

**⌚ 腕時計の更新中**
腕時計の小さな丸い画面に、割合・残り・してはいけないことの3つだけ。

~~~toon
ui-mock:
  title: 腕時計の更新中
  chrome: watch
  theme: dark
  parts[4]:
    - kind: text
      text: 64%
      look: display
    - kind: progress
      value: 64
    - kind: text
      text: 更新中・あと 9分
    - kind: text
      text: ⚡ 充電器に置いたまま
      look: muted
~~~

---

**☁️ アップロードの進み具合**
ファイルごとの棒を1枚に。済み・途中・止まった・待ちを記号と色で分け、合計は明細に。

~~~toon
ui-mock:
  title: アップロードの進み具合
  chrome: window
  window_title: 5件をアップロード中
  parts[5]:
    - kind: bars
      items[5]{label,from,value,note,tone}:
        ✓ 港の写真.jpg,0,100,4.8 / 4.8 MB,success
        ✓ 申込一覧.csv,0,100,0.6 / 0.6 MB,success
        ↑ 案内の動画.mp4,0,62,74.4 / 120 MB,info
        ⚠ 旅のしおり.pdf,0,25,2.0 / 8.0 MB,danger
        … 音声メモ.m4a,0,0,0 / 14.6 MB,neutral
    - kind: toast
      icon: ⚠
      text: 旅のしおり.pdf が途中で止まりました。25% から続けられます
      tone: danger
    - kind: pairs
      items[3]{label,value,look}:
        速さ,3.3 MB/秒,muted
        残り時間,約20秒,
        合計,81.8 / 148.0 MB（55%）,total
    - kind: chip
      text: ＋ ファイルを追加
    - kind: buttons
      items[3]{label,tone,mark}:
        すべて中止,neutral,
        一時停止,neutral,
        止まった分を再開,accent,cursor
~~~

---

**🗑️ ごみ箱と元に戻す**
消した直後の「元に戻す」と、ごみ箱に残る日数の棒。短い順に危ない色へ。

~~~toon
ui-mock:
  title: ごみ箱と元に戻す
  chrome: phone
  window_title: ごみ箱
  parts[6]:
    - kind: toast
      icon: ♻
      text: 「買い物リスト」をごみ箱へ移しました
      tone: neutral
    - kind: buttons
      items[1]{label,tone,mark}:
        ↺ 元に戻す,accent,cursor
    - kind: tabs
      look: segments
      items[2]: 残りが短い順,消した順
      selected: 1
    - kind: bars
      items[4]{label,from,value,note,tone}:
        古い下書き,0,10,あと 3日,danger
        名簿の控え,0,40,あと 12日,warning
        会議の録音,0,93,あと 28日,neutral
        買い物リスト,0,100,あと 30日,neutral
    - kind: text
      text: 30日たつと自動で消えます。それまでは元の場所に戻せます。
      look: muted
    - kind: chip
      text: ☑ まとめて選ぶ
~~~

---

**⛔ 完全に削除する確認**
消えるものを数で並べ、名前を打ち終わるまで赤いボタンは働かない。目立つのは「やめる」。

~~~toon
ui-mock:
  title: 完全に削除する確認
  chrome: dialog
  window_title: 「夏の旅行」を完全に削除
  parts[6]:
    - kind: toast
      icon: ⛔
      text: 元に戻せません。ごみ箱にも残りません
      tone: danger
    - kind: pairs
      items[4]{label,value,look}:
        写真,"1,284 枚",
        動画,36 本,
        共有している人,3 人（見られなくなります）,
        空く容量,6.4 GB,total
    - kind: checklist
      items[2]{text,checked}:
        必要な写真を書き出した,true
        共有している人に伝えた,false
    - kind: field
      label: 確かめるため「夏の旅行」と入力
      text: 夏の旅
      note: あと1文字
      invalid: true
    - kind: buttons
      items[2]{label,tone,mark}:
        やめる,accent,cursor
        完全に削除（入力待ち）,danger,
    - kind: chip
      text: ⬇ 先に書き出す
~~~

---

**📝 書きかけの続き**
付箋1枚に、どこまで書いたか・いつ残したか・続きからか最初からか。

~~~toon
ui-mock:
  title: 書きかけの続き
  chrome: note
  parts[6]:
    - kind: text
      text: 書きかけが残っています
      look: heading
    - kind: text
      text: 発表会の参加申し込み　1月18日（月）21:40 自動保存
      look: muted
    - kind: checklist
      items[5]{text,checked}:
        団体の名前,true
        出る人数,true
        演目と長さ,true
        使いたい機材,false
        当日の連絡係,false
    - kind: progress
      text: 5つのうち 3つ
      value: 60
    - kind: buttons
      items[2]{label,tone,mark}:
        最初から,neutral,
        「使いたい機材」から続ける,accent,cursor
    - kind: text
      text: 下書きは 2月1日（月）まで残ります
      look: muted
~~~

---

**❗ 入力エラーのまとめ**
上に「3か所」と項目への飛び先、下に直し方つきの欄。合っている欄は残して見せる。

~~~toon
ui-mock:
  title: 入力エラーのまとめ
  chrome: browser
  window_title: kousaku.example/moushikomi
  parts[8]:
    - kind: text
      text: 工作教室の申し込み（見本）
      look: heading
    - kind: toast
      icon: ⚠
      text: 3か所を直すと送れます。ほかの入力は消えていません
      tone: danger
    - kind: rows
      items[3]{text,icon,note}:
        郵便番号,"1",けたが足りません
        参加する日,"2",暦にない日です
        参加する人数,"3",0人では送れません
    - kind: field
      label: 作品の名前
      text: 木の貯金箱
      note: ✓ 入力ずみ
    - kind: field
      label: 郵便番号
      text: 000-00
      note: あと2けた足りません（7けた）
      invalid: true
    - kind: field
      label: 参加する日
      text: 2027年2月30日
      note: 2027年2月は 28日までです
      invalid: true
    - kind: field
      label: 参加する人数
      text: 0 人
      note: 1〜4人で入力してください
      invalid: true
    - kind: buttons
      items[2]{label,tone,mark}:
        下書きに保存,neutral,
        直して送る,accent,cursor
~~~

---

**🎚️ 絞り込みの引き出し**
左に開いた引き出し、右に結果。条件ごとの件数を添え、ボタンにも結果の数を書く。

~~~toon
ui-mock:
  title: 絞り込みの引き出し
  chrome: browser
  window_title: isu.example/chairs
  parts[4]:
    - kind: chip
      text: 木 ✕
    - kind: chip
      text: 布 ✕
    - kind: chip
      text: 1万円まで ✕
    - kind: columns
      items[2]:
        - title: 絞り込み
          parts[5]:
            - kind: checklist
              items[4]{text,checked}:
                木（12）,true
                布（7）,true
                金属（5）,false
                籐（0）,false
            - kind: slider
              text: 値段　1万円まで（端は 2万円）
              value: 50
            - kind: toggle
              text: 在庫ありだけ
              on: true
            - kind: accordion
              items[2]{text,open}:
                幅と高さ,false
                届く日,false
            - kind: buttons
              items[2]{label,tone,mark}:
                すべて外す,neutral,
                19件を見る,accent,cursor
        - title: いす 19件
          wide: true
          parts[2]:
            - kind: gallery
              columns: 2
              items[4]{title,note,art,tone}:
                丸い木のいす,"6,800 円",🪑,neutral
                布の座いす,"4,500 円",💺,neutral
                背の低い木いす,"7,200 円",🪑,neutral
                布の重ねいす,"3,900 円",💺,neutral
            - kind: pagination
              count: 5
              selected: 1
~~~

---

**📅 期間の選択**
2か月の暦を並べて月またぎの6日間を選ぶ。上に早選び、下に始まり・終わり・泊数。

~~~toon
ui-mock:
  title: 期間の選択
  chrome: dialog
  window_title: 泊まる期間を選ぶ
  parts[4]:
    - kind: tabs
      look: segments
      items[4]: 自分で選ぶ,今週末,1週間,1か月
      selected: 1
    - kind: columns
      items[2]:
        - title: ‹ 2027年4月
          parts[1]:
            - kind: cells
              header: true
              rows[7]:
                - [7]: 日,月,火,水,木,金,土
                - [7]: "","","","",1,2,3
                - [7]: 4,5,6,7,8,9,10
                - [7]: 11,12,13,14,15,16,17
                - [7]: 18,19,20,21,22,23,24
                - [7]: 25,26,27,28,29,30,""
                - [7]: "","","","","","",""
              chosen[3]: 28,29,30
              tones[2]{cell,tone}:
                日,danger
                土,info
              off[5]: 1,2,3,4,5
        - title: 2027年5月 ›
          parts[1]:
            - kind: cells
              header: true
              rows[7]:
                - [7]: 日,月,火,水,木,金,土
                - [7]: "","","","","","",1
                - [7]: 2,3,4,5,6,7,8
                - [7]: 9,10,11,12,13,14,15
                - [7]: 16,17,18,19,20,21,22
                - [7]: 23,24,25,26,27,28,29
                - [7]: 30,31,"","","","",""
              chosen[3]: 1,2,3
              tones[2]{cell,tone}:
                日,danger
                土,info
    - kind: pairs
      items[3]{label,value,look}:
        始まり,4月28日（水）,
        終わり,5月3日（月）,
        長さ,5泊 6日,total
    - kind: buttons
      items[2]{label,tone,mark}:
        選び直す,neutral,
        この期間にする,accent,cursor
~~~

---

**⌨️ キーボードの近道**
用途ごとの3列に「すること → キー」の対。上の欄で絞れ、1つ目のキーを覚えれば戻れる。

~~~toon
ui-mock:
  title: キーボードの近道
  chrome: window
  theme: dark
  window_title: キーボードの近道
  parts[3]:
    - kind: input
      leading: 🔍
      text: したいことで探す（例 戻す）
      trailing: ⌨
    - kind: columns
      items[3]:
        - title: 移る
          parts[1]:
            - kind: pairs
              items[5]{label,value,look}:
                探す,Ctrl K,
                次の項目,J,
                前の項目,K,
                先頭へ,G G,
                ホーム,G H,
        - title: 書く
          parts[1]:
            - kind: pairs
              items[5]{label,value,look}:
                新しく作る,N,
                太字,Ctrl B,
                リンク,Ctrl L,
                元に戻す,Ctrl Z,
                保存,Ctrl S,
        - title: 見る
          parts[1]:
            - kind: pairs
              items[5]{label,value,look}:
                大きく,Ctrl ＋,
                小さく,Ctrl −,
                横の棚,"[",
                全画面,F,
                この一覧,？,
    - kind: text
      text: ？ でいつでも開き、Esc で閉じます
      look: muted
~~~

---

**🔔 通知の届け方**
種類×届け先のます目で一度に見渡す。下は1日のうち届いてよい時間の帯。

~~~toon
ui-mock:
  title: 通知の届け方
  chrome: window
  window_title: 通知 › 届け方
  parts[6]:
    - kind: cells
      look: grid
      header: true
      rows[6]:
        - [5]: 種類,画面,音,メール,まとめ
        - [5]: 自分あて,●,●,●,－
        - [5]: 返信,●,●,－,－
        - [5]: 予定の前,●,●,－,－
        - [5]: 共有の変更,●,－,－,●
        - [5]: お知らせ,－,－,－,●
      chosen[1]: ●
    - kind: text
      text: ● 届く　－ 届かない　「まとめ」は 1日1回 18:00
      look: muted
    - kind: bars
      items[2]{label,from,value,note,tone}:
        平日,29,63,"7:00–22:00",info
        土日,38,45,"9:00–20:00",info
    - kind: text
      text: 帯の外に来た通知は鳴らさず、次の帯の始まりに出します
      look: muted
    - kind: toggle
      text: 「自分あて」だけは夜も鳴らす
      on: false
    - kind: chip
      text: 🔔 ためしに1つ送る
~~~

---

**🕰️ 版の比較**
左に版の経過、右に消えた行・増えた行。どの版どうしかを選んだまま戻せる。

~~~toon
ui-mock:
  title: 版の比較
  chrome: window
  theme: dark
  window_title: 遠足のしおり — 履歴
  parts[2]:
    - kind: columns
      items[2]:
        - title: 版
          parts[2]:
            - kind: timeline
              items[4]{time,text,note,state}:
                "14:20",第4版（いま）,見本 花子,now
                "11:05",第3版（くらべる版）,見本 太郎,done
                "9:30",第2版,見本 花子,done
                "9:00",第1版,見本 花子,done
            - kind: chip
              text: 名前を付けて残す
        - title: 第3版 → 第4版
          wide: true
          parts[4]:
            - kind: canvas
              lines[8]:
                - "1   遠足のしおり"
                - "2 － 集合　8時30分　校門の前"
                - "2 ＋ 集合　8時15分　校門の前"
                - "3   行き先　青葉台の丘"
                - "4   持ち物　弁当・水とう"
                - "5 ＋ 雨のとき　体育館で工作"
                - "6 － しおりは当日くばります"
                - "6 ＋ しおりは前の日にくばります"
              text: ＋ 増えた 3行　－ 消えた 2行
            - kind: tabs
              look: segments
              items[2]: 1列で見る,左右に並べる
              selected: 1
            - kind: buttons
              items[2]{label,tone,mark}:
                前の違い,neutral,
                次の違い,neutral,
            - kind: chip
              text: ↺ 第3版に戻す
    - kind: text
      text: 戻しても第4版は消えず、第5版として残ります
      look: muted
~~~

---

**🖨 印刷の設定**

見え方と設定の2列、ページの範囲と両面、使う紙の数、やめる・PDF に保存・印刷する

~~~toon
ui-mock:
  title: 印刷の設定
  chrome: window
  window_title: 印刷 — 町内だより.pdf
  parts[2]:
    - kind: columns
      items[2]:
        - title: 見え方
          wide: false
          parts[3]:
            - kind: image
              text: 1枚目のおもて（見開き）
              broken: false
              lines[12]:
                - [10]: 0,0,0,70,100,70,100,0,0,0
                - [4]: 50,0,50,70
                - [4]: 8,52,42,52
                - [4]: 8,46,42,46
                - [10]: 8,14,8,38,42,38,42,14,8,14
                - [8]: 8,18,18,30,26,20,42,34
                - [4]: 8,7,30,7
                - [4]: 58,52,92,52
                - [4]: 58,44,92,44
                - [4]: 58,36,80,36
                - [4]: 58,24,92,24
                - [4]: 58,16,86,16
              labels[2]{x,y,text}:
                25,61,1ページ
                75,61,2ページ
            - kind: pagination
              count: 6
              selected: 1
            - kind: text
              text: 6面のうち 1面目
              look: muted
        - title: 設定
          wide: true
          parts[6]:
            - kind: select
              text: 送り先と紙
              items[2]: 事務所の印刷機,A4 横
            - kind: radio
              items[3]: すべて（12ページ）,いまのページだけ,ページを指定
              selected: 1
            - kind: tabs
              look: segments
              items[3]: 1面に1ページ,2ページ,4ページ
              selected: 2
            - kind: toggle
              text: 両面（短い辺でとじる）
              on: true
            - kind: toggle
              text: 色をつける
              on: false
            - kind: pairs
              items[4]{label,value,look}:
                12ページ ÷ 2,6面,muted
                6面 ÷ 両面,3枚,muted
                部数,2部,""
                使う紙,6枚,total
    - kind: buttons
      items[3]{label,tone,mark}:
        やめる,neutral,""
        PDFに保存,neutral,""
        2部を印刷,accent,cursor
~~~

---

**😀 満足度のひと押し**
レジ横の置き型。大きな顔を1つ押すだけ、理由は任意、すぐ次の人へ戻る。

~~~toon
ui-mock:
  title: 満足度のひと押し
  chrome: panel
  window_title: お客さまの声（見本）
  parts[8]:
    - kind: text
      text: きょうの買い物は いかがでしたか
      look: heading
    - kind: cells
      look: keys
      rows[2]:
        - [4]: 😀,🙂,🙁,😞
        - [4]: とてもよい,よい,いまひとつ,こまった
      chosen[2]: 🙂,よい
      tones[4]{cell,tone}:
        😀,success
        とてもよい,success
        いまひとつ,warning
        こまった,danger
    - kind: text
      text: よければ理由も（押さなくてもかまいません）
      look: muted
    - kind: chip
      text: ☑ 探しやすい
    - kind: chip
      text: ☐ 待たなかった
    - kind: chip
      text: ☐ 案内が親切
    - kind: toast
      icon: ✓
      text: ありがとうございました。5秒で最初の画面に戻ります
      tone: success
    - kind: text
      text: 名前や顔は記録しません
      look: muted
~~~

---

**❓ よくある質問**

検索、分類のタブ、開いた質問と閉じた質問、相談への案内

~~~toon
ui-mock:
  title: よくある質問
  chrome: browser
  window_title: example.com/faq
  parts[6]:
    - kind: text
      text: よくある質問
      look: heading
    - kind: input
      text: キーワードで探す
      leading: ⌕
    - kind: tabs
      items[3]: はじめに,料金,トラブル
      selected: 1
    - kind: accordion
      items[4]{text,open}:
        アカウントの作り方は？,true
        パスワードを忘れたときは？,false
        データは書き出せますか？,false
        退会するには？,false
    - kind: card
      text: 平日 10–17 時にチャットで相談できます。
      title: 解決しないときは
      action: 相談する
      tone: info
    - kind: rating
      text: この答えは役に立ちましたか？
      value: 0
~~~

---

**🚀 ランディングページ**

上のメニュー、ひとことの見出し、試すボタン、数字と 3 つの特長

~~~toon
ui-mock:
  title: ランディングページ
  chrome: browser
  window_title: example.com
  parts[8]:
    - kind: nav
      items[4]{label,icon}:
        製品,""
        料金,""
        導入事例,""
        ログイン,""
      selected: 1
    - kind: text
      text: メモが、そのまま資料になる。
      look: heading
    - kind: text
      text: 書いた順に整理され、チームにすぐ共有できます。
    - kind: buttons
      items[2]{label,tone,mark}:
        無料で試す,accent,cursor
        デモを見る,neutral,""
    - kind: image
      text: 画面のイメージ
      broken: false
      art: 🖥
    - kind: stats
      items[3]{label,value}:
        利用チーム,"12,000+"
        満足度,"4.7"
        稼働率,99.9%
    - kind: gallery
      columns: 3
      thumb: image
      items[3]{title,note,art,tone}:
        速い,0.2 秒で検索,⚡,neutral
        安全,2 段階認証,🔒,neutral
        つながる,30 の連携,🔗,neutral
    - kind: text
      text: © 2026 Example Inc.　利用規約・プライバシー
      look: muted
~~~

---

**📮 お問い合わせフォーム**

種類・名前・メール・内容、まちがいの示し方、同意のチェック

~~~toon
ui-mock:
  title: お問い合わせフォーム
  chrome: browser
  window_title: example.com/contact
  parts[8]:
    - kind: text
      text: お問い合わせ
      look: heading
    - kind: select
      text: 種類
      items[1]: 不具合の報告
    - kind: field
      text: みょん
      label: お名前
      invalid: false
    - kind: field
      text: myon@example
      label: メール
      note: メールアドレスの形で入力してください
      invalid: true
    - kind: field
      text: 保存ボタンを押しても反応しません。
      label: 内容
      note: 500 字まで
      invalid: false
    - kind: checklist
      items[1]{text,checked}:
        個人情報の取り扱いに同意する,true
    - kind: toast
      text: 入力に 1 か所、直すところがあります
      icon: ⚠
      tone: danger
    - kind: buttons
      items[1]{label,tone,mark}:
        内容を確認する,accent,""
~~~

---

**🎉 会員登録の完了**

完了の知らせ、進みの段、次にやることのチェック

~~~toon
ui-mock:
  title: 会員登録の完了
  chrome: phone
  theme: light
  parts[6]:
    - kind: statusbar
      time: "9:41"
      icons[3]: 📶,🛜,🔋
    - kind: image
      text: 登録が完了しました
      broken: false
      art: 🎉
    - kind: text
      text: 確認のメールを myon@example.com に送りました。
    - kind: stepper
      items[4]: 入力,確認,メール,完了
      selected: 4
    - kind: checklist
      items[3]{text,checked}:
        プロフィールを書く,false
        通知を設定する,false
        最初のメモを作る,false
    - kind: buttons
      items[2]{label,tone,mark}:
        はじめる,accent,cursor
        あとで,neutral,""
~~~

---

**📜 利用規約の同意**

変わったところを開いて読み、2 つのチェックで同意する

~~~toon
ui-mock:
  title: 利用規約の同意
  chrome: dialog
  window_title: ご確認ください
  parts[6]:
    - kind: text
      text: 利用規約が新しくなりました
      look: heading
    - kind: text
      text: 2027 年 1 月 1 日から適用されます
      look: muted
    - kind: accordion
      items[2]{text,open}:
        変わったところ（3 点）,true
        規約の全文,false
    - kind: checklist
      items[2]{text,checked}:
        利用規約に同意する,false
        プライバシーの方針を読んだ,false
    - kind: toast
      text: 同意しない場合、一部の機能が使えなくなります
      icon: ℹ
      tone: neutral
    - kind: buttons
      items[2]{label,tone,mark}:
        あとで,neutral,""
        同意して続ける,accent,""
~~~
---
**🔎 検索結果**

検索の欄、種類のタブ、結果のカード、ページ送り

~~~toon
ui-mock:
  title: 検索結果
  chrome: browser
  window_title: search.example.com
  theme: light
  parts[8]:
    - kind: input
      leading: 🔍
      text: 自転車 空気入れ 選び方
      trailing: ✕
    - kind: tabs
      selected: 1
      items[4]: すべて,画像,動画,ニュース
    - kind: text
      text: 約 1,240件 ・ 0.31秒
      look: muted
    - kind: card
      title: 空気入れの選び方 — くらしの手帖
      text: バルブの形は3種類。まず自分の自転車の口金を確かめます。
      note: example.com › くらし
    - kind: card
      title: 初めての空気入れ、失敗しない3つの点
      text: 圧力計つき・軽さ・収納のしやすさで比べました。
      note: example.org › 特集
    - kind: accordion
      items[2]{text,open}:
        空気はどのくらいの頻度で入れる？,true
        口金の種類の見分け方は？,false
    - kind: chip
      text: 関連 携帯ポンプ
    - kind: pagination
      count: 5
      selected: 1
~~~
---
**👆 検索結果**

動くところ: タブで切り替える・開け閉めする・横に送る

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: 🔍 検索結果
    blocks[3]:
      - type: tabs
        tabs[3]:
          - label: すべて
            blocks[2]:
              - type: text
                text: 約 1,240件 ・ 0.31秒
                muted: true
              - type: list
                items[3]{icon,text,note}:
                  🌐,空気入れの選び方 — くらしの手帖,example.com
                  🌐,初めての空気入れ、失敗しない3つの点,example.org
                  🌐,携帯ポンプの比べ方,example.net
          - label: 🖼 画像
            blocks[1]:
              - type: gallery
                label: 画像
                items[3]{art,title,note}:
                  🚲,口金の形,example.com
                  🔧,圧力計,example.org
                  🎒,携帯ポンプ,example.net
          - label: 📰 ニュース
            blocks[1]:
              - type: text
                text: 一致するニュースはありません。
                muted: true
      - type: accordion
        one: true
        items[2]{text,note,open}:
          空気はどのくらいの頻度で入れる？,2〜4週間に一度が目安です。,true
          口金の種類の見分け方は？,先端の太さと形で見分けます。,
      - type: pager
        prev: 前へ
        prev_href: "#"
        next: 次へ
        next_href: "#"
~~~
---
**🔑 パスワード管理**

検索、弱いものの絞り込み、伏せ字の一覧、表示とコピー、新しいパスワードを作る枠と長さ

~~~toon
ui-mock:
  title: パスワード管理
  chrome: phone
  theme: dark
  parts[10]:
    - kind: appbar
      title: 保管庫
      leading: 🔐
      actions[2]: ＋,⚙
    - kind: input
      text: 保管庫を検索
      leading: 🔍
      trailing: ⇅
    - kind: chip
      text: すべて 24
      on: false
    - kind: chip
      text: ⚠ 弱い 2
      on: false
    - kind: rows
      items[4]{text,icon,note}:
        みかん銀行,🏦,••••••••
        ことり通販,🛒,••••••••
        社内ポータル,🏢,••••••••
        図書館カード,📚,••••
    - kind: field
      text: ••••••••••••
      label: ことり通販のパスワード
      note: 同じものを2か所で使っています
      invalid: true
    - kind: buttons
      items[3]{label,tone,mark}:
        👁 表示,neutral,""
        ⧉ コピー,accent,cursor
        ♻ 作り直す,neutral,""
    - kind: card
      text: Kt7#mQ2!vL9p
      note: 12 文字・記号あり
      title: パスワードを作る
      action: コピー
      tone: success
    - kind: slider
      text: 長さ 12
      value: 60
    - kind: toast
      text: コピーしました（30秒で消去）
      icon: ✓
      tone: success
~~~
---
**👆 パスワード管理**

動くところ: 札で絞り込む・スイッチで出し分ける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🔐 パスワード管理
    blocks[3]:
      - type: stats
        items[3]:
          - [2]: 保管,"24"
          - [2]: 弱い,"2"
          - [2]: 使い回し,"1"
      - type: filter
        label: 絞り込み
        one: true
        tags[3]: 💴 お金,🛒 買い物,⚠ 要確認
        items[4]{icon,text,tags}:
          🏦,みかん銀行 ••••••••,💴 お金
          🛒,ことり通販 ••••••••,🛒 買い物|⚠ 要確認
          🏢,社内ポータル ••••••••,⚠ 要確認
          📚,図書館カード ••••,🛒 買い物
      - type: switch
        label: 👁 ことり通販の詳細
        blocks[2]:
          - type: kv
            rows[3]:
              - [2]: ユーザー名,user@example.com
              - [2]: パスワード,••••••••••••
              - [2]: 更新,2026-03-02
          - type: notice
            tone: warn
            title: 使い回し
            text: 同じパスワードを2か所で使っています。
        off[1]{type,text,muted}:
          text,値は伏せています,true
~~~
---
**🦴 読み込み中のスケルトン**

アイコン・文・カードの場所を、灰色の仮の形で保つ

~~~toon
ui-mock:
  title: 読み込み中のスケルトン
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ☰
      title: ホーム
      actions[1]: 🔔
    - kind: columns
      items[2]:
        - parts[1]:
            - kind: image
              art: ░░
        - wide: true
          parts[1]:
            - kind: lines
              count: 2
    - kind: image
      art: ░░░░
    - kind: lines
      count: 3
    - kind: columns
      items[2]:
        - parts[2]:
            - kind: image
              art: ░░
            - kind: lines
              count: 1
        - parts[2]:
            - kind: image
              art: ░░
            - kind: lines
              count: 1
    - kind: divider
    - kind: progress
      text: 読み込み中…
      value: 40
    - kind: nav
      items[4]{label,icon}:
        ,⌂
        ,🔍
        ,🔔
        ,◯
~~~
---
**⬆ アップデートの案内**

新しい版、たためる更新内容、ダウンロードの進み、あとで・今すぐ

~~~toon
ui-mock:
  title: アップデートの案内
  chrome: dialog
  window_title: ソフトウェア更新
  theme: light
  parts[8]:
    - kind: image
      art: ⬆
    - kind: text
      text: バージョン 5.2 を利用できます
      look: heading
    - kind: text
      text: いま 5.1 ・ 320MB ・ 約6分
      look: muted
    - kind: accordion
      items[3]{text,open}:
        新しくなったこと,true
        直した不具合,false
        対応する機種,false
    - kind: progress
      text: ダウンロード中 198MB / 320MB
      value: 62
    - kind: toggle
      text: 夜間に自動で更新する
      on: true
    - kind: toast
      icon: 🔌
      tone: warning
      text: 電源につないだままにしてください
    - kind: buttons
      items[2]{label,tone,mark}:
        あとで,neutral,
        今すぐ再起動,accent,cursor
~~~
---
**👆 アップデートの案内**

動くところ: スイッチで出し分ける・開け閉めする・確認を開く

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: ⬆️ アップデートの案内
    blocks[5]:
      - type: revision
        old: バージョン 5.1
        new: バージョン 5.2
      - type: progress
        label: ダウンロード（MB）
        value: 198
        maximum: 320
      - type: accordion
        one: true
        items[3]{text,note,open}:
          新しくなったこと,ロック画面のウィジェットと、検索の速さ。,true
          直した不具合,時計のアラームが鳴らないことがある問題。,
          対応する機種,2022年以降の機種。,
      - type: switch
        label: 🌙 夜間に自動で更新する
        blocks[1]{type,text}:
          text,2:00〜4:00 の充電中に更新します。
        off[1]{type,text,muted}:
          text,更新は手動で始めます。,true
      - type: dialog
        label: 🔁 今すぐ再起動
        title: 再起動しますか？
        note: 開いている書類を保存してから再起動します。約6分かかります。
~~~

---

**⚙️ 設定のグループ一覧と下部検索**

左右にアイコンと矢印を置いた設定一覧を、カテゴリ別の丸いカードに分ける。下に検索欄とマイクの目印。実際の設定や音声入力は変更しない。

~~~toon
ui-mock:
  title: 設定のグループ一覧と下部検索
  chrome: phone
  theme: light
  parts[5]:
    - kind: appbar
      title: 設定
    - kind: card
      parts[2]:
        - kind: rows
          items[8]{text,icon,note}:
            一般,⚙,
            アクセシビリティ,人,
            音声アシスタント,◎,
            カメラ,📷,
            コントロール,☷,
            スタンバイ,◷,
            ホーム画面,▦,
            画面表示と明るさ,☀,
        - kind: rows
          items[2]{text,icon,note}:
            検索,🔍,
            壁紙,✿,
    - kind: card
      parts[1]:
        - kind: rows
          items[3]{text,icon,note}:
            通知,🔔,
            サウンドと触覚,🔊,
            集中モード,☾,
    - kind: input
      text: 検索
      leading: 🔍
      trailing: 🎙
    - kind: text
      text: この画面は設定一覧の見本です。
      look: muted
~~~
:::
::::

## 💬 会話の中の画面

ポップアップを重ねる代わりに、会話の流れの中にカードを出して、その場で選ぶ・数える・印を付ける形です。カードは `parts` を持つ `card`（枠と題、`close: true` で ✕）で描き、返事の候補は `chip`（選んだものは `on: true`）、数は `quantity` で描いています。どの画面にも 👆 の動く版があり、カードは `blocks` の `screen` に `close: true`（✕ で消す）か `close: fold`（1行にしまう）を付けています（PySaiyanWeBoo）。

- 👆 出前の注文（会話）・在庫の問い合わせ（会話）・返品の受付（会話）・クーポンの適用（会話）・再配達の依頼（会話）・定期便の変更（会話）・ギフトの包装（会話）・名入れタオルの見積もり（会話）・割り勘（会話）・ポイント交換（会話）・予約注文（会話）・領収書の発行（会話）・映画の座席えらび（会話）・特急の列車変更（会話）・宿の部屋と泊数（会話）・美容院の空き時間（会話）・食事の席の予約（会話）・タクシーの手配（会話）・乗り換えの相談（会話）・宅配の日時変更（会話）・粗大ごみの申込（会話）・図書館の本の予約（会話）・施設の空きの確認（会話）・催しの申込（会話）・忘れ物の問い合わせ（会話）・障害の一次対応（会話）・デプロイの承認（会話）・プルリクの確認（会話）・日程調整（会話）・経費の承認（会話）・休暇の申請（会話）・議事録の要点（会話）・タスクの振り分け（会話）・当番の交代（会話）・リリース前のチェック（会話）・問い合わせの振り分け（会話）・アンケートの集計（会話）・パスワード再設定の案内（会話）・プランの変更（会話）・解約の手続き（会話）・住所変更の確認（会話）・故障の切り分けと訪問日（会話）・初期設定の手伝い（会話）・通知の設定（会話）・請求の内訳の説明（会話）・保証の確認（会話）・アカウントの引き継ぎ（会話）・アクセス権の依頼（会話）・利用状況の確認（会話）・対応の評価アンケート（会話）・単語の小テスト（会話）・宿題の進み具合（会話）・献立と買い物の分担（会話）・旅行の持ち物（会話）・家事の当番（会話）・お花見の出欠（会話）・合宿費の集金（会話）・プレゼント選びの投票（会話）・引っ越しの段取り（会話）・ペットの世話の引き継ぎ（会話）・読書会の予定（会話）・練習メニューの記録（会話）・調べものの出典カード（会話）・比較表のカード（会話）・手順のチェックリスト（会話）・下書きの確認（会話）・計画の候補（会話）・画像の候補から選ぶ（会話）・ファイルの変更の確認（会話）・実行の許可（会話）・進み具合のカード（会話）・まとめのカード（会話）・次にすることの提案（会話）・設定の切り替え（会話）
- 🖼 出前の注文（会話）・在庫の問い合わせ（会話）・返品の受付（会話）・クーポンの適用（会話）・再配達の依頼（会話）・定期便の変更（会話）・ギフトの包装（会話）・名入れタオルの見積もり（会話）・割り勘（会話）・ポイント交換（会話）・予約注文（会話）・領収書の発行（会話）・映画の座席えらび（会話）・特急の列車変更（会話）・宿の部屋と泊数（会話）・美容院の空き時間（会話）・食事の席の予約（会話）・タクシーの手配（会話）・乗り換えの相談（会話）・宅配の日時変更（会話）・粗大ごみの申込（会話）・図書館の本の予約（会話）・施設の空きの確認（会話）・催しの申込（会話）・忘れ物の問い合わせ（会話）・障害の一次対応（会話）・デプロイの承認（会話）・プルリクの確認（会話）・日程調整（会話）・経費の承認（会話）・休暇の申請（会話）・議事録の要点（会話）・タスクの振り分け（会話）・当番の交代（会話）・リリース前のチェック（会話）・問い合わせの振り分け（会話）・アンケートの集計（会話）・パスワード再設定の案内（会話）・プランの変更（会話）・解約の手続き（会話）・住所変更の確認（会話）・故障の切り分けと訪問日（会話）・初期設定の手伝い（会話）・通知の設定（会話）・請求の内訳の説明（会話）・保証の確認（会話）・アカウントの引き継ぎ（会話）・アクセス権の依頼（会話）・利用状況の確認（会話）・対応の評価アンケート（会話）・単語の小テスト（会話）・宿題の進み具合（会話）・献立と買い物の分担（会話）・旅行の持ち物（会話）・家事の当番（会話）・お花見の出欠（会話）・合宿費の集金（会話）・プレゼント選びの投票（会話）・引っ越しの段取り（会話）・ペットの世話の引き継ぎ（会話）・読書会の予定（会話）・練習メニューの記録（会話）・調べものの出典カード（会話）・比較表のカード（会話）・手順のチェックリスト（会話）・下書きの確認（会話）・計画の候補（会話）・画像の候補から選ぶ（会話）・ファイルの変更の確認（会話）・実行の許可（会話）・進み具合のカード（会話）・まとめのカード（会話）・次にすることの提案（会話）・設定の切り替え（会話）

::::details 💬 会話の中の画面（絵 74・動く版 74）
:::samples 💬 会話の中の画面（絵 74・動く版 74）
**💬 出前の注文（会話）**

品書きが数えられるカードで届き、合計がその場で変わる。頼んだあとは届くまでの段取りが2枚目に出る

~~~toon
ui-mock:
  title: 出前の注文（会話）
  chrome: phone
  window_title: みなと亭（見本）
  parts[6]:
    - kind: bubble
      text: ご注文をどうぞ。数はここで選べます
    - kind: card
      title: 📋 お品書き
      close: true
      parts[5]:
        - kind: quantity
          text: 🍚 親子丼
          value: 2
          note: 780円
        - kind: quantity
          text: 🥣 みそ汁
          value: 1
          note: 120円
        - kind: pairs
          items[3]{label,value,look}:
            小計 3点,"1,680円",
            配達料,200円,
            合計,"1,880円",total
        - kind: chip
          text: 注文する
          on: true
        - kind: chip
          text: やめる
    - kind: bubble
      text: これでお願いします
      side: right
    - kind: bubble
      text: 承りました。30分ほどで届きます
      reaction: 🙏
    - kind: card
      title: 🛵 届くまで
      close: true
      parts[2]:
        - kind: timeline
          items[4]{time,text,note,state}:
            "18:32",注文を受け付けました,,done
            "18:36",お店が作っています,親子丼 2・みそ汁 1,now
            "18:51",配達員が出発,,todo
            "19:02",到着の予定,,todo
        - kind: toggle
          text: 玄関前に置いてもらう
          on: false
    - kind: input
      text: メッセージ
~~~
---
**👆 出前の注文（会話）**

動くところ: 選ぶと数と合計が変わる・スイッチで出し分ける・カードを1行にしまう・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🍱 みなと亭（見本）とのトーク
    blocks[5]:
      - type: bubbles
        items[2]{who,text,side}:
          ,出前をお願いしたいです,right
          🍱 みなと亭,ありがとうございます。下のお品書きで数を選んでください,
      - type: screen
        title: 📋 お品書き
        close: fold
        blocks[1]:
          - type: tally
            label: 🛵 きょうの出前
            unit: 円
            note: 値段は見本。注文は送られません
            items[6]{icon,text,note,value,most,count,off}:
              🍚,親子丼,みつば入り,780,9,2,
              🍛,カツカレー,辛さふつう,920,9,,
              🍜,きつねうどん,,680,9,,
              🐟,さば定食,きょうは売り切れ,880,9,,true
              🥣,みそ汁,,120,9,1,
              🛵,配達料,1回,200,1,1,
      - type: bubbles
        items[2]{who,text,side}:
          ,これでお願いします,right
          🍱 みなと亭,承りました。届くまでの流れを置いておきます,
      - type: screen
        title: 🛵 届くまで
        close: true
        blocks[2]:
          - type: stepper
            look: timeline
            label: 出前の流れ
            current: 2
            steps[4]{time,label,note}:
              "18:32",注文を受け付けました,
              "18:36",お店が作っています,親子丼 2・みそ汁 1
              "18:51",配達員が出発,自転車で向かいます
              "19:02",到着の予定,
          - type: switch
            label: 🚪 玄関前に置いてもらう
            on: false
            blocks[1]:
              - type: notice
                tone: info
                title: 置き配
                text: 階段の手前に置き、呼び鈴を1回鳴らします
            off[1]:
              - type: text
                text: 手渡しでお届けします
                muted: true
      - type: bubbles
        items[2]{who,text,side,reaction}:
          ,ありがとう。待ってます,right,
          🍱 みなと亭,出発したらまたお知らせします,,🛵
~~~
---
**💬 在庫の問い合わせ（会話）**

サイズの在庫を聞くと、色とサイズの在庫表がカードで返り、最後の1足の取り置きを尋ねられる

~~~toon
ui-mock:
  title: 在庫の問い合わせ（会話）
  chrome: phone
  window_title: くつの青葉（見本）
  parts[6]:
    - kind: bubble
      text: 布のスニーカー、紺の24.0はありますか
      side: right
    - kind: bubble
      text: お調べしました。いまの在庫です
    - kind: card
      title: 📦 いまの在庫
      close: true
      parts[4]:
        - kind: cells
          look: grid
          header: true
          rows[4]:
            - [5]: 色＼cm,"23.0","23.5","24.0","24.5"
            - [5]: ⚪ 白,○,残3,○,無
            - [5]: 🔵 紺,○,○,残1,○
            - [5]: 🟡 黄,無,○,○,無
          chosen[1]: r3c4
          off[1]: 無
          tones[2]{cell,tone}:
            残3,warning
            残1,warning
        - kind: toast
          icon: ⏳
          tone: warning
          text: 紺・24.0cm は残り1足です
        - kind: chip
          text: 取り置きする
          on: true
        - kind: chip
          text: 入荷を知らせて
    - kind: bubble
      text: 12月30日まで青葉台店でお取り置きします
    - kind: card
      title: 🏷 取り置き
      close: true
      parts[2]:
        - kind: pairs
          items[4]{label,value,look}:
            品,紺 24.0cm,
            値段,"6,480円",
            受け取る店,青葉台店,
            期限,12月30日まで,
        - kind: checklist
          items[2]{text,checked}:
            このトークを店員に見せる,false
            ふだんの靴下で試す,false
    - kind: input
      leading: 📷
      text: メッセージ
~~~
---
**👆 在庫の問い合わせ（会話）**

動くところ: 札で絞り込む・印を付ける・カードを1行にしまう・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 👟 くつの青葉（見本）とのトーク
    blocks[5]:
      - type: bubbles
        items[2]{who,text,side}:
          ,布のスニーカー、紺の24.0はありますか,right
          👟 くつの青葉,お調べしました。色を押すと、その色の在庫だけになります,
      - type: screen
        title: 📦 いまの在庫
        close: fold
        blocks[1]:
          - type: filter
            label: 色
            one: true
            tags[3]: ⚪ 白,🔵 紺,🟡 黄
            items[9]{icon,text,tags}:
              ○,白 23.0cm あり,⚪ 白
              △,白 23.5cm 残り3足,⚪ 白
              ○,白 24.0cm あり,⚪ 白
              ○,紺 23.0cm あり,🔵 紺
              ○,紺 23.5cm あり,🔵 紺
              △,紺 24.0cm 残り1足,🔵 紺
              ○,紺 24.5cm あり,🔵 紺
              ○,黄 23.5cm あり,🟡 黄
              ○,黄 24.0cm あり,🟡 黄
      - type: bubbles
        items[2]{who,text,side}:
          ,最後の1足ですね。取り置きできますか,right
          👟 くつの青葉,できます。内容をご確認ください,
      - type: screen
        title: 🏷 取り置き
        close: true
        blocks[2]:
          - type: kv
            rows[4]:
              - [2]: 品,軽い布のスニーカー 紺 24.0cm
              - [2]: 値段,"6,480円"
              - [2]: 受け取る店,青葉台店（見本）
              - [2]: 期限,12月30日（水）閉店まで
          - type: checklist
            title: 来店のときに
            items[2]{text,note}:
              このトークを店員に見せる,
              ふだんの靴下で試す,
      - type: bubbles
        items[2]{who,text,side,reaction}:
          ,あした行きます,right,
          👟 くつの青葉,お待ちしています,,👍
~~~
---
**💬 返品の受付（会話）**

返品の条件を確かめ、返し方を選ぶと、戻る金額までが会話の中で決まる

~~~toon
ui-mock:
  title: 返品の受付（会話）
  chrome: phone
  window_title: ひかり商店 サポート（見本）
  parts[5]:
    - kind: bubble
      text: 届いた靴が小さかったので返品したいです
      side: right
    - kind: card
      title: ☑ 返品できるか
      close: true
      parts[2]:
        - kind: rows
          items[1]{text,icon,note}:
            軽い布のスニーカー 紺,👟,1月4日まで
        - kind: checklist
          items[3]{text,checked}:
            室内で試しただけ,true
            箱と値札がそろっている,true
            交換でなく返金を希望,false
    - kind: card
      title: 📮 返し方と戻る金額
      close: true
      parts[4]:
        - kind: radio
          items[3]: 店に持ち込む,集荷,受付所
          selected: 2
        - kind: pairs
          items[3]{label,value,look}:
            商品の代金,"6,480円",
            返送料,－800円,
            戻る金額,"5,680円",total
        - kind: chip
          text: 申し込む
          on: true
        - kind: chip
          text: 交換にする
    - kind: bubble
      text: 受け付けました。集荷は12月30日の午前です
    - kind: input
      text: メッセージ
~~~
---
**👆 返品の受付（会話）**

動くところ: タブで切り替える・印を付ける・カードを1行にしまう・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🛍 ひかり商店 サポート（見本）
    blocks[5]:
      - type: bubbles
        items[2]{who,text,side}:
          ,届いた靴が小さかったので返品したいです,right
          🛍 サポート,承ります。まず品物の状態を教えてください,
      - type: screen
        title: ☑ 返品できるか
        note: 軽い布のスニーカー 紺 24.0cm ・ 返品は1月4日まで
        close: fold
        blocks[1]:
          - type: checklist
            title: 当てはまるものに印
            items[4]{text,checked,note}:
              室内で試しただけ,true,
              箱と値札がそろっている,true,
              届いてから14日以内,true,12月21日お届け
              交換でなく返金を希望,,印が無ければ交換のご案内
      - type: bubbles
        items[1]{who,text}:
          🛍 サポート,ありがとうございます。返し方を選んでください
      - type: screen
        title: 📮 返し方と戻る金額
        close: true
        blocks[1]:
          - type: tabs
            look: segments
            tabs[3]:
              - label: 🏬 店に持ち込む
                blocks[1]:
                  - type: kv
                    rows[3]:
                      - [2]: 返送料,0円
                      - [2]: 戻る金額,"6,480円"
                      - [2]: 場所,青葉台店のサービス窓口（見本）
              - label: 🚚 集荷
                blocks[1]:
                  - type: kv
                    rows[3]:
                      - [2]: 返送料,800円
                      - [2]: 戻る金額,"5,680円"
                      - [2]: 集荷,12月30日（水）午前
              - label: 📦 受付所
                blocks[1]:
                  - type: kv
                    rows[3]:
                      - [2]: 返送料,500円
                      - [2]: 戻る金額,"5,980円"
                      - [2]: 場所,近くの受付所で印を見せる
      - type: bubbles
        items[2]{who,text,side}:
          ,集荷でお願いします,right
          🛍 サポート,受け付けました。受け取りの確認から3〜5日で返金します,
~~~
---
**💬 クーポンの適用（会話）**

店からクーポンがカードで届き、入れると使う前と後の値段が並ぶ

~~~toon
ui-mock:
  title: クーポンの適用（会話）
  chrome: phone
  theme: light
  window_title: くらしの市（見本）
  parts[5]:
    - kind: bubble
      text: 使えるクーポンはありますか
      side: right
    - kind: bubble
      text: 1枚あります。かごの中身に使えます
    - kind: card
      title: 🎫 クーポン
      close: true
      parts[4]:
        - kind: card
          title: 🎫 300円引
          text: "日用品 2,000円以上"
          note: 1月15日まで・何度でも
          action: 使う
          tone: accent
        - kind: pairs
          items[4]{label,value,look}:
            商品の小計,"3,360円",
            クーポン,－300円,
            前の合計,"3,910円",strike
            合計（送料込み）,"3,610円",total
        - kind: chip
          text: 使う
          on: true
          tone: success
        - kind: chip
          text: 今回は使わない
    - kind: bubble
      text: 300円引きを入れました
      reaction: 🎉
    - kind: input
      leading: 🎫
      text: コードを入力
~~~
---
**👆 クーポンの適用（会話）**

動くところ: スイッチで出し分ける・開け閉めする・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🧺 くらしの市（見本）とのトーク
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          ,使えるクーポンはありますか,right
          🧺 くらしの市,1枚あります。スイッチを入れると値段が変わります,
      - type: screen
        title: 🎫 クーポン
        close: true
        blocks[2]:
          - type: switch
            label: 🎫 300円引きを使う
            note: "日用品 2,000円以上・1月15日まで"
            on: false
            blocks[1]:
              - type: kv
                rows[4]:
                  - [2]: 商品の小計,"3,360円"
                  - [2]: 送料,550円
                  - [2]: クーポン,－300円
                  - [2]: 合計,"3,610円"
            off[1]:
              - type: kv
                rows[3]:
                  - [2]: 商品の小計,"3,360円"
                  - [2]: 送料,550円
                  - [2]: 合計,"3,910円"
          - type: accordion
            one: true
            items[2]{text,note}:
              ほかの割引と一緒に使える？,いいえ。1回の注文に1枚です
              返品したら？,クーポンは戻り、期限まで使えます
      - type: bubbles
        items[2]{who,text,side,reaction}:
          ,使います,right,
          🧺 くらしの市,300円引きを入れました。お会計に進めます,,🎉
~~~
---
**💬 再配達の依頼（会話）**

不在のあと、荷物の経過と、日と時間帯を選ぶカードが届く

~~~toon
ui-mock:
  title: 再配達の依頼（会話）
  chrome: phone
  theme: dark
  window_title: しらなみ便（見本）
  parts[6]:
    - kind: bubble
      text: ご不在でしたので持ち帰りました
    - kind: card
      title: 📦 荷物のようす
      close: true
      parts[1]:
        - kind: timeline
          items[3]{time,text,note,state}:
            "09:10",営業所を出発,,done
            "14:22",ご不在,不在票を入れました,done
            あす,再配達,日時を選んでください,now
    - kind: card
      title: 🗓 再配達の日時
      close: true
      parts[4]:
        - kind: cells
          look: keys
          header: true
          rows[4]:
            - [4]: 時間,12/29,12/30,12/31
            - [4]: 午前,×,○,○
            - [4]: 14-16時,○,○,×
            - [4]: 19-21時,○,○,×
          chosen[1]: r4c2
          off[1]: ×
        - kind: toggle
          text: 宅配ボックスに入れてよい
          on: false
        - kind: chip
          text: この日時で頼む
          on: true
        - kind: chip
          text: 営業所で受け取る
    - kind: bubble
      text: あすの夜でお願いします
      side: right
    - kind: bubble
      text: 12月29日 19-21時に伺います
    - kind: input
      text: メッセージ
~~~
---
**👆 再配達の依頼（会話）**

動くところ: 札で絞り込む・スイッチで出し分ける・カードを1行にしまう・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🚚 しらなみ便（見本）とのトーク
    blocks[5]:
      - type: bubbles
        items[1]{who,text}:
          🚚 しらなみ便,ご不在でしたので持ち帰りました。荷物のようすです
      - type: screen
        title: 📦 荷物のようす
        note: 送り状 0000-0000-0000（見本）
        close: fold
        blocks[1]:
          - type: stepper
            look: timeline
            label: 荷物の足どり
            current: 4
            steps[4]{time,label,note}:
              12/27,お店が発送,ひかり商店（見本）
              "09:10",営業所を出発,
              "14:22",ご不在,不在票を入れました
              これから,再配達,日時を選んでください
      - type: bubbles
        items[1]{who,text}:
          🚚 しらなみ便,日を押すと、その日の空いている時間だけになります
      - type: screen
        title: 🗓 再配達の日時
        close: true
        blocks[2]:
          - type: filter
            label: 日
            one: true
            tags[3]: 12/29（火）,12/30（水）,12/31（木）
            items[7]{icon,text,tags}:
              🌤,12/29 14-16時,12/29（火）
              🌙,12/29 19-21時,12/29（火）
              🌅,12/30 午前,12/30（水）
              🌤,12/30 14-16時,12/30（水）
              🌙,12/30 19-21時,12/30（水）
              🌅,12/31 午前,12/31（木）
              🏢,営業所で受け取る 9-18時,12/29（火）|12/30（水）|12/31（木）
          - type: switch
            label: 🚪 宅配ボックスに入れてよい
            on: false
            blocks[1]:
              - type: text
                text: 不在でも宅配ボックスに入れ、番号を紙でお知らせします
            off[1]:
              - type: text
                text: 手渡しのみ。ご不在のときはまた持ち帰ります
                muted: true
      - type: bubbles
        items[2]{who,text,side}:
          ,あすの夜でお願いします,right
          🚚 しらなみ便,12月29日（火）19-21時に伺います,
~~~
---
**💬 定期便の変更（会話）**

パソコンのチャットで家の残りを見て、届く間隔を変えるか1回休むかをカードで決める

~~~toon
ui-mock:
  title: 定期便の変更（会話）
  chrome: window
  window_title: まめの木 定期便（見本）
  parts[4]:
    - kind: bubble
      text: コーヒー豆が余ってきました。間隔を変えたいです
      side: right
    - kind: card
      title: 🔁 定期便の変更
      close: true
      parts[5]:
        - kind: bars
          items[3]{label,from,value,note,tone}:
            ☕ コーヒー豆,0,85,あと40日,success
            🧼 洗濯洗剤,0,40,あと18日,warning
            🐈 猫の砂,0,15,あと4日,danger
        - kind: select
          text: コーヒー豆の間隔
          items[2]: 2か月ごと,1袋
        - kind: toggle
          text: 1月のお届けを1回休む
          on: true
        - kind: pairs
          items[3]{label,value,look}:
            次のお届け,2月8日（月）,
            1月のお支払い,"1,480円",strike
            変更後,"0円",total
        - kind: chip
          text: 変更を保存
          on: true
    - kind: bubble
      text: 1月は休み、2月から2か月ごとにしました
    - kind: input
      text: メッセージ
      trailing: ➤
~~~
---
**👆 定期便の変更（会話）**

動くところ: タブで切り替える・スイッチで出し分ける・✕ でカードを片づける・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: ☕ まめの木 定期便（見本）
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          ,コーヒー豆が余ってきました。間隔を変えたいです,right
          ☕ まめの木,かしこまりました。間隔を選ぶと、届く日が入れ替わります,
      - type: screen
        title: 🔁 定期便の変更
        close: true
        blocks[3]:
          - type: progress
            label: ☕ 家に残っている豆（目安）
            value: 85
            maximum: 100
          - type: tabs
            look: select
            tabs[3]:
              - label: 1か月ごと
                blocks[1]:
                  - type: stepper
                    look: timeline
                    label: 1か月ごとの届く日
                    steps[3]{time,label,note}:
                      1月8日,☕ 1袋,"1,480円"
                      2月8日,☕ 1袋,"1,480円"
                      3月8日,☕ 1袋,"1,480円"
              - label: 2か月ごと
                blocks[1]:
                  - type: stepper
                    look: timeline
                    label: 2か月ごとの届く日
                    steps[2]{time,label,note}:
                      2月8日,☕ 1袋,"1,480円"
                      4月8日,☕ 1袋,"1,480円"
              - label: 3か月ごと
                blocks[1]:
                  - type: stepper
                    look: timeline
                    label: 3か月ごとの届く日
                    steps[2]{time,label,note}:
                      3月8日,☕ 1袋,"1,480円"
                      6月8日,☕ 1袋,"1,480円"
          - type: switch
            label: ⏸ 次の1回を休む
            note: 締め切りは届く日の3日前
            on: false
            blocks[1]:
              - type: notice
                tone: info
                title: 1回休み
                text: 次の1回分は届かず、お支払いもありません
            off[1]:
              - type: text
                text: 休まずに届きます
                muted: true
      - type: bubbles
        items[2]{who,text,side}:
          ,2か月ごとにして、次は休みます,right
          ☕ まめの木,承りました。変更の控えをメールでも送ります,
~~~
---
**💬 ギフトの包装（会話）**

包装紙・リボン・メッセージカードを選ぶと、追加の料金が足されていく

~~~toon
ui-mock:
  title: ギフトの包装（会話）
  chrome: phone
  window_title: 菓子のこはる（見本）
  parts[5]:
    - kind: bubble
      text: 贈り物にしたいのですが包めますか
      side: right
    - kind: bubble
      text: はい。包み方をお選びください
    - kind: card
      title: 🎁 包み方
      close: true
      parts[5]:
        - kind: gallery
          columns: 3
          items[3]{title,note,art,tone}:
            和紙,110円,🎁,accent
            水玉,110円,🎀,
            のし紙,0円,🧧,
        - kind: toggle
          text: 値札を外す
          on: true
        - kind: field
          label: メッセージカード
          text: いつもありがとう
          note: 20字まで
        - kind: pairs
          items[3]{label,value,look}:
            焼き菓子 12個入り,"2,160円",
            包装 和紙・カード,160円,
            合計,"2,320円",total
        - kind: chip
          text: これで包む
          on: true
    - kind: bubble
      text: 和紙でお包みします
      reaction: 🎁
    - kind: input
      text: メッセージ
~~~
---
**👆 ギフトの包装（会話）**

動くところ: 選ぶと数と合計が変わる・印を付ける・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🍪 菓子のこはる（見本）とのトーク
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          ,贈り物にしたいのですが包めますか,right
          🍪 菓子のこはる,はい。包み方を押すと合計が変わります,
      - type: screen
        title: 🎁 包み方
        note: 焼き菓子 12個入り 2160円 は入れてあります
        close: true
        blocks[2]:
          - type: tally
            label: 🎁 包装とおまけ
            unit: 円
            note: 包装紙はどれか1つ。値段は見本です
            items[7]{icon,text,value,most,count,off}:
              🍪,焼き菓子 12個,2160,1,1,
              🎁,和紙,110,1,,
              🎀,水玉,110,1,,
              🧧,のし紙,0,1,,
              💌,カード,50,1,,
              🛍,手さげ袋,30,3,,
              🌸,季節の箱,330,1,,true
          - type: checklist
            title: 包む前の確認
            items[3]{text,checked,note}:
              値札を外す,true,
              納品書を入れない,true,金額の分かる紙を同封しません
              届け先は別の住所,,
      - type: bubbles
        items[2]{who,text,side,reaction}:
          ,和紙とカードでお願いします,right,
          🍪 菓子のこはる,和紙でお包みします。カードの文は次に伺います,,🎁
~~~
---
**💬 名入れタオルの見積もり（会話）**

店のページの相談窓で、枚数と加工を変えると合計が変わる見積もりカード

~~~toon
ui-mock:
  title: 名入れタオルの見積もり（会話）
  chrome: browser
  window_title: towel.example.com／相談（見本）
  parts[5]:
    - kind: bubble
      text: 町内会の名入れタオルを50枚ほど考えています
      side: right
    - kind: bubble
      text: ありがとうございます。枚数で単価が変わります
    - kind: card
      title: 📊 枚数と単価
      close: true
      parts[1]:
        - kind: table
          rows[4]:
            - [3]: 枚数,1枚,版代
            - [3]: 30枚〜,290円,"3,300円"
            - [3]: 50枚〜,260円,"3,300円"
            - [3]: 100枚〜,230円,0円
    - kind: card
      title: 🧮 見積もり
      close: true
      parts[4]:
        - kind: quantity
          text: 白タオル 1色刷り
          value: 50
          note: 260円
        - kind: pairs
          items[4]{label,value,look}:
            タオル 50枚,"13,000円",
            版代,"3,300円",
            のし袋入れ 50枚,"1,000円",
            見積もり（税込）,"17,300円",total
        - kind: chip
          text: この内容で見積書
          on: true
        - kind: chip
          text: 100枚でも見る
    - kind: input
      leading: 📎
      text: メッセージ
~~~
---
**👆 名入れタオルの見積もり（会話）**

動くところ: 選ぶと数と合計が変わる・開け閉めする・カードを1行にしまう・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: 🧣 タオルのあさひ 相談窓口（見本）
    blocks[5]:
      - type: bubbles
        items[2]{who,text,side}:
          ,町内会の名入れタオルを50枚ほど考えています,right
          🧣 担当 見本,ありがとうございます。10枚ずつ足して合計を見られます,
      - type: screen
        title: 🧮 見積もり
        close: fold
        blocks[2]:
          - type: tally
            id: towel-estimate
            label: 🧣 名入れタオル（50枚〜の単価）
            unit: 円
            note: 10枚1組で90枚まで数えます。値段は見本で、注文は送られません
            items[5]{icon,text,note,value,most,count}:
              🧣,白タオル 10枚,1色刷り・1枚 260円,2600,9,5
              🖨,版代,1回だけ,3300,1,1
              🎨,刷る色を1色足す,10枚あたり,400,9,
              🎀,のし袋に入れる,10枚あたり,200,9,5
              🚚,送料,1か所,880,3,
          - type: accordion
            items[2]{text,note}:
              📅 納期,原稿が決まってから約2週間
              🖋 原稿,手書きの写真でも受け付けます
      - type: bubbles
        items[1]{who,text}:
          🧣 担当 見本,枚数ごとの単価も置いておきます
      - type: screen
        title: 📊 枚数と単価
        close: true
        blocks[1]:
          - type: table
            caption: 白タオル 1色刷り
            headers[3]: 枚数,1枚,版代
            rows[3]:
              - [3]: 30枚〜,290円,"3,300円"
              - [3]: 50枚〜,260円,"3,300円"
              - [3]: 100枚〜,230円,0円
      - type: bubbles
        items[2]{who,text,side}:
          ,50枚とのし袋で見積書をください,right
          🧣 担当 見本,かしこまりました。見積書（見本）をこのあと送ります,
~~~
---
**💬 割り勘（会話）**

食事のあとのグループで、会計がカードで出て、人数を切り替え、払った人に印を付ける

~~~toon
ui-mock:
  title: 割り勘（会話）
  chrome: phone
  window_title: 忘年会の4人
  parts[4]:
    - kind: bubble
      text: きのうの分、まとめて払っておいたよ
    - kind: card
      title: 🧾 きのうの割り勘
      close: true
      parts[6]:
        - kind: pairs
          items[3]{label,value,look}:
            鍋のコース 4人,"14,000円",
            飲み物,"3,600円",
            合計,"17,600円",total
        - kind: tabs
          look: segments
          items[3]: 3人,4人,5人
          selected: 2
        - kind: stats
          items[2]{label,value}:
            1人あたり,"4,400円"
            集まった額,"8,800円"
        - kind: checklist
          items[3]{text,checked}:
            見本 花子,true
            見本 次郎,true
            見本 三奈,false
        - kind: chip
          text: 払ったよ
          on: true
        - kind: chip
          text: あとで払う
    - kind: bubble
      text: 送りました。ごちそうさま
      side: right
      reaction: 🍲
    - kind: input
      text: メッセージ
~~~
---
**👆 割り勘（会話）**

動くところ: タブで切り替える・印を付ける・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🍲 忘年会の4人
    blocks[3]:
      - type: bubbles
        items[3]{who,text,side}:
          見本 太郎,きのうの分、まとめて払っておいたよ。割り勘の表を置くね,
          見本 花子,ありがとう,
          ,助かる,right
      - type: screen
        title: 🧾 きのうの割り勘
        note: 灯台食堂（見本）12月27日
        close: true
        blocks[3]:
          - type: kv
            rows[3]:
              - [2]: 鍋のコース,"14,000円"
              - [2]: 飲み物,"3,600円"
              - [2]: 合計,"17,600円"
          - type: tabs
            look: segments
            tabs[3]:
              - label: 均等に4人
                blocks[1]:
                  - type: stats
                    items[2]:
                      - [2]: 1人あたり,"4,400円"
                      - [2]: 太郎に送る人,3人
              - label: 飲まない人は別
                blocks[1]:
                  - type: table
                    headers[2]: だれ,払う額
                    rows[2]:
                      - [2]: 飲んだ 3人,"4,700円"
                      - [2]: 飲まない 1人,"3,500円"
              - label: 100円の位で丸める
                blocks[1]:
                  - type: stats
                    items[2]:
                      - [2]: 3人が払う,"4,500円"
                      - [2]: 太郎の分,"4,100円"
          - type: checklist
            title: 💴 太郎に払った人
            items[3]{text,checked,note}:
              見本 花子,true,
              見本 次郎,true,
              見本 三奈,,
      - type: bubbles
        items[2]{who,text,side,reaction}:
          ,送りました。ごちそうさま,right,🍲
          見本 太郎,受け取った。あと1人,,
~~~
---
**💬 ポイント交換（会話）**

残りのポイントと、数えると使うポイントが分かる交換品のカード

~~~toon
ui-mock:
  title: ポイント交換（会話）
  chrome: phone
  window_title: あおばポイント（見本）
  parts[5]:
    - kind: bubble
      text: たまったポイントを交換したいです
      side: right
    - kind: card
      title: 🪙 いまのポイント
      close: true
      parts[2]:
        - kind: text
          text: "1,240 pt"
          look: display
        - kind: progress
          text: うち 300pt は1月31日で切れます
          value: 24
    - kind: card
      title: 🎁 交換できる品
      close: true
      parts[4]:
        - kind: rows
          items[3]{text,icon,note}:
            お買い物券 500円,🎫,500pt
            エコバッグ,👜,300pt
            寄付 1口,🌱,100pt
        - kind: quantity
          text: お買い物券 500円
          value: 2
          note: 500pt
        - kind: pairs
          items[2]{label,value,look}:
            使うポイント,"1,000pt",
            残り,240pt,total
        - kind: chip
          text: 交換する
          on: true
    - kind: bubble
      text: お買い物券 2枚を発行しました
      reaction: ✨
    - kind: input
      text: メッセージ
~~~
---
**👆 ポイント交換（会話）**

動くところ: 選ぶと数と合計が変わる・カードを1行にしまう・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🪙 あおばポイント（見本）
    blocks[5]:
      - type: bubbles
        items[2]{who,text,side}:
          ,たまったポイントを交換したいです,right
          🪙 あおばポイント,いまのポイントです,
      - type: screen
        title: 🪙 いまのポイント
        close: fold
        blocks[2]:
          - type: stats
            items[2]:
              - [2]: 持っている,"1,240 pt"
              - [2]: 1月31日で切れる,300 pt
          - type: progress
            label: 次の会員ランクまで（1,240 ／ 2,000 pt）
            value: 1240
            maximum: 2000
      - type: bubbles
        items[1]{who,text}:
          🪙 あおばポイント,交換できる品です。数を選ぶと使うポイントが出ます
      - type: screen
        title: 🎁 交換できる品
        close: true
        blocks[1]:
          - type: tally
            label: 🎁 交換する品
            unit: pt
            note: 合計が 1240 pt を超えない分だけ交換できます（見本）
            items[5]{icon,text,note,value,most,count,off}:
              🎫,お買い物券 500円,次の買い物から,500,2,2,
              👜,エコバッグ,店で受け取り,300,1,,
              ☕,コーヒー 1杯,店内の喫茶で,150,5,,
              🌱,寄付 1口,地域の花だん,100,9,,
              🧸,ぬいぐるみ,2000 pt から,2000,1,,true
      - type: bubbles
        items[2]{who,text,side,reaction}:
          ,お買い物券 2枚にします,right,
          🪙 あおばポイント,発行しました。残りは 240 pt です,,✨
~~~
---
**💬 予約注文（会話）**

発売前の本を会話の中で予約する。届く日と受け取り方、お知らせの切り替えがカードに入る

~~~toon
ui-mock:
  title: 予約注文（会話）
  chrome: phone
  window_title: 本のしおり堂（見本）
  parts[4]:
    - kind: bubble
      text: 来月出る「海べの図鑑」を予約できますか
      side: right
    - kind: card
      title: 📘 海べの図鑑の予約
      close: true
      parts[6]:
        - kind: card
          title: 📘 海べの図鑑（見本）
          text: "2月12日 発売・2,640円"
          note: 予約の特典 しおり1枚
          tone: info
        - kind: stepper
          items[4]: 予約,入荷,発送,お届け
          selected: 1
        - kind: radio
          items[2]: 店で受け取る,家に届ける
          selected: 1
        - kind: toggle
          text: 入荷したら知らせる
          on: true
        - kind: chip
          text: 予約する
          on: true
        - kind: chip
          text: 発売日に考える
    - kind: bubble
      text: ご予約を承りました。お支払いは受け取りのときです
    - kind: input
      text: メッセージ
~~~
---
**👆 予約注文（会話）**

動くところ: タブで切り替える・スイッチで出し分ける・✕ でカードを片づける・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 📚 本のしおり堂（見本）とのトーク
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          ,来月出る「海べの図鑑」を予約できますか,right
          📚 しおり堂,できます。受け取り方で届く日が変わります,
      - type: screen
        title: 📘 海べの図鑑（見本）の予約
        note: 2月12日 発売・2640円・特典 しおり1枚
        close: true
        blocks[3]:
          - type: stepper
            label: 予約の進み
            current: 1
            steps[4]{label,note}:
              予約,いまここ
              入荷,2月11日ごろ
              発送,家に届ける場合
              お届け,
          - type: tabs
            look: segments
            tabs[2]:
              - label: 🏬 店で受け取る
                blocks[1]:
                  - type: stepper
                    look: timeline
                    label: 店で受け取る
                    steps[3]{time,label,note}:
                      2月11日,店に入荷,お知らせを送ります
                      2月12日,発売日から受け取れる,レジで名前を伝える
                      2月26日,取り置きの期限,すぎると予約は取り消し
              - label: 🏠 家に届ける
                blocks[1]:
                  - type: stepper
                    look: timeline
                    label: 家に届ける
                    steps[3]{time,label,note}:
                      2月11日,倉庫に入荷,
                      2月12日,発送,送料 330円
                      2月13日,お届け,ポストに入ります
          - type: switch
            label: 🔔 入荷したら知らせる
            on: true
            blocks[1]:
              - type: text
                text: 入荷した日に、このトークへお知らせします
            off[1]:
              - type: text
                text: お知らせは送りません。発売日にご来店ください
                muted: true
      - type: bubbles
        items[2]{who,text,side}:
          ,店で受け取ります,right
          📚 しおり堂,ご予約を承りました。お支払いは受け取りのときです,
~~~
---
**💬 領収書の発行（会話）**

パソコンの窓口で、入れる注文に印を付け、ただし書きを選んでから領収書を出す

~~~toon
ui-mock:
  title: 領収書の発行（会話）
  chrome: window
  window_title: ひかり商店 サポート（見本）
  parts[5]:
    - kind: bubble
      text: 12月の注文の領収書をお願いします
      side: right
    - kind: card
      title: 🗂 12月の注文
      close: true
      parts[1]:
        - kind: checklist
          items[2]{text,checked}:
            "12月27日 日用品 3,610円",true
            "12月19日 くつ 6,480円",false
    - kind: card
      title: 🧾 領収書の内容
      close: true
      parts[5]:
        - kind: field
          label: 宛名
          text: みさき町内会 御中
          note: 空欄なら注文した人の名前
        - kind: radio
          items[3]: お品代として,事務用品代として,書かない
          selected: 1
        - kind: pairs
          items[3]{label,value,look}:
            10% 対象,"3,282円",muted
            消費税,328円,muted
            領収金額,"3,610円",total
        - kind: chip
          text: 発行する
          on: true
        - kind: chip
          text: 内容を直す
    - kind: bubble
      text: 発行しました。注文の履歴からも開けます
    - kind: input
      text: メッセージ
~~~
---
**👆 領収書の発行（会話）**

動くところ: タブで切り替える・印を付ける・開け閉めする・カードを1行にしまう

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 🧾 ひかり商店 サポート（見本）
    blocks[5]:
      - type: bubbles
        items[2]{who,text,side}:
          ,12月の注文の領収書をお願いします,right
          🧾 サポート,承ります。領収書にする注文に印を付けてください,
      - type: screen
        title: 🗂 12月の注文
        close: fold
        blocks[1]:
          - type: checklist
            title: 領収書にする注文
            items[3]{text,checked,note}:
              12月27日 日用品 3点,true,3610円
              12月19日 くつ 1点,,6480円
              12月5日 文具 2点,,1284円（発行ずみ）
      - type: bubbles
        items[1]{who,text}:
          🧾 サポート,但し書きを選ぶと、見本が入れ替わります
      - type: screen
        title: 🧾 領収書の見本
        close: true
        blocks[2]:
          - type: tabs
            look: select
            tabs[3]:
              - label: お品代として
                blocks[1]:
                  - type: kv
                    rows[4]:
                      - [2]: 宛名,みさき町内会 御中
                      - [2]: 領収金額,"3,610円（うち消費税 328円）"
                      - [2]: 但し書き,お品代として
                      - [2]: 発行日,2026年12月28日
              - label: 事務用品代として
                blocks[1]:
                  - type: kv
                    rows[4]:
                      - [2]: 宛名,みさき町内会 御中
                      - [2]: 領収金額,"3,610円（うち消費税 328円）"
                      - [2]: 但し書き,事務用品代として
                      - [2]: 発行日,2026年12月28日
              - label: 書かない
                blocks[1]:
                  - type: kv
                    rows[3]:
                      - [2]: 宛名,みさき町内会 御中
                      - [2]: 領収金額,"3,610円（うち消費税 328円）"
                      - [2]: 発行日,2026年12月28日
          - type: accordion
            one: true
            items[2]{text,note}:
              もう一度出せる？,2回目からは「再発行」と入ります
              宛名を直したい,発行の前ならこのトークで伝えてください
      - type: bubbles
        items[2]{who,text,side}:
          ,お品代でお願いします,right
          🧾 サポート,発行しました（見本）。注文の履歴からも開けます,
~~~
---
**💬 映画の座席えらび（会話）**

座席表が会話の中に出て、2席選んだらカードを片づける

~~~toon
ui-mock:
  title: 映画の座席えらび（会話）
  chrome: phone
  window_title: 🎬 ほしぞらシネマ（見本）
  parts[7]:
    - kind: bubble
      text: 土曜 14:20 の回、2席お願いします
      side: right
    - kind: bubble
      text: スクリーン3の空きです。席を押してください
    - kind: card
      title: 💺 スクリーン3 土曜 14:20
      close: true
      parts[3]:
        - kind: cells
          header: true
          rows[5]:
            - [7]: "",1,2,3,4,5,6
            - [7]: E,E1,E2,E3,E4,E5,E6
            - [7]: F,F1,F2,F3,F4,F5,F6
            - [7]: G,G1,G2,G3,G4,G5,G6
            - [7]: H,H1,H2,H3,H4,H5,H6
          chosen[2]: G3,G4
          off[6]: E3,E4,F2,F3,F4,H1
        - kind: pairs
          items[2]{label,value,look}:
            G3・G4 一般 2枚,"3,800円",
            合計,"3,800円",total
        - kind: chip
          text: この席で決定
          on: true
    - kind: chip
      text: 別の回を見る
    - kind: bubble
      text: G3・G4 を10分間おさえました
    - kind: card
      title: 🍿 売店の事前注文
      close: true
      parts[3]:
        - kind: quantity
          text: 🍿 ポップコーン 塩・M
          value: 1
          note: 480円
        - kind: quantity
          text: 🥤 ソーダ M
          value: 2
          note: 350円
        - kind: pairs
          items[1]{label,value,look}:
            合計,"1,180円",total
    - kind: input
      text: メッセージ
      leading: ＋
~~~
---
**👆 映画の座席えらび（会話）**

動くところ: 選ぶと数と合計が変わる・カードを1行にしまう・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🎬 ほしぞらシネマとのトーク
    blocks[4]:
      - type: bubbles
        items[2]{who,text,side}:
          わたし,土曜 14:20 の回、2席お願いします,right
          🎬 ほしぞらシネマ,スクリーン3の空きです。席を押してください,
      - type: screen
        title: 💺 スクリーン3　土曜 14:20
        note: ⬆ 前がスクリーン。薄い席は予約ずみ
        close: fold
        blocks[1]:
          - type: tally
            label: 席
            look: cells
            columns: 6
            unit: 円
            note: 1席 1900円。見本なので予約は送られません
            items[24]{text,value,count,off}:
              E1,1900,,
              E2,1900,,
              E3,1900,,true
              E4,1900,,true
              E5,1900,,
              E6,1900,,
              F1,1900,,
              F2,1900,,true
              F3,1900,,true
              F4,1900,,true
              F5,1900,,
              F6,1900,,
              G1,1900,,
              G2,1900,,
              G3,1900,1,
              G4,1900,1,
              G5,1900,,
              G6,1900,,
              H1,1900,,true
              H2,1900,,
              H3,1900,,
              H4,1900,,
              H5,1900,,
              H6,1900,,
      - type: bubbles
        items[2]{who,text,side}:
          わたし,G3 と G4 でお願いします,right
          🎬 ほしぞらシネマ,10分間おさえました。窓口で番号 0000 をお伝えください,
      - type: screen
        title: 🍿 売店の事前注文
        close: true
        blocks[1]:
          - type: tally
            label: 売店
            unit: 円
            items[3]{icon,text,note,value,most}:
              🍿,ポップコーン,塩・M,480,4
              🥤,ソーダ,M,350,4
              🌭,ホットドッグ,,520,4
~~~
---
**💬 特急の列車変更（会話）**

あとの列車がタブで並び、見比べてから返事をする

~~~toon
ui-mock:
  title: 特急の列車変更（会話）
  chrome: phone
  window_title: 🚄 しおかぜ鉄道 窓口（見本）
  parts[6]:
    - kind: bubble
      text: 9:12 の特急に間に合いません。後の列車に替えたいです
      side: right
    - kind: bubble
      text: 手数料なしで替えられる列車です
    - kind: card
      title: 🚄 替える列車
      close: true
      parts[4]:
        - kind: tabs
          look: segments
          items[3]: "10:12","11:12","12:12"
          selected: 2
        - kind: pairs
          items[4]{label,value,look}:
            いまの列車,しらなみ7号 09:12,strike
            替える列車,しらなみ11号 11:12,
            席,3号車 6A（窓ぎわ）,
            差額,0円,total
        - kind: chip
          text: この列車に替える
          on: true
        - kind: chip
          text: 払い戻す
    - kind: bubble
      text: 替えました。きっぷは新しい番号で出ます
      reaction: 👍
    - kind: card
      title: 🎫 新しいきっぷ
      close: true
      parts[1]:
        - kind: barcode
          look: qr
          text: しらなみ11号 3号車 6A
    - kind: input
      text: メッセージ
~~~
---
**👆 特急の列車変更（会話）**

動くところ: タブで切り替える・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🚄 しおかぜ鉄道 窓口とのトーク
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          わたし,9:12 の特急に間に合いません。後の列車に替えたいです,right
          🚄 窓口,手数料なしで替えられる列車です。見くらべてください,
      - type: screen
        title: 🔁 替えられる列車
        note: いまのきっぷ：しらなみ7号 09:12 発・3号車 4A
        close: true
        blocks[1]:
          - type: tabs
            look: segments
            tabs[3]:
              - label: "10:12"
                blocks[2]:
                  - type: kv
                    rows[3]:
                      - [2]: 列車,しらなみ9号
                      - [2]: 着,みさき 12:40
                      - [2]: 席,通路ぎわだけ（2号車 8B）
                  - type: progress
                    label: 混みぐあい
                    value: 9
                    maximum: 10
              - label: "11:12"
                blocks[2]:
                  - type: kv
                    rows[3]:
                      - [2]: 列車,しらなみ11号
                      - [2]: 着,みさき 13:40
                      - [2]: 席,窓ぎわあり（3号車 6A）
                  - type: progress
                    label: 混みぐあい
                    value: 4
                    maximum: 10
              - label: "12:12"
                blocks[2]:
                  - type: kv
                    rows[3]:
                      - [2]: 列車,しらなみ13号
                      - [2]: 着,みさき 14:40
                      - [2]: 席,窓ぎわあり（1号車 2D）
                  - type: progress
                    label: 混みぐあい
                    value: 2
                    maximum: 10
      - type: bubbles
        items[2]{who,text,side,reaction}:
          わたし,11:12 の窓ぎわでお願いします,right,
          🚄 窓口,しらなみ11号 3号車 6A に替えました。差額は 0円です,,👍
~~~
---
**💬 宿の部屋と泊数（会話）**

泊数と人数をカードで数え、合計を見てから返事をする

~~~toon
ui-mock:
  title: 宿の部屋と泊数（会話）
  chrome: phone
  window_title: 🏨 みさき荘（見本）
  parts[5]:
    - kind: bubble
      text: 3月20日から海側の部屋は空いていますか
      side: right
    - kind: bubble
      text: 空いています。泊数と人数を教えてください
    - kind: card
      title: 🛏 海側の部屋 3月20日から
      close: true
      parts[5]:
        - kind: quantity
          text: 泊数
          value: 2
          note: 1泊 12,000円
        - kind: quantity
          text: 大人
          value: 2
        - kind: quantity
          text: 夕食つき
          value: 1
          note: "1人1回 3,500円"
        - kind: pairs
          items[3]{label,value,look}:
            部屋 2泊,"24,000円",
            夕食 2人×1回,"7,000円",
            合計,"31,000円",total
        - kind: chip
          text: 仮予約する
          on: true
    - kind: chip
      text: 山側も見る
    - kind: input
      text: メッセージ
~~~
---
**👆 宿の部屋と泊数（会話）**

動くところ: 選ぶと数と合計が変わる・開け閉めする・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🏨 みさき荘とのトーク
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          わたし,3月20日から海側の部屋は空いていますか,right
          🏨 みさき荘,空いています。泊数と人数を数えてください,
      - type: screen
        title: 🛏 海側の和室（見本）
        close: true
        blocks[2]:
          - type: tally
            label: 宿泊
            unit: 円
            note: 値段は架空の見本です。予約は送られません
            items[4]{icon,text,note,value,most,count}:
              🌙,部屋,1泊,12000,5,2
              🍱,夕食,1人1回,3500,9,2
              🍚,朝食,1人1回,1200,9,
              🚗,駐車場,1泊,500,5,
          - type: accordion
            one: true
            items[2]{text,note,open}:
              取り消しはいつまで？,3日前までは無料です。,
              入れる時刻は？,15時から入れます。出るのは10時までです。,
      - type: bubbles
        items[2]{who,text,side}:
          わたし,2泊、夕食は初日だけでお願いします,right
          🏨 みさき荘,仮予約しました。当日は受付でお名前をどうぞ,
~~~
---
**💬 美容院の空き時間（会話）**

空いている時間がキーで並び、1つ選んだあと、2枚目でメニューを数える

~~~toon
ui-mock:
  title: 美容院の空き時間（会話）
  chrome: phone
  window_title: 💇 髪の店 なみおと（見本）
  parts[6]:
    - kind: bubble
      text: 土曜にカットをお願いしたいです
      side: right
    - kind: bubble
      text: 土曜の空きです。× は埋まっています
    - kind: card
      title: ✂ 土曜の空きと担当
      close: true
      parts[3]:
        - kind: cells
          look: keys
          rows[3]:
            - [3]: "10:00","11:00","12:00"
            - [3]: "13:00","14:00","15:00"
            - [3]: "16:00","17:00","18:00"
          chosen[1]: "14:00"
          off[4]: "10:00","11:00","13:00","17:00"
        - kind: radio
          items[3]: おまかせ,うみの,そらの
          selected: 2
        - kind: chip
          text: 14:00 で予約
          on: true
    - kind: chip
      text: 日曜を見る
    - kind: bubble
      text: 土曜 14:00、うみのが担当します
    - kind: input
      text: メッセージ
~~~
---
**👆 美容院の空き時間（会話）**

動くところ: 選ぶと数と合計が変わる・札で絞り込む・カードを1行にしまう・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 💇 髪の店 なみおととのトーク
    blocks[5]:
      - type: bubbles
        items[2]{who,text,side}:
          わたし,土曜にカットをお願いしたいです,right
          💇 なみおと,担当を選ぶと空いている時刻だけ残ります,
      - type: screen
        title: 🕑 土曜の空き
        close: fold
        blocks[1]:
          - type: filter
            label: 担当
            one: true
            tags[2]: うみの,そらの
            items[6]{icon,text,tags}:
              🕛,"12:00",そらの
              🕑,"14:00",うみの|そらの
              🕒,"15:00",うみの
              🕓,"16:00",うみの|そらの
              🕔,"17:00",そらの
              🕕,"18:00",うみの
      - type: bubbles
        items[2]{who,text,side}:
          わたし,うみのさんで 14:00 にします,right
          💇 なみおと,メニューも選べます。目安の金額が出ます,
      - type: screen
        title: ✂️ メニュー
        close: true
        blocks[1]:
          - type: tally
            label: メニュー
            unit: 円
            items[4]{icon,text,note,value,most,count}:
              ✂️,カット,約60分,4400,,1
              🎨,カラー,約60分,7700,,
              🧴,髪の手入れ,約20分,2200,,
              💆,頭をほぐす,1回 10分,1100,3,
      - type: bubbles
        items[1]{who,text}:
          💇 なみおと,土曜 14:00、うみのが担当します。お気をつけてどうぞ
~~~
---
**💬 食事の席の予約（会話）**

人数と時刻を選ぶと、会話の中で席が確かめられる

~~~toon
ui-mock:
  title: 食事の席の予約（会話）
  chrome: browser
  window_title: toudai-shokudo.example.com/chat
  parts[6]:
    - kind: bubble
      text: 金曜の夜、4人で入れますか
      side: right
    - kind: bubble
      text: 人数と時刻を選んでください
    - kind: card
      title: 🍽 金曜の人数と時刻
      close: true
      parts[4]:
        - kind: tabs
          look: segments
          items[4]: 2名,3名,4名,5名〜
          selected: 3
        - kind: cells
          look: keys
          rows[2]:
            - [4]: "17:30","18:00","18:30","19:00"
            - [4]: "19:30","20:00","20:30","21:00"
          chosen[1]: "19:30"
          off[3]: "18:30","19:00","20:00"
        - kind: toggle
          text: 子ども用のいす
          on: true
        - kind: chip
          text: 予約する
          on: true
    - kind: chip
      text: 電話で相談
    - kind: card
      title: 🧾 予約の控え
      close: true
      parts[1]:
        - kind: pairs
          items[3]{label,value,look}:
            "金曜 19:30",4名,
            席,窓ぎわのテーブル・2時間まで,
            予約番号,A-000,total
    - kind: input
      text: メッセージを書く
~~~
---
**👆 食事の席の予約（会話）**

動くところ: タブで切り替える・スイッチで出し分ける・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: 🍽 灯台食堂（見本）の相談窓
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          わたし,金曜の夜、4人で入れますか,right
          🍽 灯台食堂,席の種類ごとの空きです。子ども用のいすも選べます,
      - type: screen
        title: 🪑 金曜の空き（4名）
        close: true
        blocks[2]:
          - type: tabs
            look: segments
            tabs[3]:
              - label: テーブル
                blocks[1]:
                  - type: table
                    headers[2]: 時刻,空き
                    rows[3]:
                      - [2]: "17:30",⭕
                      - [2]: "19:30",⭕ 窓ぎわ
                      - [2]: "20:30",⭕
              - label: 個室
                blocks[1]:
                  - type: table
                    headers[2]: 時刻,空き
                    rows[2]:
                      - [2]: "18:00",⭕ 6名まで
                      - [2]: "20:30",⭕ 6名まで
              - label: カウンター
                blocks[1]:
                  - type: notice
                    tone: warn
                    title: 4名は並べません
                    text: カウンターは2名までの席です。
          - type: switch
            label: 🧒 子ども用のいす
            blocks[1]{type,text}:
              text,いすを1脚用意します。足りなければお店でお伝えください。
            off[1]{type,text,muted}:
              text,いすは用意しません。,true
      - type: bubbles
        items[2]{who,text,side}:
          わたし,テーブルの 19:30、いすを1脚お願いします,right
          🍽 灯台食堂,金曜 19:30 に4名でお取りしました。予約番号は A-000 です,
~~~
---
**💬 タクシーの手配（会話）**

車の進み具合が時系列のカードで、料金の目安が2枚目のカードで届く

~~~toon
ui-mock:
  title: タクシーの手配（会話）
  chrome: phone
  theme: dark
  window_title: 🚕 かもめ交通（見本）
  parts[5]:
    - kind: bubble
      text: みなと駅の北口まで1台お願いします
      side: right
    - kind: bubble
      text: 手配しました。車のようすです
    - kind: card
      title: 🚕 車のようす
      close: true
      parts[4]:
        - kind: timeline
          items[4]{time,text,note,state}:
            "08:02",手配を受けました,,done
            "08:04",車が決まりました,白のセダン・12号車,done
            "08:09",お迎えに向かっています,あと約4分,now
            "08:13",到着の予定,ご自宅の前,todo
        - kind: stats
          items[2]{label,value}:
            目安の料金,"1,400円"
            乗る時間,約12分
        - kind: chip
          text: 📍 乗る場所を変える
        - kind: chip
          text: 取り消す
          tone: danger
    - kind: bubble
      text: 玄関の前で待っています
      side: right
    - kind: input
      text: 運転手へひとこと
~~~
---
**👆 タクシーの手配（会話）**

動くところ: 選ぶと数と合計が変わる・カードを1行にしまう・✕ でカードを片づける・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🚕 かもめ交通とのトーク
    blocks[5]:
      - type: bubbles
        items[2]{who,text,side}:
          わたし,みなと駅の北口まで1台お願いします,right
          🚕 かもめ交通,手配しました。車のようすをお知らせします,
      - type: screen
        title: 🚕 12号車のようす
        note: 白のセダン・見本なので車は来ません
        close: fold
        blocks[2]:
          - type: stepper
            look: timeline
            label: お迎えまで
            current: 3
            steps[4]{time,label,note}:
              "08:02",手配を受けました,
              "08:04",車が決まりました,白のセダン・12号車
              "08:09",お迎えに向かっています,あと約4分
              "08:13",到着の予定,ご自宅の前
          - type: progress
            shape: ring
            label: 道のり
            value: 6
            maximum: 10
      - type: bubbles
        items[2]{who,text,side}:
          わたし,料金はどのくらいですか,right
          🚕 かもめ交通,目安を出します。荷物や時間帯で変わります,
      - type: screen
        title: 🧾 料金の目安
        close: true
        blocks[1]:
          - type: tally
            label: 目安
            unit: 円
            items[4]{icon,text,note,value,most,count}:
              🛣,走る分,約4km,1200,,1
              📞,お迎え,1回,200,,1
              🌙,深夜・早朝,22時〜5時,300,,
              🧳,大きな荷物,1個,100,4,
      - type: bubbles
        items[1]{text,side}:
          ありがとう。玄関の前で待っています,right
~~~
---
**💬 乗り換えの相談（会話）**

経路の候補がタブで返り、それぞれが小さな時系列になっている。残すか片づけるかは読む人が決める

~~~toon
ui-mock:
  title: 乗り換えの相談（会話）
  chrome: phone
  window_title: 🧭 のりかえ相談（見本）
  parts[5]:
    - kind: bubble
      text: 10時までに市民ホールへ着きたいです
      side: right
    - kind: bubble
      text: 早い順に3つあります
    - kind: card
      title: 🧭 市民ホールへの行き方
      close: true
      parts[4]:
        - kind: tabs
          items[3]: 早い,安い,楽
          selected: 1
        - kind: timeline
          items[4]{time,text,note,state}:
            "09:05",みなと駅,3番線・急行,done
            "09:21",はまかぜ駅で乗り換え,向かいのホーム・4分,now
            "09:38",ひがし公園駅,出口2,todo
            "09:46",市民ホール,歩いて8分,todo
        - kind: stats
          items[3]{label,value}:
            かかる時間,41分
            運賃,420円
            乗り換え,1回
        - kind: chip
          text: 🔔 出る時刻に知らせる
          on: true
    - kind: chip
      text: 1本あとにする
    - kind: input
      text: 行き先や時刻を書く
~~~
---
**👆 乗り換えの相談（会話）**

動くところ: タブで切り替える・✕ でカードを片づける・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🧭 のりかえ相談とのトーク
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          わたし,10時までに市民ホールへ着きたいです,right
          🧭 のりかえ相談,行き方を3つ出しました。札で見くらべてください,
      - type: screen
        title: 🗺 みなと駅 → 市民ホール
        note: 駅も時刻も架空の見本です
        close: true
        blocks[1]:
          - type: tabs
            tabs[3]:
              - label: ⚡ 早い
                blocks[2]:
                  - type: stats
                    items[3]:
                      - [2]: 時間,41分
                      - [2]: 運賃,420円
                      - [2]: 乗り換え,1回
                  - type: stepper
                    look: timeline
                    label: 急行で行く
                    steps[4]{time,label,note}:
                      "09:05",🚉 みなと駅,3番線・急行
                      "09:21",🔁 はまかぜ駅で乗り換え,向かいのホーム・4分
                      "09:38",🚉 ひがし公園駅,出口2
                      "09:46",🏛 市民ホール,歩いて8分
              - label: 💴 安い
                blocks[2]:
                  - type: stats
                    items[3]:
                      - [2]: 時間,58分
                      - [2]: 運賃,310円
                      - [2]: 乗り換え,0回
                  - type: stepper
                    look: timeline
                    label: バスで行く
                    steps[3]{time,label,note}:
                      "08:50",🚌 みなと駅前,2番のりば・市民ホール行き
                      "09:44",🚏 市民ホール前,
                      "09:48",🏛 市民ホール,歩いて4分
              - label: 🪑 楽
                blocks[2]:
                  - type: stats
                    items[3]:
                      - [2]: 時間,49分
                      - [2]: 運賃,420円
                      - [2]: 乗り換え,1回
                  - type: stepper
                    look: timeline
                    label: 各駅停車ですわって行く
                    steps[4]{time,label,note}:
                      "08:56",🚉 みなと駅,1番線・始発ですわれる
                      "09:20",🔁 はまかぜ駅で乗り換え,昇降機あり・6分
                      "09:37",🚉 ひがし公園駅,出口2
                      "09:45",🏛 市民ホール,歩いて8分
      - type: bubbles
        items[2]{who,text,side}:
          わたし,急行のにします。ありがとう,right
          🧭 のりかえ相談,9:05 の急行ですね。3番線は階段を上がって右です,
~~~
---
**💬 宅配の日時変更（会話）**

日と時間帯の升目から選ぶと、荷物の経過と一緒に確かめられる

~~~toon
ui-mock:
  title: 宅配の日時変更（会話）
  chrome: phone
  window_title: 📦 つばめ便（見本）
  parts[6]:
    - kind: bubble
      text: 不在でした。受け取る日時を選んでください
    - kind: card
      title: 📦 受け取る日時
      close: true
      parts[3]:
        - kind: cells
          look: grid
          header: true
          rows[5]:
            - [4]: "",12/29,12/30,12/31
            - [4]: 午前,○,○,×
            - [4]: 14-16時,○,○,○
            - [4]: 16-18時,×,○,○
            - [4]: 19-21時,○,◎,×
          chosen[1]: r5c3
          off[3]: r2c4,r4c2,r5c4
        - kind: toggle
          text: 玄関前に置いてもらう
        - kind: chip
          text: 12/30 19-21時
          on: true
    - kind: chip
      text: 営業所で受け取る
    - kind: bubble
      text: 30日の夜でお願いします
      side: right
    - kind: toast
      text: 12/30 19-21時に変えました
      icon: ✓
    - kind: input
      text: メッセージ
~~~
---
**👆 宅配の日時変更（会話）**

動くところ: タブで切り替える・スイッチで出し分ける・印を付ける・カードを1行にしまう

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 📦 つばめ便とのトーク
    blocks[5]:
      - type: bubbles
        items[1]{who,text}:
          📦 つばめ便,不在でした。受け取る日時を選んでください
      - type: screen
        title: 🗓 受け取る日時
        note: 1つだけ選びます。薄いところは満員
        close: fold
        blocks[2]:
          - type: tabs
            look: segments
            tabs[3]:
              - label: 12/29
                blocks[1]:
                  - type: checklist
                    title: 29日（火）
                    items[3]{text,checked}:
                      午前,
                      14-16時,
                      19-21時,
              - label: 12/30
                blocks[1]:
                  - type: checklist
                    title: 30日（水）
                    items[4]{text,checked}:
                      午前,
                      14-16時,
                      16-18時,
                      19-21時,true
              - label: 12/31
                blocks[1]:
                  - type: checklist
                    title: 31日（木）
                    items[2]{text,checked}:
                      14-16時,
                      16-18時,
          - type: switch
            label: 🚪 玄関前に置いてもらう
            blocks[1]{type,tone,title,text}:
              notice,warn,置き配,受け取りの印はいりません。雨の日は袋に入れます。
            off[1]{type,text,muted}:
              text,手渡しでお届けします。,true
      - type: bubbles
        items[2]{who,text,side}:
          わたし,30日の夜でお願いします,right
          📦 つばめ便,12/30 19-21時に変えました。荷物のようすです,
      - type: screen
        title: 🚚 荷物のようす
        close: true
        blocks[1]:
          - type: stepper
            look: timeline
            label: 送り状 0000-0000
            current: 3
            steps[4]{time,label,note}:
              12/27,📮 お預かり,みさき営業所
              12/28,🚚 お届けに出ました,不在のため持ち帰り
              12/28,🏢 営業所で保管中,みなと営業所
              12/30,🏠 お届けの予定,19-21時
      - type: bubbles
        items[1]{text,side,reaction}:
          助かります,right,🙏
~~~
---
**💬 粗大ごみの申込（会話）**

出す物をカードで数えると、シールの料金と出すまでの手順が出る

~~~toon
ui-mock:
  title: 粗大ごみの申込（会話）
  chrome: phone
  window_title: ♻️ みなと市 ごみ受付（見本）
  parts[4]:
    - kind: bubble
      text: いすと棚を出したいです
      side: right
    - kind: bubble
      text: 品と数を入れてください。シール代が出ます
    - kind: card
      title: ♻️ 出す品とシール代
      close: true
      parts[6]:
        - kind: quantity
          text: いす
          value: 2
          note: 1脚 300円
        - kind: quantity
          text: 棚（高さ1mまで）
          value: 1
          note: 600円
        - kind: quantity
          text: ふとん
          value: 0
          note: 1枚 300円
        - kind: pairs
          items[2]{label,value,look}:
            シール 300円券,4枚,
            合計,"1,200円",total
        - kind: chip
          text: 1月8日（金）に出す
          on: true
        - kind: chip
          text: ほかの日
    - kind: input
      text: 品の名前を書く
      leading: 🔍
~~~
---
**👆 粗大ごみの申込（会話）**

動くところ: 選ぶと数と合計が変わる・印を付ける・カードを1行にしまう・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: ♻️ みなと市 ごみ受付とのトーク
    blocks[5]:
      - type: bubbles
        items[2]{who,text,side}:
          わたし,いすと棚を出したいです,right
          ♻️ ごみ受付,品と数を入れてください。シール代が出ます,
      - type: screen
        title: 🪑 出す品
        note: 金額は架空の見本です。申込は送られません
        close: fold
        blocks[1]:
          - type: tally
            label: シール代
            unit: 円
            items[5]{icon,text,note,value,most,count}:
              🪑,いす,1脚,300,5,2
              🗄,棚,高さ1mまで,600,5,1
              🛏,ふとん,1枚,300,5,
              🚲,自転車,1台,600,5,
              🧳,旅行かばん,1個,300,5,
      - type: bubbles
        items[2]{who,text,side}:
          わたし,いす2つと棚1つです,right
          ♻️ ごみ受付,1月8日（金）に集めます。出すまでの手順です,
      - type: screen
        title: 📋 出すまで
        close: true
        blocks[1]:
          - type: checklist
            title: 1月8日（金）の朝まで
            items[4]{text,checked,note}:
              受付番号をひかえる,true,G-0000
              シールを買う,,300円券 4枚
              シールに番号を書いてはる,,見えるところに
              朝8時までに家の前へ出す,,
      - type: bubbles
        items[1]{text,side}:
          わかりました。シールを買ってきます,right
~~~
---
**💬 図書館の本の予約（会話）**

合う本が並び、待っている人の多さが棒で分かる。館でしぼれる

~~~toon
ui-mock:
  title: 図書館の本の予約（会話）
  chrome: window
  window_title: 📚 みなと市立図書館 相談（見本）
  parts[6]:
    - kind: bubble
      text: 星の本を借りたいです
      side: right
    - kind: bubble
      text: 3冊見つかりました。待っている人の数です
    - kind: card
      title: 📚 見つかった本
      close: true
      parts[3]:
        - kind: bars
          items[3]{label,value,note,tone}:
            夜空の歩きかた,0,すぐ借りられる,success
            星の名前じてん,30,3人待ち,
            流れ星を待つ夜,80,8人待ち,warning
        - kind: select
          text: 受け取る館
          items[1]: 中央館
        - kind: chip
          text: 夜空の歩きかたを予約
          on: true
    - kind: chip
      text: 3冊とも予約
    - kind: card
      title: 🔖 取り置き
      close: true
      parts[1]:
        - kind: pairs
          items[4]{label,value,look}:
            本,夜空の歩きかた,
            受け取り,中央館のカウンター,
            取り置き,1月5日まで,
            貸出,2週間,muted
    - kind: input
      text: 題名や作者を書く
      leading: 🔍
~~~
---
**👆 図書館の本の予約（会話）**

動くところ: 札で絞り込む・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 📚 みなと市立図書館の相談
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          わたし,星の本を借りたいです,right
          📚 図書館,3冊見つかりました。館を押すと棚にある本だけ残ります,
      - type: screen
        title: 🔭 「星」の本
        note: 本も館も架空の見本です
        close: true
        blocks[2]:
          - type: filter
            label: 棚にある館
            one: true
            tags[3]: 中央館,みさき分館,移動図書館
            items[3]{icon,text,tags}:
              📗,夜空の歩きかた,中央館|みさき分館
              📘,星の名前じてん,中央館
              📙,流れ星を待つ夜,移動図書館
          - type: table
            caption: 待っている人
            headers[3]: 本,待ち,目安
            rows[3]:
              - [3]: 夜空の歩きかた,0人,すぐ
              - [3]: 星の名前じてん,3人,約6週間
              - [3]: 流れ星を待つ夜,8人,約4か月
      - type: bubbles
        items[2]{who,text,side}:
          わたし,夜空の歩きかたを中央館でお願いします,right
          📚 図書館,取り置きました。1月5日までにカウンターへどうぞ,
~~~
---
**💬 施設の空きの確認（会話）**

部屋と時刻の升目から時間を選ぶと、料金が足されていく

~~~toon
ui-mock:
  title: 施設の空きの確認（会話）
  chrome: window
  window_title: 🏛 みさき公民館 予約（見本）
  parts[5]:
    - kind: bubble
      text: 1月10日に会議室を2時間使いたいです
      side: right
    - kind: bubble
      text: 10日の空きです。使う時間を押してください
    - kind: card
      title: 🏛 1月10日の空き
      close: true
      parts[4]:
        - kind: cells
          look: grid
          header: true
          rows[4]:
            - [6]: 部屋,9時,10時,11時,13時,14時
            - [6]: 会議室A,×,○,○,×,○
            - [6]: 会議室B,○,○,×,○,○
            - [6]: 和室,○,×,×,○,○
          chosen[2]: r2c3,r2c4
          off[6]: r2c2,r2c5,r3c4,r4c3,r4c4,部屋
        - kind: pairs
          items[3]{label,value,look}:
            会議室A 10〜12時,2時間,
            1時間 400円,800円,
            合計,800円,total
        - kind: checklist
          items[2]{text,checked}:
            投影機を借りる,true
            いすを足す,false
        - kind: chip
          text: 仮おさえする
          on: true
    - kind: chip
      text: 別の日
    - kind: input
      text: メッセージ
~~~
---
**👆 施設の空きの確認（会話）**

動くところ: 選ぶと数と合計が変わる・タブで切り替える・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 🏛 みさき公民館の予約相談
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          わたし,1月10日に会議室を2時間使いたいです,right
          🏛 公民館,部屋ごとの空きです。使う時間を押すと料金が出ます,
      - type: screen
        title: 🗓 1月10日（日）の空き
        note: 薄いところは予約ずみ。見本なので申込は送られません
        close: true
        blocks[1]:
          - type: tabs
            tabs[2]:
              - label: 会議室A（12人）
                blocks[1]:
                  - type: tally
                    label: 会議室A
                    look: cells
                    columns: 5
                    unit: 円
                    note: 1時間 400円
                    items[5]{text,value,count,off}:
                      9時,400,,true
                      10時,400,1,
                      11時,400,1,
                      13時,400,,true
                      14時,400,,
              - label: 会議室B（8人）
                blocks[1]:
                  - type: tally
                    label: 会議室B
                    look: cells
                    columns: 5
                    unit: 円
                    note: 1時間 300円
                    items[5]{text,value,count,off}:
                      9時,300,,
                      10時,300,,
                      11時,300,,true
                      13時,300,,
                      14時,300,,
      - type: bubbles
        items[2]{who,text,side}:
          わたし,会議室Aの 10時から12時でお願いします,right
          🏛 公民館,仮おさえしました。3日以内に窓口で 800円をお支払いください,
~~~
---
**💬 催しの申込（会話）**

券の枚数と短い確認を会話の中で済ませ、最後に入場の控えが出る

~~~toon
ui-mock:
  title: 催しの申込（会話）
  chrome: phone
  window_title: 🎪 みなと星まつり 受付（見本）
  parts[5]:
    - kind: bubble
      text: 星を見る会に申し込みたいです
      side: right
    - kind: card
      title: 🎪 星を見る会の申込
      close: true
      parts[6]:
        - kind: stepper
          items[3]: 人数,確認,入場券
          selected: 2
        - kind: quantity
          text: 大人
          value: 2
          note: 500円
        - kind: quantity
          text: 小学生
          value: 1
          note: 無料
        - kind: pairs
          items[1]{label,value,look}:
            合計,"1,000円",total
        - kind: checklist
          items[2]{text,checked}:
            雨の日は中止と分かった,true
            あたたかい服で行く,true
        - kind: chip
          text: 申し込む
          on: true
    - kind: bubble
      text: 受け付けました。当日はこの券を見せてください
    - kind: card
      title: 🎟 入場券
      close: true
      parts[1]:
        - kind: barcode
          look: qr
          text: 1月16日 18:30　大人2・小学生1
    - kind: input
      text: メッセージ
~~~
---
**👆 催しの申込（会話）**

動くところ: 選ぶと数と合計が変わる・印を付ける・カードを1行にしまう・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🎪 みなと星まつり 受付とのトーク
    blocks[5]:
      - type: bubbles
        items[2]{who,text,side}:
          わたし,星を見る会に申し込みたいです,right
          🎪 受付,1月16日 18:30 からです。人数を数えてください,
      - type: screen
        title: 🎟 人数
        close: fold
        blocks[2]:
          - type: stepper
            current: 1
            steps[3]{label,note}:
              人数,何人で来ますか
              確認,当日の約束
              入場券,受付で見せる
          - type: tally
            label: 参加費
            unit: 円
            note: あと 14人まで。見本なので申込は送られません
            items[3]{icon,text,note,value,most,count}:
              🧑,大人,,500,6,2
              🧒,小学生,無料,0,6,1
              🔭,双眼鏡を借りる,1台,200,3,
      - type: bubbles
        items[2]{who,text,side}:
          わたし,大人2人と小学生1人です,right
          🎪 受付,当日の約束を確かめてください,
      - type: screen
        title: ✅ 当日の約束
        close: true
        blocks[2]:
          - type: checklist
            title: 確かめる
            items[3]{text,checked,note}:
              雨の日は中止,,朝10時に知らせます
              あたたかい服で行く,,外に1時間います
              明かりは赤い光だけ,,目を暗さに慣らすため
          - type: kv
            rows[3]:
              - [2]: 日時,1月16日（土）18:30
              - [2]: 場所,みなと公園の丘（見本）
              - [2]: 受付番号,E-000
      - type: bubbles
        items[1]{who,text,reaction}:
          🎪 受付,受け付けました。当日は受付番号をお伝えください,🌟
~~~
---
**💬 忘れ物の問い合わせ（会話）**

届いた物を種類と場所でしぼり、受け取りが決まったら対応を評価する

~~~toon
ui-mock:
  title: 忘れ物の問い合わせ（会話）
  chrome: phone
  window_title: 🧳 しおかぜ鉄道 忘れ物係（見本）
  parts[7]:
    - kind: bubble
      text: きのうの夕方、電車に青い傘を忘れました
      side: right
    - kind: bubble
      text: 似た届け物が2件あります
    - kind: card
      title: 🧳 届け物をさがす
      close: true
      parts[4]:
        - kind: chip
          text: ☂ 傘
          on: true
        - kind: chip
          text: 👜 かばん
        - kind: chip
          text: 📱 電話
        - kind: rows
          items[2]{text,icon,note}:
            青い長傘・木の持ち手,☂,みなと駅 18:40
            紺の折りたたみ傘,☂,みさき駅 19:05
    - kind: card
      title: ☂ 青い長傘・木の持ち手
      close: true
      parts[2]:
        - kind: pairs
          items[3]{label,value,look}:
            保管,みなと駅の窓口,
            期限,1月12日まで,
            受け取り,本人と分かるものを,muted
        - kind: chip
          text: これです
          on: true
    - kind: bubble
      text: 1つ目です。あした取りに行きます
      side: right
    - kind: rating
      value: 5
      text: 案内はいかがでしたか
    - kind: input
      text: 色や形を書く
~~~
---
**👆 忘れ物の問い合わせ（会話）**

動くところ: 札で絞り込む・開け閉めする・カードを1行にしまう・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🧳 しおかぜ鉄道 忘れ物係とのトーク
    blocks[5]:
      - type: bubbles
        items[2]{who,text,side}:
          わたし,きのうの夕方、電車に青い傘を忘れました,right
          🧳 忘れ物係,きのうの届け物です。札でしぼれます,
      - type: screen
        title: 🔎 きのうの届け物
        note: 届け物は架空の見本です
        close: fold
        blocks[1]:
          - type: filter
            label: 種類と駅
            tags[5]: ☂ 傘,👜 かばん,📱 電話,みなと駅,みさき駅
            items[6]{icon,text,tags}:
              ☂,青い長傘・木の持ち手 18:40,☂ 傘|みなと駅
              ☂,紺の折りたたみ傘 19:05,☂ 傘|みさき駅
              ☂,透明の傘 08:15,☂ 傘|みさき駅
              👜,茶色の手さげ 12:30,👜 かばん|みなと駅
              👜,黒いリュック 21:10,👜 かばん|みさき駅
              📱,白いケースの電話 17:55,📱 電話|みなと駅
      - type: bubbles
        items[2]{who,text,side}:
          わたし,青い長傘がわたしのです,right
          🧳 忘れ物係,みなと駅の窓口で 1月12日まで保管します。受け取り方です,
      - type: screen
        title: 📍 受け取り方
        close: true
        blocks[2]:
          - type: kv
            rows[3]:
              - [2]: 場所,みなと駅 北口の窓口
              - [2]: 時間,9時〜19時
              - [2]: お問い合わせ番号,L-0000
          - type: accordion
            items[2]{text,note,open}:
              持っていく物は？,本人と分かるものと、お問い合わせ番号です。,true
              代わりの人でもいい？,はい。番号と、頼まれたことが分かるメモをお持ちください。,
      - type: bubbles
        items[1]{text,side,reaction}:
          あした取りに行きます。助かりました,right,☂
~~~
---
**💬 障害の一次対応（会話）**

当番ボットが障害の経過をカードで出し、最初の対応に印を付けて、だれが持つかを伝える

~~~toon
ui-mock:
  title: 障害の一次対応（会話）
  chrome: phone
  theme: dark
  window_title: 🚨 当番ボット（見本）
  parts[8]:
    - kind: bubble
      text: 注文APIの応答が遅くなっています。経過を出します
    - kind: card
      title: 🕑 経過
      close: true
      parts[2]:
        - kind: timeline
          items[4]{time,text,note,state}:
            "02:14",警報が鳴った,応答 3.2秒,done
            "02:16",当番に通知,あなた,done
            "02:19",原因を調べる,直前のリリースを確認,now
            "02:30",状況を知らせる,,todo
        - kind: stats
          items[3]{label,value}:
            応答,3.2秒
            失敗の割合,4%
            影響,注文だけ
    - kind: card
      title: ☑️ 最初の5分
      close: true
      parts[1]:
        - kind: checklist
          items[3]{text,checked}:
            影響の範囲を見た,true
            直前のリリースを見た,true
            巻き戻すか決めた,false
    - kind: bubble
      text: 私が持ちます。巻き戻しで進めます
      side: right
    - kind: chip
      text: ⏪ 巻き戻す
      on: true
      tone: danger
    - kind: chip
      text: 👀 もう少し見る
    - kind: chip
      text: 📣 応援を呼ぶ
    - kind: input
      text: 状況を書く
      leading: ＋
~~~
---
**👆 障害の一次対応（会話）**

動くところ: スイッチで出し分ける・印を付ける・カードを1行にしまう・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🚨 当番ボットとのトーク
    blocks[4]:
      - type: bubbles
        items[2]{who,text}:
          🚨 当番ボット,注文APIの応答が遅くなっています（架空のサービスです）
          🚨 当番ボット,経過と最初にやることを出します。終わったら ✕ で片づけてください
      - type: screen
        title: 🕑 経過
        close: fold
        blocks[2]:
          - type: stepper
            look: timeline
            label: 02:14 からの流れ
            current: 3
            steps[4]{time,label,note}:
              "02:14",🔔 警報が鳴った,応答 3.2秒（ふだんは 0.3秒）
              "02:16",📟 当番に通知,あなたに届いた
              "02:19",🔍 原因を調べる,直前のリリースを確認
              "02:30",📣 状況を知らせる,30分ごとに更新
          - type: stats
            items[3]:
              - [2]: 応答,3.2秒
              - [2]: 失敗の割合,4%
              - [2]: 影響,注文だけ
      - type: screen
        title: ☑️ 最初の5分
        close: true
        blocks[2]:
          - type: checklist
            title: 一次対応
            items[5]{text,checked,note}:
              影響の範囲を見た,true,注文だけ・閲覧は無事
              直前のリリースを見た,true,01:50 に1件
              巻き戻すか決めた,,迷ったら巻き戻す
              連絡の部屋を開いた,,
              次の更新の時刻を書いた,,
          - type: switch
            label: ⏪ 巻き戻しの手順を見る
            blocks[1]:
              - type: stepper
                label: 巻き戻し
                current: 1
                steps[3]{label,note}:
                  1つ前の版を選ぶ,01:50 の前の版
                  半分だけ戻す,失敗の割合を見る
                  全部戻す,5分ようすを見る
            off[1]:
              - type: text
                text: 手順は閉じています。
                muted: true
      - type: bubbles
        items[2]{who,text,side}:
          ,私が持ちます。巻き戻しで進めます,right
          🚨 当番ボット,担当をあなたにしました。次の更新は 02:30 です,
~~~
---
**💬 デプロイの承認（会話）**

出す内容が明細の形で、条件がチェックリストで届き、パソコンのチャットで承認する

~~~toon
ui-mock:
  title: デプロイの承認（会話）
  chrome: window
  window_title: "# リリース（見本）"
  parts[4]:
    - kind: bubble
      text: 会計画面 v2.8.0 を本番へ出します。承認をお願いします
    - kind: card
      title: 📦 v2.8.0 の承認
      close: true
      parts[5]:
        - kind: pairs
          items[5]{label,value,look}:
            版,v2.8.0,
            変更,12件,
            テスト,214 / 214 合格,
            止まる時間,なし,muted
            出す時刻,"今日 15:00",total
        - kind: checklist
          items[3]{text,checked}:
            検証環境で動かした,true
            巻き戻しの手順がある,true
            問い合わせ窓口に伝えた,false
        - kind: toast
          text: 窓口への連絡がまだです
          tone: warning
          icon: ⚠
        - kind: chip
          text: ✅ 承認
          on: true
          tone: success
        - kind: chip
          text: ⏸ 保留
    - kind: bubble
      text: 窓口には私から伝えました。承認します
      side: right
      reaction: 👍
    - kind: input
      text: ひとこと添える
~~~
---
**👆 デプロイの承認（会話）**

動くところ: スイッチで出し分ける・印を付ける・開け閉めする・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 🚀 リリース係とのトーク
    blocks[3]:
      - type: bubbles
        items[1]{who,text}:
          🚀 リリース係,会計画面 v2.8.0 を本番へ出します。中身と条件を確かめてください
      - type: screen
        title: 📦 v2.8.0 の承認
        note: 見本です。どこにも送られません
        close: true
        blocks[4]:
          - type: kv
            rows[5]:
              - [2]: 版,v2.8.0
              - [2]: 変更,12件（直し 9・新しい機能 3）
              - [2]: テスト,214 / 214 合格
              - [2]: 止まる時間,なし
              - [2]: 出す時刻,"今日 15:00"
          - type: checklist
            title: 出す前の条件
            items[4]{text,checked,note}:
              検証環境で動かした,true,昨日 17:40
              巻き戻しの手順がある,true,5分で戻せる
              問い合わせ窓口に伝えた,,まだ
              当番が席にいる,,15:00〜16:00
          - type: accordion
            items[2]{text,note}:
              📝 変更の要点,請求書の絞り込みが速くなり、月をまたぐ集計の誤りを直しました。
              ⏪ 戻すとき,1つ前の版 v2.7.4 に切り替えます。データの形は変わりません。
          - type: switch
            label: ✅ 承認する
            blocks[1]:
              - type: notice
                tone: info
                title: 承認ずみ
                text: 15:00 に出します。取り消すにはスイッチを戻します。
            off[1]:
              - type: notice
                tone: warn
                title: 承認待ち
                text: 条件を確かめてからスイッチを入れます。
      - type: bubbles
        items[2]{who,text,side,reaction}:
          ,窓口には私から伝えました。承認します,right,
          🚀 リリース係,ありがとうございます。15:00 に出します,,👍
~~~
---
**💬 プルリクの確認（会話）**

変わったファイルの表とテストの棒がカードで届き、判断の札で返事をする

~~~toon
ui-mock:
  title: プルリクの確認（会話）
  chrome: browser
  window_title: chat.example.com/review
  parts[7]:
    - kind: bubble
      text: 検索の絞り込みを直しました。見てもらえますか
    - kind: card
      title: "🔀 #128 絞り込みの条件が消える不具合"
      close: true
      parts[3]:
        - kind: text
          text: 青木 → main ・ 3ファイル ・ ＋42 −17
          look: muted
        - kind: table
          rows[4]:
            - [3]: ファイル,足した,消した
            - [3]: filter.py,"28","12"
            - [3]: test_filter.py,"14","2"
            - [3]: README.md,"0","3"
        - kind: bars
          items[3]{label,value,note,tone}:
            単体テスト,100,86 / 86,success
            画面テスト,92,23 / 25,warning
            網羅率,81,81%,
    - kind: bubble
      text: 画面テストが2つ落ちているので、そこだけ直してください
      side: right
    - kind: chip
      text: 👍 よい
    - kind: chip
      text: ✍️ 直してほしい
      on: true
      tone: warning
    - kind: chip
      text: 💬 質問
    - kind: input
      text: コメントを書く
~~~
---
**👆 プルリクの確認（会話）**

動くところ: タブで切り替える・印を付ける・開け閉めする・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: 👩‍💻 青木さんとのトーク
    blocks[3]:
      - type: bubbles
        items[1]{who,text}:
          👩‍💻 青木,検索の絞り込みを直しました。#128 を見てもらえますか
      - type: screen
        title: "🔀 #128 絞り込みの条件が消える不具合"
        note: 青木 → main ・ ＋42 −17
        close: true
        blocks[1]:
          - type: tabs
            tabs[3]:
              - label: 📄 変更
                blocks[1]:
                  - type: table
                    caption: 3ファイル
                    headers[3]: ファイル,足した,消した
                    rows[3]:
                      - [3]: filter.py,28,12
                      - [3]: test_filter.py,14,2
                      - [3]: README.md,0,3
              - label: 🧪 テスト
                blocks[3]:
                  - type: progress
                    label: 単体テスト
                    value: 86
                    maximum: 86
                  - type: progress
                    label: 画面テスト
                    value: 23
                    maximum: 25
                  - type: accordion
                    items[2]{text,note}:
                      ❌ 戻るボタンのあと,絞り込みの札が外れたまま一覧が出る
                      ❌ 2つ選んで読み込み直す,2つ目の条件だけ消える
              - label: ☑️ 見るところ
                blocks[1]:
                  - type: checklist
                    title: レビューの観点
                    items[4]{text,checked,note}:
                      題と説明で何を直したか分かる,true,
                      テストが足されている,true,14行
                      落ちているテストがない,,画面テスト 2件
                      関係のない変更が混ざっていない,,
      - type: bubbles
        items[2]{who,text,side}:
          ,画面テストが2つ落ちているので、そこだけ直してください,right
          👩‍💻 青木,すぐ直します。終わったらまた声をかけます,
~~~
---
**💬 日程調整（会話）**

来週の空きが升目で出て、1つ選ぶと打ち合わせが決まる

~~~toon
ui-mock:
  title: 日程調整（会話）
  chrome: phone
  window_title: 📅 予定の係（見本）
  parts[5]:
    - kind: bubble
      text: 設計の相談（30分・4人）の空きを出しました
    - kind: card
      title: 🗓 来週の空き
      close: true
      parts[4]:
        - kind: cells
          header: true
          rows[5]:
            - [6]: "",月,火,水,木,金
            - [6]: 10時,○,×,○,×,○
            - [6]: 13時,×,○,○,×,×
            - [6]: 15時,○,○,×,○,×
            - [6]: 17時,×,×,○,○,○
          chosen[1]: r3c4
          off[9]: r2c3,r2c5,r3c2,r3c5,r3c6,r4c4,r4c6,r5c2,r5c3
        - kind: text
          text: ○ は4人とも空き。× はだれかに予定
          look: muted
        - kind: pairs
          items[1]{label,value,look}:
            選んだ枠,"水 13:00〜13:30",total
        - kind: chip
          text: 水 13時
          on: true
    - kind: bubble
      text: 水曜の13時でお願いします
      side: right
    - kind: chip
      text: ほかの週
    - kind: input
      text: 希望を書く
      leading: 📎
~~~
---
**👆 日程調整（会話）**

動くところ: 選ぶと数と合計が変わる・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 📅 予定の係とのトーク
    blocks[3]:
      - type: bubbles
        items[1]{who,text}:
          📅 予定の係,設計の相談（30分・4人）の空きを出しました。枠を1つ選んでください
      - type: screen
        title: 🗓 来週の空き
        close: true
        blocks[2]:
          - type: tally
            label: 4人とも空いている枠
            look: cells
            columns: 5
            unit: 分
            note: 薄い枠はだれかに予定があります。選んだ枠の合計の時間が下に出ます
            items[20]{text,note,value,count,off}:
              月 10時,,30,,
              火 10時,,30,,true
              水 10時,,30,,
              木 10時,,30,,true
              金 10時,,30,,
              月 13時,,30,,true
              火 13時,,30,,
              水 13時,会議室あり,30,1,
              木 13時,,30,,true
              金 13時,,30,,true
              月 15時,,30,,
              火 15時,,30,,
              水 15時,,30,,true
              木 15時,,30,,
              金 15時,,30,,true
              月 17時,,30,,true
              火 17時,,30,,true
              水 17時,,30,,
              木 17時,,30,,
              金 17時,,30,,
          - type: list
            items[4]{icon,text,note}:
              青,青木,設計
              林,林,画面
              森,森,基盤
              👤,あなた,進行
      - type: bubbles
        items[2]{who,text,side}:
          ,水曜の13時でお願いします,right
          📅 予定の係,水曜 13:00〜13:30 で4人に知らせました,
~~~
---
**💬 経費の承認（会話）**

申請1件が明細と合計で届き、行ごとに確かめて、承認か差し戻しを選ぶ

~~~toon
ui-mock:
  title: 経費の承認（会話）
  chrome: phone
  window_title: 🧾 経費の係（見本）
  parts[5]:
    - kind: bubble
      text: 林さんから出張の精算が届きました
    - kind: card
      title: 🧾 林さんの精算
      close: true
      parts[4]:
        - kind: pairs
          items[5]{label,value,look}:
            電車（往復）,"6,480円",
            宿（1泊）,"9,800円",
            昼食,"1,200円",
            手みやげ,"3,240円",muted
            合計,"20,720円",total
        - kind: rows
          items[2]{text,icon,note}:
            領収書,📎,4枚
            行き先,📍,みさき支店
        - kind: chip
          text: ✅ 承認
          on: true
          tone: success
        - kind: chip
          text: ↩ 差し戻す
    - kind: bubble
      text: 手みやげは対象外なので、そこを外して承認します
      side: right
    - kind: chip
      text: ❓ 聞く
    - kind: input
      text: 理由を書く
~~~
---
**👆 経費の承認（会話）**

動くところ: 選ぶと数と合計が変わる・開け閉めする・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🧾 経費の係とのトーク
    blocks[3]:
      - type: bubbles
        items[1]{who,text}:
          🧾 経費の係,林さんから出張の精算が届きました。認める行を選ぶと合計が変わります
      - type: screen
        title: 🧾 林さんの精算
        note: みさき支店へ 1泊2日・領収書 4枚
        close: true
        blocks[2]:
          - type: tally
            label: 認める行
            unit: 円
            note: 金額は見本です。送信も保存もしません
            items[4]{icon,text,note,value,count}:
              🚆,電車（往復）,領収書あり,6480,1
              🏨,宿（1泊）,上限 12000円,9800,1
              🍱,昼食,上限 1500円,1200,1
              🎁,手みやげ,決まりでは対象外,3240,
          - type: accordion
            one: true
            items[2]{text,note}:
              📏 決まり,宿は1泊 12000円まで、昼食は1日 1500円まで。贈り物は別の申請です。
              ↩ 差し戻すとき,理由を1行書いて返します。申請した人は直して出し直せます。
      - type: bubbles
        items[2]{who,text,side}:
          ,手みやげは対象外なので、そこを外して承認します,right
          🧾 経費の係,17480円で承認しました。林さんに知らせます,
~~~
---
**💬 休暇の申請（会話）**

ほかの人の休みが入った月の表から日を選ぶと、残りの休みが数えられる

~~~toon
ui-mock:
  title: 休暇の申請（会話）
  chrome: phone
  window_title: 🌴 休みの係（見本）
  parts[4]:
    - kind: bubble
      text: 2月に2日休みたいです
      side: right
    - kind: bubble
      text: 2月の表です。印の日はチームのだれかが休みです
    - kind: card
      title: 🗓 2月の休み
      close: true
      parts[5]:
        - kind: cells
          header: true
          rows[5]:
            - [5]: 月,火,水,木,金
            - [5]: 1,2,3,4,5
            - [5]: 8,9,10,11,12
            - [5]: 15,16,17,18,19
            - [5]: 22,23,24,25,26
          chosen[2]: "18","19"
          off[2]: "11","23"
          tones[2]{cell,tone}:
            "4",warning
            "12",warning
        - kind: quantity
          text: 休む日数
          value: 2
          note: 残り 9日
        - kind: select
          text: 種類
          items[1]: 有給（1日）
        - kind: chip
          text: 📨 申請する
          on: true
        - kind: chip
          text: 選び直す
    - kind: input
      text: 連絡先や引き継ぎを書く
~~~
---
**👆 休暇の申請（会話）**

動くところ: 選ぶと数と合計が変わる・タブで切り替える・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🌴 休みの係とのトーク
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          ,2月に2日休みたいです,right
          🌴 休みの係,2月の表です。休む日を選ぶと日数が出ます,
      - type: screen
        title: 🗓 2月の休み
        close: true
        blocks[2]:
          - type: tally
            label: 休む日
            look: cells
            columns: 5
            unit: 日
            note: 薄い日は祝日など。「だれか休み」の日は人が少なめです。残りは 11日
            items[20]{text,note,value,count,off}:
              1 月,,1,,
              2 火,,1,,
              3 水,,1,,
              4 木,だれか休み,1,,
              5 金,,1,,
              8 月,,1,,
              9 火,,1,,
              10 水,,1,,
              11 木,祝日,1,,true
              12 金,だれか休み,1,,
              15 月,,1,,
              16 火,,1,,
              17 水,,1,,
              18 木,,1,1,
              19 金,,1,1,
              22 月,,1,,
              23 火,祝日,1,,true
              24 水,,1,,
              25 木,,1,,
              26 金,,1,,
          - type: tabs
            look: segments
            tabs[2]:
              - label: 🌴 1日ずつ
                blocks[1]:
                  - type: kv
                    rows[2]:
                      - [2]: 種類,有給（1日）
                      - [2]: 承認する人,森
              - label: 🌤 半日
                blocks[1]:
                  - type: kv
                    rows[2]:
                      - [2]: 種類,有給（午前か午後）
                      - [2]: 数え方,1回で 0.5日
      - type: bubbles
        items[2]{who,text,side}:
          ,18日と19日でお願いします,right
          🌴 休みの係,2日ぶんを森さんに回しました。残りは 9日になります,
~~~
---
**💬 議事録の要点（会話）**

決まったことは開け閉めできる形で、やることは担当つきの一覧で届き、自分の分を確かめる

~~~toon
ui-mock:
  title: 議事録の要点（会話）
  chrome: window
  window_title: "# 定例（見本）"
  parts[6]:
    - kind: bubble
      text: 今日の定例（45分）をまとめました
    - kind: card
      title: 📝 定例の要点
      close: true
      parts[3]:
        - kind: stats
          items[3]{label,value}:
            決まったこと,"3"
            宿題,"4"
            持ち越し,"1"
        - kind: accordion
          items[3]{text,open}:
            検索の公開は 2/10 にする,true
            問い合わせの当番は週替わり,false
            古い管理画面は 3月末に閉じる,false
        - kind: checklist
          items[3]{text,checked}:
            青木：公開の手順を書く（2/3）,false
            林：当番表を作る（1/30）,true
            あなた：閉じる案内の文を出す（2/5）,false
    - kind: bubble
      text: 案内の文は私で合っています。2/5 までに出します
      side: right
    - kind: chip
      text: 👌 合っている
      on: true
    - kind: chip
      text: ✏️ 直す
    - kind: input
      text: 抜けを書く
~~~
---
**👆 議事録の要点（会話）**

動くところ: 印を付ける・開け閉めする・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 📝 記録の係とのトーク
    blocks[3]:
      - type: bubbles
        items[1]{who,text}:
          📝 記録の係,今日の定例（45分）をまとめました。違うところがあれば教えてください
      - type: screen
        title: 📝 定例の要点
        note: 1月27日・5人
        close: true
        blocks[3]:
          - type: stats
            items[3]:
              - [2]: 決まったこと,3
              - [2]: 宿題,4
              - [2]: 持ち越し,1
          - type: accordion
            one: true
            items[4]{text,note,open}:
              ✅ 検索の公開は 2/10 にする,画面テストの残り2件が直ることが条件です。直らなければ1週間のばします。,true
              ✅ 問い合わせの当番は週替わり,月曜の朝に交代します。当番表は林さんが作ります。,
              ✅ 古い管理画面は 3月末に閉じる,2月のうちに使っている人へ案内を出します。,
              ⏭ 持ち越し：通知の文面,案が2つあり、次回に決めます。,
          - type: checklist
            title: 宿題
            items[4]{text,checked,note}:
              青木：公開の手順を書く,,2/3
              林：当番表を作る,true,1/30
              森：画面テストを直す,,2/6
              あなた：閉じる案内の文を出す,,2/5
      - type: bubbles
        items[2]{who,text,side}:
          ,案内の文は私で合っています。2/5 までに出します,right
          📝 記録の係,ありがとうございます。この形で皆さんに配ります,
~~~
---
**💬 タスクの振り分け（会話）**

今週のタスクが人ごとのレーンで会話に並び、1つ動かしてもらってから同意する

~~~toon
ui-mock:
  title: タスクの振り分け（会話）
  chrome: window
  window_title: "# 今週の計画（見本）"
  parts[6]:
    - kind: bubble
      text: 今週の8件を3人に分けてみました
    - kind: card
      title: 🗂 今週の振り分け
      close: true
      parts[2]:
        - kind: columns
          items[3]:
            - title: 青木（3）
              parts[1]:
                - kind: rows
                  items[3]{text,icon,note}:
                    検索の直し,🐞,2日
                    公開の手順,📄,1日
                    相談の準備,💬,半日
            - title: 林（3）
              parts[1]:
                - kind: rows
                  items[3]{text,icon,note}:
                    当番表,📅,半日
                    画面の文言,✏️,1日
                    絞り込みの札,🎨,2日
            - title: あなた（2）
              parts[1]:
                - kind: rows
                  items[2]{text,icon,note}:
                    案内の文,📣,1日
                    集計の誤り,🐞,2日
        - kind: bars
          items[3]{label,value,note,tone}:
            青木,70,3.5日,
            林,70,3.5日,
            あなた,60,3日,
    - kind: bubble
      text: 「相談の準備」は私が持ちます。ほかはこのままで
      side: right
    - kind: chip
      text: 👌 これで
      on: true
    - kind: chip
      text: 🔀 入れ替える
    - kind: input
      text: 動かしたい件を書く
~~~
---
**👆 タスクの振り分け（会話）**

動くところ: 札で絞り込む・✕ でカードを片づける・横に送る

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 🗂 計画の係とのトーク
    blocks[3]:
      - type: bubbles
        items[1]{who,text}:
          🗂 計画の係,今週の8件を3人に分けてみました。人の札を押すとその人の分だけになります
      - type: screen
        title: 🗂 今週の振り分け
        close: true
        blocks[2]:
          - type: filter
            label: だれの分？
            one: true
            tags[3]: 青木,林,あなた
            items[8]{icon,text,note,tags}:
              🐞,検索の直し,2日,青木
              📄,公開の手順,1日,青木
              💬,相談の準備,半日,青木
              📅,当番表,半日,林
              ✏️,画面の文言,1日,林
              🎨,絞り込みの札,2日,林
              📣,案内の文,1日,あなた
              🐞,集計の誤り,2日,あなた
          - type: gallery
            look: wide
            label: 持ち時間
            items[3]:
              - title: 青木
                blocks[1]{type,label,value,maximum}:
                  progress,3.5日 / 5日,7,10
              - title: 林
                blocks[1]{type,id,label,value,maximum}:
                  progress,hayashi-days,3.5日 / 5日,7,10
              - title: あなた
                blocks[1]{type,label,value,maximum}:
                  progress,3日 / 5日,6,10
      - type: bubbles
        items[2]{who,text,side}:
          ,「相談の準備」は私が持ちます。ほかはこのままで,right
          🗂 計画の係,移しました。青木さん 3日、あなた 3.5日です,
~~~
---
**💬 当番の交代（会話）**

当番の日を替わってほしいと頼まれ、週の当番表と候補を見て、1日引き受けて1日返す

~~~toon
ui-mock:
  title: 当番の交代（会話）
  chrome: phone
  window_title: 森（見本）
  parts[6]:
    - kind: bubble
      text: 木曜の夜の当番、代わってもらえませんか
    - kind: card
      title: 📟 今週の当番
      close: true
      parts[4]:
        - kind: table
          rows[6]:
            - [3]: 日,昼,夜
            - [3]: 月,青木,林
            - [3]: 火,林,あなた
            - [3]: 水,あなた,青木
            - [3]: 木,青木,森
            - [3]: 金,林,青木
        - kind: radio
          items[3]: 木の夜を引き受ける,火の夜と入れ替える,今回はむずかしい
          selected: 2
        - kind: toast
          text: 入れ替えても連続2夜にはなりません
          tone: success
          icon: ✓
        - kind: chip
          text: 🔁 入れ替える
          on: true
    - kind: bubble
      text: 火曜の夜と入れ替えならできます
      side: right
    - kind: bubble
      text: 助かります！
      reaction: 🙏
    - kind: chip
      text: ほかの人に聞く
    - kind: input
      text: メッセージ
      leading: ＋
~~~
---
**👆 当番の交代（会話）**

動くところ: タブで切り替える・札で絞り込む・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🧑‍🔧 森さんとのトーク
    blocks[3]:
      - type: bubbles
        items[1]{who,text}:
          🧑‍🔧 森,木曜の夜の当番、代わってもらえませんか。当番表を貼ります
      - type: screen
        title: 📟 今週の当番
        close: true
        blocks[2]:
          - type: tabs
            look: segments
            tabs[2]:
              - label: 🔁 入れ替えたあと
                blocks[1]:
                  - type: table
                    headers[3]: 日,昼,夜
                    rows[5]:
                      - [3]: 月,青木,林
                      - [3]: 火,林,森
                      - [3]: 水,あなた,青木
                      - [3]: 木,青木,あなた
                      - [3]: 金,林,青木
              - label: 📋 いまの表
                blocks[1]:
                  - type: table
                    headers[3]: 日,昼,夜
                    rows[5]:
                      - [3]: 月,青木,林
                      - [3]: 火,林,あなた
                      - [3]: 水,あなた,青木
                      - [3]: 木,青木,森
                      - [3]: 金,林,青木
          - type: filter
            label: 木の夜に入れる人
            one: true
            tags[2]: 入れ替えできる,むずかしい
            items[3]{icon,text,note,tags}:
              👤,あなた,火の夜と入れ替え,入れ替えできる
              林,林,月の夜と入れ替え,入れ替えできる
              青,青木,水・金が夜で3夜になる,むずかしい
      - type: bubbles
        items[3]{who,text,side,reaction}:
          ,火曜の夜と入れ替えならできます,right,
          🧑‍🔧 森,助かります！表は私が直しておきます,,🙏
          ,お願いします,right,
~~~
---
**💬 リリース前のチェック（会話）**

出す前の段階を、手順・チェックリスト・進み具合で一緒にたどり、最後の1つを報告する

~~~toon
ui-mock:
  title: リリース前のチェック（会話）
  chrome: phone
  theme: dark
  window_title: 🚀 リリース係（見本）
  parts[7]:
    - kind: bubble
      text: v2.8.0 の出す前の確認です。いま3段目です
    - kind: card
      title: 🧭 どこまで来たか
      close: true
      parts[2]:
        - kind: stepper
          items[4]: 凍結,テスト,確認,公開
          selected: 3
        - kind: progress
          text: 確認
          value: 75
    - kind: card
      title: ☑️ 確認の4つ
      close: true
      parts[1]:
        - kind: checklist
          items[4]{text,checked}:
            変更の一覧を書いた,true
            検証環境で一通りさわった,true
            巻き戻しを試した,true
            告知の文を用意した,false
    - kind: bubble
      text: 告知の文もできました
      side: right
    - kind: chip
      text: ✅ 全部すんだ
      on: true
      tone: success
    - kind: chip
      text: ⏸ 止める
      tone: danger
    - kind: input
      text: 気になる点を書く
~~~
---
**👆 リリース前のチェック（会話）**

動くところ: 印を付ける・開け閉めする・カードを1行にしまう・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🚀 リリース係とのトーク
    blocks[4]:
      - type: bubbles
        items[1]{who,text}:
          🚀 リリース係,v2.8.0 の出す前の確認です。いま3段目の「確認」です
      - type: screen
        title: 🧭 どこまで来たか
        close: fold
        blocks[2]:
          - type: stepper
            label: 公開まで
            current: 3
            steps[4]{label,note}:
              凍結,新しい変更を止めた
              テスト,214件 合格
              確認,人の目で見る
              公開,15:00
          - type: progress
            shape: ring
            label: 確認
            value: 3
            maximum: 4
      - type: screen
        title: ☑️ 確認の4つ
        close: true
        blocks[2]:
          - type: checklist
            title: 出す前に
            items[4]{text,checked,note}:
              変更の一覧を書いた,true,12件
              検証環境で一通りさわった,true,会計・請求・検索
              巻き戻しを試した,true,4分で戻った
              告知の文を用意した,,公開と同時に出す
          - type: accordion
            items[2]{text,note}:
              ⏸ 止める目安,確認で1つでも直せないものが出たら、公開を1日のばします。
              📣 告知の型,何が変わるか、いつからか、困ったときの窓口の3つを書きます。
      - type: bubbles
        items[2]{who,text,side}:
          ,告知の文もできました,right
          🚀 リリース係,4つともすみました。15:00 の公開に進みます,
~~~
---
**💬 問い合わせの振り分け（会話）**

ブラウザの窓口で、待っている問い合わせを種類でしぼり、まとめて担当へ渡す

~~~toon
ui-mock:
  title: 問い合わせの振り分け（会話）
  chrome: browser
  window_title: support.example.com/inbox
  parts[7]:
    - kind: bubble
      text: 朝までに届いた問い合わせは 14件です
    - kind: card
      title: 📥 待っている問い合わせ
      close: true
      parts[3]:
        - kind: stats
          items[3]{label,value}:
            待ち,"14"
            急ぎ,"2"
            平均の待ち,38分
        - kind: tabs
          look: segments
          items[4]: すべて,請求,不具合,使い方
          selected: 3
        - kind: rows
          items[3]{text,icon,note}:
            一覧が開かない,🔥,急ぎ
            絞り込みが消える,🐞,"#128 と同じ"
            印刷がずれる,🐞,昨日から
    - kind: bubble
      text: 不具合の3件は開発チームへ回してください
      side: right
    - kind: chip
      text: 🛠 開発へ
      on: true
    - kind: chip
      text: 💴 経理へ
    - kind: chip
      text: 📚 案内を返す
    - kind: input
      text: 振り分けの指示を書く
      leading: 🔍
~~~
---
**👆 問い合わせの振り分け（会話）**

動くところ: 札で絞り込む・開け閉めする・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: 📮 窓口の係とのトーク
    blocks[3]:
      - type: bubbles
        items[1]{who,text}:
          📮 窓口の係,朝までに届いた問い合わせは 14件です。種類の札で絞れます（内容は見本です）
      - type: screen
        title: 📥 待っている問い合わせ
        close: true
        blocks[3]:
          - type: stats
            items[3]:
              - [2]: 待ち,14
              - [2]: 急ぎ,2
              - [2]: 平均の待ち,38分
          - type: filter
            label: 種類
            tags[4]: 💴 請求,🐞 不具合,📚 使い方,🔥 急ぎ
            items[8]{icon,text,note,tags}:
              🔥,一覧が開かない,"07:12",🐞 不具合|🔥 急ぎ
              🐞,絞り込みが消える,"#128 と同じ",🐞 不具合
              🐞,印刷がずれる,昨日から,🐞 不具合
              🔥,請求書が2通届いた,"08:03",💴 請求|🔥 急ぎ
              💴,宛名を変えたい,,💴 請求
              💴,支払いの日を知りたい,,💴 請求
              📚,担当者を増やす方法,,📚 使い方
              📚,書き出しの形式,,📚 使い方
          - type: accordion
            one: true
            items[3]{text,note}:
              🛠 開発へ回すもの,動かない・表示がおかしい。画面の名前と起きた時刻を添えます。
              💴 経理へ回すもの,請求書・支払い・宛名。契約の番号を添えます。
              📚 案内を返すもの,手引きに答えがあるもの。該当のページを添えて返します。
      - type: bubbles
        items[2]{who,text,side}:
          ,不具合の3件は開発チームへ回してください,right
          📮 窓口の係,3件を開発へ回しました。残りは 11件です,
~~~
---
**💬 アンケートの集計（会話）**

答えが棒と星で届き、共有する前にチームごとの内訳を頼む

~~~toon
ui-mock:
  title: アンケートの集計（会話）
  chrome: window
  window_title: "# ふりかえり（見本）"
  parts[6]:
    - kind: bubble
      text: 新しい検索のアンケートを締め切りました（回答 40人）
    - kind: card
      title: 📊 使いやすさ
      close: true
      parts[4]:
        - kind: tabs
          look: segments
          items[3]: 全体,開発,窓口
          selected: 1
        - kind: bars
          items[4]{label,value,note,tone}:
            とても使いやすい,45,18人,success
            使いやすい,30,12人,
            ふつう,15,6人,
            使いにくい,10,4人,danger
        - kind: rating
          value: 4
          text: 平均 4.1
        - kind: progress
          text: 回答した人
          value: 80
    - kind: bubble
      text: チームごとの内訳も見せてください
      side: right
    - kind: chip
      text: 📊 内訳
      on: true
    - kind: chip
      text: 📤 共有する
    - kind: input
      text: 知りたい切り口を書く
~~~
---
**👆 アンケートの集計（会話）**

動くところ: タブで切り替える・開け閉めする・カードを1行にしまう・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 📊 集計の係とのトーク
    blocks[4]:
      - type: bubbles
        items[2]{who,text,side}:
          📊 集計の係,新しい検索のアンケートを締め切りました（50人のうち 40人が回答）,
          ,チームごとの内訳も見せてください,right
      - type: screen
        title: 📊 使いやすさ
        note: 数字は見本です
        close: fold
        blocks[1]:
          - type: tabs
            look: segments
            tabs[3]:
              - label: 全体
                blocks[5]:
                  - type: progress
                    label: とても使いやすい（18人）
                    value: 18
                    maximum: 40
                  - type: progress
                    label: 使いやすい（12人）
                    value: 12
                    maximum: 40
                  - type: progress
                    label: ふつう（6人）
                    value: 6
                    maximum: 40
                  - type: progress
                    label: 使いにくい（4人）
                    value: 4
                    maximum: 40
                  - type: rating
                    items[1]{label,value,note}:
                      平均,4,40人
              - label: 開発
                blocks[2]:
                  - type: table
                    headers[2]: 答え,人数
                    rows[4]:
                      - [2]: とても使いやすい,12
                      - [2]: 使いやすい,8
                      - [2]: ふつう,3
                      - [2]: 使いにくい,1
                  - type: rating
                    items[1]{label,value,note}:
                      平均,4.5,24人
              - label: 窓口
                blocks[2]:
                  - type: table
                    headers[2]: 答え,人数
                    rows[4]:
                      - [2]: とても使いやすい,6
                      - [2]: 使いやすい,4
                      - [2]: ふつう,3
                      - [2]: 使いにくい,3
                  - type: rating
                    items[1]{label,value,note}:
                      平均,3.5,16人
      - type: screen
        title: 💬 自由に書かれた声
        close: true
        blocks[1]:
          - type: accordion
            items[3]{text,note}:
              👍 速くなった（9人）,結果が出るまでの待ちが短くなった、という声が多めです。
              🤔 絞り込みが分かりにくい（5人）,札を2つ選んだときの意味が伝わっていません。
              🙏 履歴がほしい（3人）,前に探した言葉をもう一度使いたい、という要望です。
      - type: bubbles
        items[2]{who,text,side}:
          ,窓口の点が低いですね。絞り込みの説明を足しましょう,right
          📊 集計の係,宿題に入れました。この集計を定例の部屋に貼ります,
~~~
---
**💬 パスワード再設定の案内（会話）**

再設定の手順がカードで届き、済んだら片づけられる

~~~toon
ui-mock:
  title: パスワード再設定の案内（会話）
  chrome: phone
  window_title: 🔑 あおば会員サポート（見本）
  parts[6]:
    - kind: bubble
      text: パスワードを忘れました
      side: right
    - kind: bubble
      text: 再設定の流れはこの4つです。いまは2番です
    - kind: card
      title: 🔑 再設定の流れ
      close: true
      parts[3]:
        - kind: stepper
          items[4]: 本人確認,メール,新しい合言葉,完了
          selected: 2
        - kind: checklist
          items[3]{text,checked}:
            登録のメールを開く（user@example.com）,true
            届いたメールのボタンを押す,false
            30分以内に新しいパスワードを決める,false
        - kind: toast
          icon: ⏳
          tone: warning
          text: メールは30分で使えなくなります
    - kind: chip
      text: 届いた
      on: true
    - kind: chip
      text: 届かない
    - kind: input
      text: メッセージ
      leading: ＋
~~~
---
**👆 パスワード再設定の案内（会話）**

動くところ: 印を付ける・開け閉めする・カードを1行にしまう・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🔑 あおば会員サポート
    blocks[4]:
      - type: bubbles
        items[2]{who,text,side}:
          ,パスワードを忘れました,right
          🔑 サポート,再設定の流れをカードで出します。終わったら ✕ で片づけてください,
      - type: screen
        title: 🔑 再設定の流れ
        note: メールは30分で使えなくなります
        close: fold
        blocks[2]:
          - type: stepper
            label: 再設定
            current: 2
            steps[4]{label,note}:
              本人確認,登録のメールアドレスを入れる
              メール,届いたメールのボタンを押す
              新しいパスワード,8文字以上・前と違うもの
              完了,ほかの端末は自動でログアウト
          - type: checklist
            title: いまやること
            items[3]{text,checked,note}:
              登録のメールを開く,true,user@example.com
              届いたメールのボタンを押す,,件名は「再設定のご案内」
              新しいパスワードを決める,,ここには書かないでください
      - type: screen
        title: 📭 届かないとき
        close: true
        blocks[1]:
          - type: accordion
            one: true
            items[3]{text,note,open}:
              迷惑メールの箱,「再設定」で探すと見つかることがあります,true
              アドレスの打ち間違い,もう一度 1番からやり直せます,
              5分待っても来ない,再送は1日に3回までです,
      - type: bubbles
        items[2]{who,text,side}:
          ,届きました。変えられました,right
          🔑 サポート,よかったです。カードは ✕ で消せます,
~~~
---
**💬 プランの変更（会話）**

会話の中でプランを見比べ、1つ選ぶと月々の差額が分かる

~~~toon
ui-mock:
  title: プランの変更（会話）
  chrome: phone
  theme: dark
  window_title: 📶 そらまめ通信（見本）
  parts[4]:
    - kind: bubble
      text: 毎月ギガが余るので、安くしたいです
      side: right
    - kind: bubble
      text: 3つのプランです。太い枠がおすすめです
    - kind: card
      title: 📶 プランをくらべる
      close: true
      parts[6]:
        - kind: cells
          look: grid
          header: true
          rows[4]:
            - [4]: "",かるい,ふつう,たっぷり
            - [4]: 容量,3GB,10GB,30GB
            - [4]: 月額,980円,"1,980円","2,980円"
            - [4]: 通話,30秒20円,5分無料,かけ放題
          chosen[1]: r3c2
          tones[1]{cell,tone}:
            r1c3,info
        - kind: progress
          text: 先月使った量（10GB のうち 2GB）
          value: 20
        - kind: pairs
          items[3]{label,value,look}:
            いま（ふつう）,"1,980円",strike
            変更後（かるい）,980円,
            毎月の差,"－1,000円",total
        - kind: text
          text: 切り替えは来月1日。手数料は0円
          look: muted
        - kind: chip
          text: かるいにする
          on: true
        - kind: chip
          text: このまま
    - kind: input
      text: メッセージ
~~~
---
**👆 プランの変更（会話）**

動くところ: タブで切り替える・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 📶 そらまめ通信
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          ,毎月ギガが余るので、安くしたいです,right
          📶 そらまめ通信,3つのプランを並べます。札を切り替えて見くらべてください,
      - type: screen
        title: 📶 プランをくらべる
        note: 切り替えは来月1日。手数料は0円
        close: true
        blocks[2]:
          - type: tabs
            look: segments
            tabs[3]:
              - label: かるい
                blocks[2]:
                  - type: kv
                    rows[3]:
                      - [2]: 容量,3GB
                      - [2]: 月額,980円
                      - [2]: 通話,30秒20円
                  - type: revision
                    old: "1,980円"
                    new: 980円
              - label: ふつう（いま）
                blocks[1]:
                  - type: kv
                    rows[3]:
                      - [2]: 容量,10GB
                      - [2]: 月額,"1,980円"
                      - [2]: 通話,5分無料
              - label: たっぷり
                blocks[2]:
                  - type: kv
                    rows[3]:
                      - [2]: 容量,30GB
                      - [2]: 月額,"2,980円"
                      - [2]: 通話,かけ放題
                  - type: revision
                    old: "1,980円"
                    new: "2,980円"
          - type: progress
            label: 先月使った量（10GB のうち）
            value: 2
            maximum: 10
      - type: bubbles
        items[2]{who,text,side}:
          ,かるいにします,right
          📶 そらまめ通信,来月1日から「かるい」に変わります。受付番号は 000-0000 です,
~~~
---
**💬 解約の手続き（会話）**

引き止めなしで解約を進める。終わるもの、残るもの、出る前に確かめる短い一覧

~~~toon
ui-mock:
  title: 解約の手続き（会話）
  chrome: phone
  window_title: 🎬 ひだまり動画（見本）
  parts[5]:
    - kind: bubble
      text: 解約したいです
      side: right
    - kind: bubble
      text: 承知しました。引き止めはしません。内容だけご確認ください
    - kind: card
      title: 🚪 解約の内容
      close: true
      parts[5]:
        - kind: pairs
          items[4]{label,value,look}:
            見られる最後の日,1月31日,
            次の請求,なし,
            視聴の記録,90日残ります,muted
            解約の手数料,0円,total
        - kind: toggle
          text: 💾 視聴の記録を残す
          on: true
        - kind: radio
          items[3]: 理由は答えない,あまり見なかった,値段
          selected: 1
        - kind: chip
          text: 解約する
          on: true
          tone: danger
        - kind: chip
          text: やめておく
    - kind: toast
      icon: ✓
      tone: success
      text: 解約を受け付けました（受付 000-0000）
    - kind: input
      text: メッセージ
~~~
---
**👆 解約の手続き（会話）**

動くところ: スイッチで出し分ける・印を付ける・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🎬 ひだまり動画
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          ,解約したいです,right
          🎬 ひだまり動画,承知しました。引き止めはしません。内容だけご確認ください,
      - type: screen
        title: 🚪 解約の内容
        note: 理由は答えなくてかまいません
        close: true
        blocks[3]:
          - type: kv
            rows[4]:
              - [2]: 見られる最後の日,1月31日
              - [2]: 次の請求,なし
              - [2]: 視聴の記録,90日残ります
              - [2]: 解約の手数料,0円
          - type: checklist
            title: 出る前に
            items[3]{text,checked,note}:
              最後の日を確かめた,true,
              続きが気になる作品をメモした,,
              家族の端末にも伝えた,,
          - type: switch
            label: 💾 視聴の記録を残す
            on: true
            blocks[1]:
              - type: notice
                tone: info
                title: 90日残します
                text: 戻ってきたとき、続きから見られます。
            off[1]:
              - type: notice
                tone: warn
                title: すぐ消します
                text: 消した記録は元に戻せません。
      - type: bubbles
        items[2]{who,text,side}:
          ,これで解約してください,right
          🎬 ひだまり動画,受け付けました（受付 000-0000）。1月31日まで見られます,
~~~
---
**💬 住所変更の確認（会話）**

新しい住所を送ると、前と後が並び、どこまで変わるかが示される

~~~toon
ui-mock:
  title: 住所変更の確認（会話）
  chrome: browser
  window_title: くるみ電力（見本）／ サポート
  parts[3]:
    - kind: bubble
      text: 引っ越すので住所を変えたいです
      side: right
    - kind: card
      title: 🏠 住所の変更
      close: true
      parts[5]:
        - kind: columns
          items[2]:
            - title: いまの住所
              parts[1]:
                - kind: pairs
                  items[3]{label,value,look}:
                    郵便番号,000-0000,strike
                    住所,みどり市1丁目0-0,strike
                    部屋,000号,strike
            - title: 新しい住所
              parts[1]:
                - kind: pairs
                  items[3]{label,value}:
                    郵便番号,000-0001
                    住所,はなぞの町2丁目0-0
                    部屋,000号
        - kind: field
          label: いつから
          text: 2月1日（月）
          note: この日から新しい住所で検針します
        - kind: checklist
          items[3]{text,checked}:
            請求書の送り先も変える,true
            いまの家の電気を止める,true
            ガスも同じ住所にする,false
        - kind: chip
          text: この内容で変える
          on: true
        - kind: chip
          text: 直す
    - kind: input
      text: メッセージを書く
~~~
---
**👆 住所変更の確認（会話）**

動くところ: 印を付ける・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: 🏠 くるみ電力のサポート
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          ,引っ越すので住所を変えたいです,right
          🏠 くるみ電力,いただいた住所を並べました。何を一緒に変えるか選んでください,
      - type: screen
        title: 🏠 住所の変更
        note: 2月1日（月）から新しい住所で検針します
        close: true
        blocks[2]:
          - type: table
            caption: 前と後
            headers[3]: 項目,いま,新しい
            rows[3]:
              - [3]: 郵便番号,000-0000,000-0001
              - [3]: 住所,みどり市1丁目0-0,はなぞの町2丁目0-0
              - [3]: 部屋,000号,000号
          - type: checklist
            title: 一緒に変えるもの
            items[3]{text,checked,note}:
              請求書の送り先,true,
              いまの家の電気を止める,true,1月31日の夜まで使えます
              ガスも同じ住所にする,,別の窓口につなぎます
      - type: bubbles
        items[2]{who,text,side}:
          ,この内容でお願いします,right
          🏠 くるみ電力,変更を受け付けました。確認のはがきを新しい住所へ送ります,
~~~
---
**💬 故障の切り分けと訪問日（会話）**

ルーターがつながらない。チェックで原因をしぼり、2枚目で訪問の枠を選ぶ

~~~toon
ui-mock:
  title: 故障の切り分けと訪問日（会話）
  chrome: phone
  window_title: 🛠 つばめ光サポート（見本）
  parts[7]:
    - kind: bubble
      text: 朝からネットにつながりません
      side: right
    - kind: card
      title: 🔍 切り分け
      close: true
      parts[2]:
        - kind: checklist
          items[4]{text,checked}:
            電源ランプは緑,true
            線が抜けていない,true
            電源を入れ直した,true
            回線ランプが緑,false
        - kind: toast
          icon: 🔴
          tone: danger
          text: 回線ランプが赤：機器の交換が必要そうです
    - kind: bubble
      text: 訪問できる時間です。× は埋まっています
    - kind: card
      title: 📅 訪問の枠
      close: true
      parts[2]:
        - kind: cells
          look: keys
          header: true
          rows[3]:
            - [4]: "",12/29,12/30,1/4
            - [4]: 午前,×,○,○
            - [4]: 午後,○,×,○
          chosen[1]: r2c3
          off[1]: ×
        - kind: pairs
          items[3]{label,value,look}:
            選んだ枠,12/30 午前（9〜12時）,
            作業の時間,約40分,muted
            交換の費用,0円,total
    - kind: chip
      text: 12/30 午前
      on: true
    - kind: chip
      text: 電話がいい
    - kind: input
      text: メッセージ
~~~
---
**👆 故障の切り分けと訪問日（会話）**

動くところ: 選ぶと数と合計が変わる・印を付ける・開け閉めする・カードを1行にしまう

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🛠 つばめ光サポート
    blocks[5]:
      - type: bubbles
        items[2]{who,text,side}:
          ,朝からネットにつながりません,right
          🛠 つばめ光,順に確かめましょう。できたものに印をつけてください,
      - type: screen
        title: 🔍 切り分け
        close: fold
        blocks[2]:
          - type: checklist
            title: 機器の前で
            items[4]{text,checked,note}:
              電源ランプは緑,,消えていたら差し直す
              線が抜けていない,,壁と機器の両方
              電源を入れ直した,,抜いて30秒待つ
              回線ランプが緑,,赤なら下の「赤のとき」へ
          - type: accordion
            one: true
            items[2]{text,note}:
              🔴 回線ランプが赤のとき,機器か線の故障です。訪問で交換します（0円）
              🟢 全部緑なのにつながらない,端末の無線を切って入れ直してください
      - type: bubbles
        items[2]{who,text,side}:
          ,回線ランプが赤です,right
          🛠 つばめ光,訪問で交換します。空いている枠を1つ選んでください,
      - type: screen
        title: 📅 訪問の枠
        note: 薄い枠は埋まっています。作業は約40分
        close: true
        blocks[1]:
          - type: tally
            label: 枠を1つ
            look: cells
            columns: 3
            unit: 円
            items[6]{text,note,value,most,off}:
              12/29 午前,9〜12時,0,1,true
              12/30 午前,9〜12時,0,1,
              1/4 午前,9〜12時,0,1,
              12/29 午後,13〜17時,0,1,
              12/30 午後,13〜17時,0,1,true
              1/4 午後,13〜17時,0,1,
      - type: bubbles
        items[2]{who,text,side}:
          ,12/30 の午前でお願いします,right
          🛠 つばめ光,12/30 午前で承りました。前日に担当から連絡します,
~~~
---
**💬 初期設定の手伝い（会話）**

新しい機器を会話の中で順に設定する。進み具合と今の手順が1枚に入る

~~~toon
ui-mock:
  title: 初期設定の手伝い（会話）
  chrome: phone
  window_title: 🤖 おそうじロボ ころん（見本）
  parts[5]:
    - kind: bubble
      text: 箱から出しました。次は？
      side: right
    - kind: card
      title: 🧰 初期設定
      close: true
      parts[3]:
        - kind: progress
          text: 初期設定 3 ／ 5
          value: 60
        - kind: timeline
          items[5]{text,note,state}:
            充電台を壁ぎわに置く,左右50cmあける,done
            本体を台にのせる,ランプが点滅,done
            家の無線につなぐ,ボタンを3秒押す,now
            部屋の地図を作る,約20分,todo
            掃除の時間を決める,,todo
        - kind: image
          art: 🤖📶
          text: ランプが青く光ればつながっています
    - kind: chip
      text: 青く光った
      on: true
    - kind: chip
      text: 光らない
    - kind: input
      text: メッセージ
~~~
---
**👆 初期設定の手伝い（会話）**

動くところ: スイッチで出し分ける・✕ でカードを片づける・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🤖 おそうじロボ ころん
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          ,箱から出しました。次は？,right
          🤖 ころん,いっしょに進めましょう。終わったものに印をどうぞ,
      - type: screen
        title: 🧰 初期設定
        note: 全部で約30分
        close: true
        blocks[3]:
          - type: progress
            shape: ticks
            label: 進み具合
            value: 3
            maximum: 5
          - type: stepper
            look: timeline
            label: 手順
            current: 3
            steps[5]{label,note}:
              充電台を壁ぎわに置く,左右50cmあける
              本体を台にのせる,ランプが点滅
              家の無線につなぐ,ボタンを3秒押す
              部屋の地図を作る,約20分
              掃除の時間を決める,あとで変えられます
          - type: switch
            label: 💡 ランプが光らないとき
            on: false
            blocks[1]:
              - type: list
                items[3]{icon,text,note}:
                  🔌,台の電源を差し直す,
                  🔘,本体の底のスイッチを入れる,
                  🔋,10分充電してからやり直す,
      - type: bubbles
        items[2]{who,text,side}:
          ,青く光りました,right
          🤖 ころん,つながりました。次は地図作りです。床の物を片づけて待っていてください,
~~~
---
**💬 通知の設定（会話）**

通知が多いと伝えると、切り替えのスイッチが会話の中に出る

~~~toon
ui-mock:
  title: 通知の設定（会話）
  chrome: phone
  theme: dark
  window_title: 🔔 かもめ家計簿（見本）
  parts[4]:
    - kind: bubble
      text: 通知が多すぎます…
      side: right
    - kind: bubble
      text: ここで切り替えられます。大事な2つだけ残す形にしました
    - kind: card
      title: 🔔 通知
      close: true
      parts[6]:
        - kind: toggle
          text: 引き落としの前日
          on: true
        - kind: toggle
          text: 予算をこえたとき
          on: true
        - kind: toggle
          text: 毎日のまとめ
        - kind: toggle
          text: おすすめ・お知らせ
        - kind: select
          text: 鳴らさない時間
          items[2]: "22:00","7:00"
        - kind: chip
          text: これでよい
          on: true
    - kind: input
      text: メッセージ
~~~
---
**👆 通知の設定（会話）**

動くところ: スイッチで出し分ける・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🔔 かもめ家計簿
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          ,通知が多すぎます…,right
          🔔 かもめ家計簿,ここで切り替えられます。切ると何が来なくなるかも出ます,
      - type: screen
        title: 🔔 通知
        note: "22:00〜7:00 は鳴らしません"
        close: true
        blocks[4]:
          - type: switch
            label: 💳 引き落としの前日
            on: true
            blocks[1]{type,text}:
              output,🔔 前日の 9:00 に1回
            off[1]{type,text}:
              output,🔕 残高不足に気づきにくくなります
          - type: switch
            label: 📈 予算をこえたとき
            on: true
            blocks[1]{type,text}:
              output,🔔 こえた日に1回
            off[1]{type,text}:
              output,🔕 月末のまとめだけになります
          - type: switch
            label: 🗓 毎日のまとめ
            on: false
            blocks[1]{type,text}:
              output,🔔 毎晩 20:00
            off[1]{type,text}:
              output,🔕 来ません
          - type: switch
            label: 📣 おすすめ・お知らせ
            on: false
            blocks[1]{type,text}:
              output,🔔 週に2〜3回
            off[1]{type,text}:
              output,🔕 来ません
      - type: bubbles
        items[2]{who,text,side}:
          ,静かになりそうです,right
          🔔 かもめ家計簿,いつでも「通知」と送れば、このカードをまた出します,
~~~
---
**💬 請求の内訳の説明（会話）**

今月の請求が高い理由を聞くと、内訳と項目ごとの割合が返る

~~~toon
ui-mock:
  title: 請求の内訳の説明（会話）
  chrome: phone
  window_title: 💧 みなも水道（見本）
  parts[6]:
    - kind: bubble
      text: 今月、高くないですか？
      side: right
    - kind: bubble
      text: 12月分の内訳です。使った量が先月より 6㎥ 多めでした
    - kind: card
      title: 🧾 請求の内訳
      close: true
      parts[2]:
        - kind: pairs
          items[5]{label,value,look}:
            基本料金,"1,200円",
            使った分 24㎥,"3,360円",
            下水道,"2,100円",
            先月,"5,820円",muted
            今月の合計,"6,660円",total
        - kind: bars
          items[3]{label,value,note,tone}:
            10月,60,18㎥,
            11月,60,18㎥,
            12月,80,24㎥,warning
    - kind: chip
      text: わかった
      on: true
    - kind: chip
      text: 漏れてないか調べたい
    - kind: input
      text: メッセージ
~~~
---
**👆 請求の内訳の説明（会話）**

動くところ: タブで切り替える・開け閉めする・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 💧 みなも水道
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          ,今月、高くないですか？,right
          💧 みなも水道,12月分の内訳です。月を切り替えてくらべられます,
      - type: screen
        title: 🧾 請求の内訳
        close: true
        blocks[3]:
          - type: tabs
            look: segments
            tabs[2]:
              - label: 12月
                blocks[1]:
                  - type: table
                    headers[2]: 項目,金額
                    rows[4]:
                      - [2]: 基本料金,"1,200円"
                      - [2]: 使った分 24㎥,"3,360円"
                      - [2]: 下水道,"2,100円"
                      - [2]: 合計,"6,660円"
              - label: 11月
                blocks[1]:
                  - type: table
                    headers[2]: 項目,金額
                    rows[4]:
                      - [2]: 基本料金,"1,200円"
                      - [2]: 使った分 18㎥,"2,520円"
                      - [2]: 下水道,"2,100円"
                      - [2]: 合計,"5,820円"
          - type: progress
            label: 12月の使用量（30㎥ のうち）
            value: 24
            maximum: 30
          - type: accordion
            items[2]{text,note}:
              🚿 多くなりやすいとき,来客・冬の追いだき・水やり
              🔧 漏れを自分で確かめる,蛇口を全部しめて、メーターの小さな羽根が回るか見る
      - type: bubbles
        items[2]{who,text,side}:
          ,年末に人が来ていました。納得です,right
          💧 みなも水道,よかったです。気になるときは「内訳」と送ってください,
~~~
---
**💬 保証の確認（会話）**

保証がまだあるかを聞くと、期間の入った保証カードが届く

~~~toon
ui-mock:
  title: 保証の確認（会話）
  chrome: phone
  window_title: 🔌 こはる家電（見本）
  parts[5]:
    - kind: bubble
      text: 炊飯器、まだ保証ききますか？
      side: right
    - kind: card
      title: 🛡 保証書
      close: true
      parts[4]:
        - kind: card
          title: 🍚 炊飯器 KH-000
          text: 製造番号 0000-0000
          note: 保証はあと 142日
          tone: success
        - kind: timeline
          items[3]{text,time,state}:
            購入,2026/05/19,done
            きょう,2026/12/28,now
            保証の終わり,2027/05/19,todo
        - kind: progress
          text: 保証の残り
          value: 39
        - kind: barcode
          text: 修理の受付で見せる番号（見本）
    - kind: chip
      text: 修理を頼む
    - kind: chip
      text: 確認だけ
      on: true
    - kind: input
      text: メッセージ
~~~
---
**👆 保証の確認（会話）**

動くところ: 開け閉めする・✕ でカードを片づける・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🔌 こはる家電
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          ,炊飯器、まだ保証ききますか？,right
          🔌 こはる家電,登録の製品を調べました。保証の中です,
      - type: screen
        title: 🛡 保証書
        note: 修理の受付でこのカードを見せてください
        close: true
        blocks[4]:
          - type: badges
            items[1]:
              - text: 保証の中
                status: pass
          - type: kv
            rows[3]:
              - [2]: 製品,炊飯器 KH-000
              - [2]: 製造番号,0000-0000
              - [2]: 残り,142日
          - type: stepper
            look: timeline
            label: 保証の期間
            current: 2
            steps[3]{time,label,note}:
              2026/05/19,購入,
              2026/12/28,きょう,
              2027/05/19,保証の終わり,延長は終わりの30日前まで
          - type: accordion
            items[2]{text,note}:
              ✅ 保証で直せる,ふつうに使っていて起きた故障
              ⚠️ 保証の外,落とした・水をかけた・内がまの傷
      - type: bubbles
        items[2]{who,text,side}:
          ,安心しました。確認だけです,right
          🔌 こはる家電,はい。カードは ✕ で片づけられます,
~~~
---
**💬 アカウントの引き継ぎ（会話）**

新しい端末へ移るものと移らないもの、読み上げる1回きりの番号

~~~toon
ui-mock:
  title: アカウントの引き継ぎ（会話）
  chrome: phone
  window_title: 🎮 どんぐり牧場（見本）
  parts[6]:
    - kind: bubble
      text: 機種変更します。データを移したい
      side: right
    - kind: card
      title: 📦 移るもの
      close: true
      parts[1]:
        - kind: table
          rows[4]:
            - [2]: もの,移る？
            - [2]: 牧場と動物,✓ 移る
            - [2]: 買ったコイン,✓ 移る
            - [2]: 端末に保存した写真,✕ 移らない
    - kind: bubble
      text: 新しい端末でこの番号を入れてください
    - kind: card
      title: 🔢 引き継ぎの番号
      close: true
      parts[3]:
        - kind: cells
          look: keys
          rows[1]:
            - [6]: 0,0,0,0,0,0
        - kind: text
          text: あと 9:41 で使えなくなります
          look: muted
        - kind: chip
          text: 番号を出し直す
    - kind: chip
      text: 入れた
      on: true
    - kind: input
      text: メッセージ
~~~
---
**👆 アカウントの引き継ぎ（会話）**

動くところ: 印を付ける・✕ でカードを片づける・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🎮 どんぐり牧場
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          ,機種変更します。データを移したい,right
          🎮 どんぐり牧場,引き継ぎのカードです。古い端末は最後まで手元に置いてください,
      - type: screen
        title: 📦 引き継ぎ
        note: 番号は10分で使えなくなります（見本：000000）
        close: true
        blocks[3]:
          - type: table
            headers[2]: もの,移る？
            rows[3]:
              - [2]: 牧場と動物,✅ 移る
              - [2]: 買ったコイン,✅ 移る
              - [2]: 端末に保存した写真,❌ 移らない
          - type: stepper
            label: 手順
            current: 2
            steps[3]{label,note}:
              古い端末で番号を出す,このカードの番号
              新しい端末で番号を入れる,最初の画面の「引き継ぐ」
              古い端末は自動でログアウト,
          - type: checklist
            title: 先にやっておく
            items[2]{text,checked,note}:
              写真を自分で保存した,,移らないため
              新しい端末にアプリを入れた,true,
      - type: bubbles
        items[2]{who,text,side}:
          ,新しいほうで牧場が見えました,right
          🎮 どんぐり牧場,おかえりなさい。動物たちも元気です,
~~~
---
**💬 アクセス権の依頼（会話）**

仕事のチャットで共有フォルダの権限を頼み、段階をカードで選ぶ

~~~toon
ui-mock:
  title: アクセス権の依頼（会話）
  chrome: window
  window_title: 社内ヘルプ（見本）
  parts[5]:
    - kind: bubble
      text: 「見積もり2027」フォルダが開けません
      side: right
    - kind: bubble
      text: 権限がありません。どの権限を頼みますか？
    - kind: card
      title: 🔐 権限の依頼
      close: true
      parts[4]:
        - kind: radio
          items[3]: 見るだけ,書きこめる,管理できる
          selected: 1
        - kind: rows
          items[2]{text,icon,note}:
            管理者：経理チーム,👥,承認する人
            ふつう1営業日で返事,⏱,
        - kind: field
          label: 理由（ひとこと）
          text: 1月の見積もりを確かめるため
        - kind: chip
          text: 依頼する
          on: true
    - kind: toast
      icon: 📨
      tone: info
      text: 依頼を送りました（承認待ち）
    - kind: input
      text: メッセージ
~~~
---
**👆 アクセス権の依頼（会話）**

動くところ: 札で絞り込む・✕ でカードを片づける・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 🗂 社内ヘルプ
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          ,「見積もり2027」フォルダが開けません,right
          🗂 ヘルプ,権限がありません。どの権限を頼むか選ぶと、できることが出ます,
      - type: screen
        title: 🔐 権限の依頼
        note: 承認は経理チーム。ふつう1営業日
        close: true
        blocks[2]:
          - type: filter
            label: 頼む権限
            one: true
            tags[3]: 👀 見るだけ,✏️ 書きこめる,🛠 管理できる
            items[5]{icon,text,tags}:
              📄,ファイルを開いて読む,👀 見るだけ|✏️ 書きこめる|🛠 管理できる
              💬,コメントをつける,👀 見るだけ|✏️ 書きこめる|🛠 管理できる
              ✏️,ファイルを直す・足す,✏️ 書きこめる|🛠 管理できる
              🗑,ファイルを消す,🛠 管理できる
              👥,ほかの人を招く,🛠 管理できる
          - type: stepper
            label: 依頼の進み
            current: 1
            steps[3]{label,note}:
              依頼を送る,理由をひとこと添える
              管理者が承認,経理チーム
              使えるようになる,通知が届きます
      - type: bubbles
        items[2]{who,text,side}:
          ,見るだけで足ります。1月の見積もりを確かめたいので,right
          🗂 ヘルプ,「見るだけ」で依頼を送りました。承認されたらここに知らせます,
~~~
---
**💬 利用状況の確認（会話）**

今月どれだけ使ったかを聞くと、数字のタイルと棒が返る

~~~toon
ui-mock:
  title: 利用状況の確認（会話）
  chrome: phone
  window_title: ☁️ わたぐも保管庫（見本）
  parts[5]:
    - kind: bubble
      text: 容量、あとどれくらい？
      side: right
    - kind: card
      title: 📊 今月の利用
      close: true
      parts[3]:
        - kind: stats
          items[3]{label,value}:
            使った量,38GB
            残り,12GB
            更新日,1月1日
        - kind: bars
          items[4]{label,value,from,note,tone}:
            📷 写真,48,0,24GB,accent
            🎞 動画,20,48,10GB,info
            📄 書類,6,68,3GB,success
            🗑 ごみ箱,2,74,1GB,warning
        - kind: toast
          icon: 💡
          tone: info
          text: ごみ箱を空にすると 1GB 戻ります
    - kind: chip
      text: 空にする
    - kind: chip
      text: 見るだけ
      on: true
    - kind: input
      text: メッセージ
~~~
---
**👆 利用状況の確認（会話）**

動くところ: 選ぶと数と合計が変わる・タブで切り替える・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: ☁️ わたぐも保管庫
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          ,容量、あとどれくらい？,right
          ☁️ わたぐも,50GB のうち 38GB です。種類ごとの量も出します,
      - type: screen
        title: 📊 今月の利用
        note: 更新日は1月1日
        close: true
        blocks[3]:
          - type: stats
            items[3]:
              - [2]: 使った量,38GB
              - [2]: 残り,12GB
              - [2]: 上限,50GB
          - type: tabs
            look: segments
            tabs[2]:
              - label: 種類ごと
                blocks[4]{type,label,value,maximum}:
                  progress,📷 写真 24GB,24,50
                  progress,🎞 動画 10GB,10,50
                  progress,📄 書類 3GB,3,50
                  progress,🗑 ごみ箱 1GB,1,50
              - label: 全体
                blocks[1]{type,shape,label,value,maximum}:
                  progress,ring,50GB のうち,38,50
          - type: tally
            label: 🧹 片づけると戻る量
            unit: GB
            items[3]{icon,text,note,value}:
              🗑,ごみ箱を空にする,30日たった物,1
              🎞,同じ動画の重なり,4本,3
              📷,ぼけた写真,候補 120枚,2
      - type: bubbles
        items[2]{who,text,side}:
          ,まだ余裕がありますね。見るだけにします,right
          ☁️ わたぐも,はい。80% をこえたらお知らせします,
~~~
---
**💬 対応の評価アンケート（会話）**

対応が終わると短い評価を頼まれる。答えずに片づけてもよいカード

~~~toon
ui-mock:
  title: 対応の評価アンケート（会話）
  chrome: browser
  theme: light
  window_title: ひなた書店（見本）／ お問い合わせ
  parts[5]:
    - kind: chip
      text: 解決済み
      tone: success
    - kind: bubble
      text: 領収書を再発行しました。ほかにございますか？
    - kind: bubble
      text: 大丈夫です。助かりました
      side: right
      reaction: 👍
    - kind: card
      title: 📝 30秒のアンケート（任意）
      close: true
      parts[4]:
        - kind: rating
          value: 4
          text: 対応の速さ
        - kind: rating
          value: 5
          text: 説明のわかりやすさ
        - kind: tabs
          look: segments
          items[3]: 解決した,一部だけ,まだ
          selected: 1
        - kind: chip
          text: 送る
          on: true
    - kind: input
      text: ひとこと（なくてもよい）
~~~
---
**👆 対応の評価アンケート（会話）**

動くところ: 選ぶと数と合計が変わる・タブで切り替える・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: 📚 ひなた書店のお問い合わせ
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side,reaction}:
          📚 ひなた書店,領収書を再発行しました。ほかにございますか？,,
          ,大丈夫です。助かりました,right,👍
      - type: screen
        title: 📝 30秒のアンケート
        note: 任意です。答えないときは ✕ で消してください
        close: true
        blocks[3]:
          - type: tally
            label: ⭐ 星をつける（5つまで）
            unit: 点
            items[2]{icon,text,most,value,count}:
              ⏱,対応の速さ,5,1,4
              💡,説明のわかりやすさ,5,1,5
          - type: tabs
            look: segments
            tabs[3]:
              - label: 解決した
                blocks[1]:
                  - type: notice
                    tone: info
                    title: ありがとうございます
                    text: このお問い合わせを閉じます。
              - label: 一部だけ
                blocks[1]:
                  - type: text
                    text: 残っている点を、このまま下に書いてください。
              - label: まだ
                blocks[1]:
                  - type: text
                    text: 同じ担当が続けてお答えします。番号は 000-0000 です。
          - type: rating
            items[1]{label,value,note}:
              みなさんの平均,4.5,先月 312件
      - type: bubbles
        items[1]{who,text}:
          📚 ひなた書店,ご回答ありがとうございました。またどうぞ
~~~
---
**💬 単語の小テスト（会話）**

5語の小テストがカードで届き、答えをその場で開いて、分かった語に印を付ける

~~~toon
ui-mock:
  title: 単語の小テスト（会話）
  chrome: phone
  window_title: 📖 ことね
  parts[6]:
    - kind: bubble
      text: 明日の小テスト、5問だけ出すね
    - kind: card
      title: 📝 第3回 くだもの編
      close: true
      parts[4]:
        - kind: text
          text: 意味を思い出してから開く
          look: muted
        - kind: accordion
          items[5]{text,open}:
            1. apple,true
            2. grape,
            3. peach,
            4. pear,
            5. persimmon,
        - kind: checklist
          items[5]{text,checked}:
            apple,true
            grape,true
            peach,true
            pear,
            persimmon,
        - kind: progress
          text: 言えた数
          value: 60
    - kind: bubble
      text: 3つ言えた！
      side: right
      reaction: 👏
    - kind: chip
      text: もう1回
      on: true
    - kind: chip
      text: 次の編へ
    - kind: input
      text: メッセージ
~~~
---
**👆 単語の小テスト（会話）**

動くところ: 印を付ける・開け閉めする・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 📖 ことねとのトーク
    blocks[4]:
      - type: bubbles
        items[2]{who,text}:
          📖 ことね,明日の小テスト、5問だけ出すね
          📖 ことね,意味を思い出してから開いてみて
      - type: screen
        title: 📝 第3回 くだもの編
        note: 開くと答えが出ます
        close: true
        blocks[2]:
          - type: accordion
            one: true
            items[5]{text,note}:
              1. apple,りんご
              2. grape,ぶどう
              3. peach,もも
              4. pear,なし
              5. persimmon,かき
          - type: checklist
            title: 言えた単語
            items[5]{text,checked}:
              apple,true
              grape,true
              peach,true
              pear,
              persimmon,
      - type: bubbles
        items[2]{who,text,side,reaction}:
          わたし,3つ言えた！,right,👏
          📖 ことね,残りの2つは朝にもう1回やろう,,
      - type: badges
        items[2]: ↺ もう1回,次の編へ
~~~
---
**💬 宿題の進み具合（会話）**

休みの宿題を聞かれ、教科ごとの進み具合の棒で答える

~~~toon
ui-mock:
  title: 宿題の進み具合（会話）
  chrome: phone
  window_title: 🏠 うちのグループ
  parts[6]:
    - kind: bubble
      text: 冬休みの宿題、どこまで進んだ？
    - kind: card
      title: 📚 宿題の進み具合
      close: true
      parts[4]:
        - kind: bars
          items[4]{label,value,note,tone}:
            国語 読書感想文,100,済み,success
            算数 ドリル,60,18/30ページ,accent
            理科 観察,25,1/4回,warning
            図工 ポスター,0,まだ,neutral
        - kind: text
          text: 残り 9日
          look: muted
        - kind: divider
          text: 今日やる分
        - kind: checklist
          items[3]{text,checked}:
            算数 ドリル 3ページ,true
            理科 観察 2回目,
            ポスターの下書き,
    - kind: bubble
      text: 算数は今日 3ページやる
      side: right
    - kind: chip
      text: えらい
      on: true
    - kind: chip
      text: 手伝う？
    - kind: input
      text: メッセージ
~~~
---
**👆 宿題の進み具合（会話）**

動くところ: 印を付ける・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🏠 うちのグループ
    blocks[3]:
      - type: bubbles
        items[1]{who,text}:
          👩 おかあさん,冬休みの宿題、どこまで進んだ？
      - type: screen
        title: 📚 宿題の進み具合
        note: 残り 9日
        close: true
        blocks[5]:
          - type: progress
            label: 国語 読書感想文
            value: 1
            maximum: 1
          - type: progress
            label: 算数 ドリル（ページ）
            value: 18
            maximum: 30
          - type: progress
            shape: ticks
            label: 理科 観察（回）
            value: 1
            maximum: 4
          - type: progress
            label: 図工 ポスター
            value: 0
            maximum: 1
          - type: checklist
            title: 今日やる分
            items[3]{text,checked,note}:
              算数 ドリル 3ページ,true,19〜21
              理科 観察 2回目,,朝のうちに
              ポスターの下書き,,
      - type: bubbles
        items[2]{who,text,side}:
          わたし,算数は今日 3ページやる,right
          👩 おかあさん,えらい。観察は朝いっしょに見よう,
~~~
---
**💬 献立と買い物の分担（会話）**

1週間の夕飯を小さな升目で決め、買い物を2人に分ける

~~~toon
ui-mock:
  title: 献立と買い物の分担（会話）
  chrome: phone
  window_title: 🍳 今週のごはん
  parts[7]:
    - kind: bubble
      text: 今週の夜ごはん、これでどう？
    - kind: card
      title: 🗓 夜ごはん
      close: true
      parts[1]:
        - kind: cells
          look: grid
          header: true
          rows[2]:
            - [5]: 月,火,水,木,金
            - [5]: カレー,焼き魚,うどん,残りカレー,鍋
          chosen[1]: 鍋
    - kind: card
      title: 🛒 買い物の分担
      close: true
      parts[2]:
        - kind: tabs
          look: segments
          items[2]: はると,みお
          selected: 1
        - kind: checklist
          items[4]{text,checked}:
            にんじん 3本,true
            たまねぎ 2個,true
            白身の魚 4切れ,
            うどん 4玉,
    - kind: bubble
      text: 野菜は帰りに買ってくる
      side: right
    - kind: chip
      text: 👍 これで
      on: true
    - kind: chip
      text: 入れ替えたい
    - kind: input
      text: メッセージ
~~~
---
**👆 献立と買い物の分担（会話）**

動くところ: タブで切り替える・印を付ける・カードを1行にしまう・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🍳 今週のごはん（家族）
    blocks[4]:
      - type: bubbles
        items[1]{who,text}:
          🧑‍🍳 みお,今週の夜ごはん、これでどう？
      - type: screen
        title: 🗓 夜ごはん
        close: fold
        blocks[1]:
          - type: table
            headers[5]: 月,火,水,木,金
            rows[1]:
              - [5]: カレー,焼き魚,うどん,残りカレー,鍋
      - type: screen
        title: 🛒 買い物の分担
        note: 買ったら印をつける
        close: true
        blocks[1]:
          - type: tabs
            look: segments
            tabs[2]:
              - label: はると
                blocks[1]:
                  - type: checklist
                    title: 八百屋
                    items[4]{text,checked,note}:
                      にんじん 3本,true,
                      たまねぎ 2個,true,
                      じゃがいも 4個,,
                      白菜 半分,,金曜の鍋
              - label: みお
                blocks[1]:
                  - type: checklist
                    title: 魚と麺
                    items[3]{text,checked,note}:
                      白身の魚 4切れ,,火曜
                      うどん 4玉,,水曜
                      カレールウ 1箱,true,
      - type: bubbles
        items[2]{who,text,side}:
          わたし,野菜は帰りに買ってくる,right
          🧑‍🍳 みお,助かる。魚は火曜に買うね,
~~~
---
**💬 旅行の持ち物（会話）**

2泊の旅で、だれが何をいくつ持つかを − と ＋ で数える

~~~toon
ui-mock:
  title: 旅行の持ち物（会話）
  chrome: phone
  window_title: 🧳 みさき旅行
  parts[4]:
    - kind: bubble
      text: 2泊の持ち物、数を合わせよう
    - kind: card
      title: 🎒 1人分の持ち物
      close: true
      parts[6]:
        - kind: quantity
          text: 着替え
          value: 2
          note: 1日1組
        - kind: quantity
          text: タオル
          value: 1
          note: 宿にもある
        - kind: quantity
          text: 充電器
          value: 1
        - kind: toggle
          text: ☔ 雨の日の物も足す
          on: true
        - kind: chip
          text: 決定
          on: true
        - kind: chip
          text: あとで
    - kind: bubble
      text: 傘は折りたたみにする
      side: right
    - kind: input
      text: メッセージ
~~~
---
**👆 旅行の持ち物（会話）**

動くところ: 選ぶと数と合計が変わる・スイッチで出し分ける・印を付ける・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🧳 みさき旅行（4人）
    blocks[3]:
      - type: bubbles
        items[1]{who,text}:
          🧢 そうた,2泊の持ち物、数を合わせよう
      - type: screen
        title: 🎒 1人分の持ち物
        note: 送信も保存もしません
        close: true
        blocks[2]:
          - type: tally
            label: かばんに入れる数
            unit: 個
            items[5]{icon,text,note,value,most,count}:
              👕,着替え,1日1組,1,4,2
              🧦,くつ下,,1,4,2
              🧺,タオル,宿にもある,1,3,1
              🔌,充電器,,1,2,1
              📖,文庫本,電車で読む,1,3,
          - type: switch
            label: ☔ 雨の日の物も足す
            on: true
            blocks[1]:
              - type: checklist
                title: 雨の日
                items[3]{text,checked}:
                  折りたたみ傘,true
                  ぬれた物を入れる袋,
                  替えのくつ下,
            off[1]:
              - type: text
                text: 晴れの予定のまま
                muted: true
      - type: bubbles
        items[2]{who,text,side}:
          わたし,傘は折りたたみにする,right
          🧢 そうた,了解。袋はぼくが人数分持つ,
~~~
---
**💬 家事の当番（会話）**

今週の当番表を会話の中で見て、1日替わってほしいと頼む

~~~toon
ui-mock:
  title: 家事の当番（会話）
  chrome: phone
  window_title: 🧹 ひだまり荘
  parts[7]:
    - kind: bubble
      text: 今週の当番表を貼るね
    - kind: card
      title: 🗓 今週の当番
      close: true
      parts[1]:
        - kind: cells
          look: grid
          header: true
          rows[4]:
            - [4]: "",月,水,金
            - [4]: ごみ出し,あおい,りく,ゆず
            - [4]: ふろ掃除,りく,ゆず,あおい
            - [4]: 夕食の皿,ゆず,あおい,りく
          chosen[1]: r3c3
          tones[1]{cell,tone}:
            r3c3,warning
    - kind: bubble
      text: 水曜のふろ掃除、金曜と替わってほしい
      side: right
    - kind: chip
      text: いいよ
      on: true
    - kind: chip
      text: 別の日なら
    - kind: toast
      icon: 🔁
      tone: success
      text: 水曜 ⇄ 金曜を入れ替えました
    - kind: input
      text: メッセージ
~~~
---
**👆 家事の当番（会話）**

動くところ: スイッチで出し分ける・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🧹 ひだまり荘の3人
    blocks[4]:
      - type: bubbles
        items[2]{who,text,side}:
          🌻 あおい,今週の当番表を貼るね,
          わたし,水曜のふろ掃除、金曜と替わってほしい,right
      - type: screen
        title: 🗓 今週の当番
        close: true
        blocks[1]:
          - type: switch
            label: 🔁 水曜と金曜のふろ掃除を入れ替える
            on: true
            blocks[1]:
              - type: table
                caption: 入れ替えたあと
                headers[4]: 当番,月,水,金
                rows[3]:
                  - [4]: 🗑 ごみ出し,あおい,りく,ゆず
                  - [4]: 🛁 ふろ掃除,りく,あおい,ゆず
                  - [4]: 🍽 夕食の皿,ゆず,あおい,りく
            off[1]:
              - type: table
                caption: もとの表
                headers[4]: 当番,月,水,金
                rows[3]:
                  - [4]: 🗑 ごみ出し,あおい,りく,ゆず
                  - [4]: 🛁 ふろ掃除,りく,ゆず,あおい
                  - [4]: 🍽 夕食の皿,ゆず,あおい,りく
      - type: notice
        tone: info
        title: 🔁 入れ替え
        text: 水曜はあおい、金曜はゆずがふろ掃除です。
      - type: bubbles
        items[1]{who,text}:
          🌻 あおい,いいよ。金曜はよろしくね
~~~
---
**💬 お花見の出欠（会話）**

出欠を集める。人数が分かり、答えで名前をしぼれる

~~~toon
ui-mock:
  title: お花見の出欠（会話）
  chrome: phone
  window_title: 🌸 つつじ公園の会
  parts[5]:
    - kind: bubble
      text: 4月3日（土）11時、来られる？
    - kind: card
      title: 🙋 出欠
      close: true
      parts[6]:
        - kind: text
          text: 4月3日（土）11時・広場の時計の下
          look: muted
        - kind: stats
          items[3]{label,value}:
            行く,"5"
            行けない,"2"
            まだ,"3"
        - kind: rows
          items[3]{text,icon,note}:
            なぎさ,な,行く
            こうた,こ,行けない
            ひより,ひ,まだ
        - kind: chip
          text: 行く
          on: true
        - kind: chip
          text: 行けない
        - kind: chip
          text: まだ分からない
    - kind: bubble
      text: 行きます。敷物を持っていくね
      side: right
    - kind: toast
      icon: ✓
      tone: success
      text: 「行く」で答えました
    - kind: input
      text: メッセージ
~~~
---
**👆 お花見の出欠（会話）**

動くところ: 札で絞り込む・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🌸 つつじ公園の会（10人）
    blocks[3]:
      - type: bubbles
        items[1]{who,text}:
          🍡 なぎさ,4月3日（土）11時、来られる？
      - type: screen
        title: 🙋 出欠
        note: 4月3日（土）11時・広場の時計の下
        close: true
        blocks[2]:
          - type: stats
            items[3]:
              - [2]: 行く,5
              - [2]: 行けない,2
              - [2]: まだ,3
          - type: filter
            label: 答えで見る
            one: true
            tags[3]: ⭕ 行く,❌ 行けない,❓ まだ
            items[10]{icon,text,note,tags}:
              な,なぎさ,おにぎり,⭕ 行く
              そ,そら,飲み物,⭕ 行く
              み,みなと,,⭕ 行く
              ち,ちはる,紙の皿,⭕ 行く
              わ,わたし,敷物,⭕ 行く
              こ,こうた,用事,❌ 行けない
              あ,あかり,,❌ 行けない
              ひ,ひより,,❓ まだ
              れ,れん,,❓ まだ
              ゆ,ゆうき,,❓ まだ
      - type: bubbles
        items[2]{who,text,side}:
          わたし,行きます。敷物を持っていくね,right
          🍡 なぎさ,ありがとう！まだの3人には木曜にもう一度聞くね,
~~~
---
**💬 合宿費の集金（会話）**

合宿費が明細のカードで出て、受け取った人に印が付く

~~~toon
ui-mock:
  title: 合宿費の集金（会話）
  chrome: phone
  window_title: 🎺 吹奏楽サークル 会計
  parts[6]:
    - kind: bubble
      text: 夏合宿の集金です。1人分はこちら
    - kind: card
      title: 💰 夏合宿の集金
      close: true
      parts[4]:
        - kind: pairs
          items[4]{label,value,look}:
            宿 1泊,"4,800円",
            バス,"1,500円",
            練習室,700円,
            1人分,"7,000円",total
        - kind: cells
          rows[2]:
            - [4]: つむぎ,いつき,さくら,だいち
            - [4]: ほのか,かえで,しゅん,わたし
          chosen[5]: つむぎ,いつき,さくら,だいち,ほのか
        - kind: progress
          text: 集まった人数 5 / 8
          value: 63
        - kind: text
          text: しめきり 7月10日（金）
          look: muted
    - kind: bubble
      text: 金曜の練習で渡します
      side: right
    - kind: chip
      text: 渡した
    - kind: chip
      text: 金曜に渡す
      on: true
    - kind: input
      text: メッセージ
~~~
---
**👆 合宿費の集金（会話）**

動くところ: 選ぶと数と合計が変わる・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🎺 吹奏楽サークルの会計
    blocks[3]:
      - type: bubbles
        items[1]{who,text}:
          🧾 会計のつむぎ,夏合宿の集金です。1人分はこちら
      - type: screen
        title: 💰 夏合宿の集金
        note: しめきり 7月10日（金）・手渡し
        close: true
        blocks[2]:
          - type: kv
            rows[4]:
              - [2]: 宿 1泊,"4,800円"
              - [2]: バス,"1,500円"
              - [2]: 練習室,700円
              - [2]: 1人分,"7,000円"
          - type: tally
            label: 受け取った人を押す
            look: cells
            columns: 4
            unit: 円
            note: 押すと人数と合計が変わります。記録は残りません
            items[8]{text,value,count}:
              つむぎ,7000,1
              いつき,7000,1
              さくら,7000,1
              だいち,7000,1
              ほのか,7000,1
              かえで,7000,
              しゅん,7000,
              わたし,7000,
      - type: bubbles
        items[2]{who,text,side}:
          わたし,金曜の練習で渡します,right
          🧾 会計のつむぎ,了解です。おつりのないようにお願いします,
~~~
---
**💬 プレゼント選びの投票（会話）**

お別れの贈り物を投票で決める。票が棒で分かり、予算で候補をしぼる

~~~toon
ui-mock:
  title: プレゼント選びの投票（会話）
  chrome: phone
  window_title: 🎁 先生へのお礼
  parts[7]:
    - kind: bubble
      text: 候補は3つ。どれがいい？
    - kind: card
      title: 🗳 いまの票
      close: true
      parts[3]:
        - kind: bars
          items[3]{label,value,note,tone}:
            💐 花束,50,6票,accent
            📔 寄せ書きの本,33,4票,neutral
            🖋 名入れのペン,17,2票,neutral
        - kind: radio
          items[3]: 花束,寄せ書きの本,名入れのペン
          selected: 2
        - kind: text
          text: 12人中 12人が投票
          look: muted
    - kind: card
      title: 🔎 候補を予算で見る
      close: true
      parts[3]:
        - kind: tabs
          look: segments
          items[2]: "3,000円まで","6,000円まで"
          selected: 2
        - kind: rows
          items[4]{text,icon,note}:
            花束 小,💐,"2,500円"
            寄せ書きの本,📔,"1,800円"
            名入れのペン,🖋,"4,200円"
            花束 小＋寄せ書きの本,💐,"4,300円"
        - kind: text
          text: 予算 1人 500円
          look: muted
    - kind: bubble
      text: 本に1票。花は小さいのを添えたい
      side: right
      reaction: 💡
    - kind: chip
      text: 花束＋本にする
      on: true
    - kind: chip
      text: もう一度投票
    - kind: input
      text: メッセージ
~~~
---
**👆 プレゼント選びの投票（会話）**

動くところ: 札で絞り込む・カードを1行にしまう・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🎁 先生へのお礼（12人）
    blocks[4]:
      - type: bubbles
        items[1]{who,text}:
          🎀 まひろ,候補は3つ。どれがいい？
      - type: screen
        title: 🗳 いまの票
        note: 12人中 12人が投票
        close: fold
        blocks[3]:
          - type: progress
            label: 💐 花束
            value: 6
            maximum: 12
          - type: progress
            label: 📔 寄せ書きの本
            value: 4
            maximum: 12
          - type: progress
            label: 🖋 名入れのペン
            value: 2
            maximum: 12
      - type: screen
        title: 🔎 候補を予算で見る
        close: true
        blocks[1]:
          - type: filter
            label: 集める額（12人分）
            one: true
            tags[2]: "3,000円まで","6,000円まで"
            items[4]{icon,text,note,tags}:
              💐,花束 小,"2,500円","3,000円まで|6,000円まで"
              📔,寄せ書きの本,"1,800円","3,000円まで|6,000円まで"
              🖋,名入れのペン,"4,200円","6,000円まで"
              💐,花束 小＋寄せ書きの本,"4,300円","6,000円まで"
      - type: bubbles
        items[2]{who,text,side,reaction}:
          わたし,本に1票。花は小さいのを添えたい,right,💡
          🎀 まひろ,いいね。花束 小＋本で 1人 500円におさまるよ,,
~~~
---
**💬 引っ越しの段取り（会話）**

当日の予定が時系列で、トラックが来る前にすることがチェックリストで届く

~~~toon
ui-mock:
  title: 引っ越しの段取り（会話）
  chrome: phone
  window_title: 📦 あにき
  parts[7]:
    - kind: bubble
      text: 土曜の流れ、こんな感じで
    - kind: card
      title: 🗓 土曜の流れ
      close: true
      parts[1]:
        - kind: timeline
          items[5]{text,time,note,state}:
            箱づめを終える,前の日,台所は最後,done
            トラック到着,"09:00",前の道に止める,now
            積みこみ,"09:30",大きい家具から,todo
            新居で荷おろし,"13:00",,todo
            段ボールをたたむ,"16:00",,todo
    - kind: card
      title: ✅ トラックが来る前に
      close: true
      parts[1]:
        - kind: checklist
          items[5]{text,checked}:
            冷蔵庫の中を空にする,true
            洗濯機の水を抜く,
            かぎを2本そろえる,
            掃除道具を最後の箱に,
            床にしく毛布を出す,
    - kind: bubble
      text: 9時前に行って手伝うよ
      side: right
    - kind: chip
      text: 助かる
      on: true
    - kind: chip
      text: 昼からでいい
    - kind: input
      text: メッセージ
~~~
---
**👆 引っ越しの段取り（会話）**

動くところ: 印を付ける・カードを1行にしまう・✕ でカードを片づける・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 📦 あにきとのトーク
    blocks[4]:
      - type: bubbles
        items[1]{who,text}:
          🚚 あにき,土曜の流れ、こんな感じで
      - type: screen
        title: 🗓 土曜の流れ
        close: fold
        blocks[1]:
          - type: stepper
            look: timeline
            label: 引っ越しの日
            current: 2
            steps[5]{time,label,note}:
              前の日,📦 箱づめを終える,台所は最後
              "09:00",🚚 トラック到着,前の道に止める
              "09:30",🛋 積みこみ,大きい家具から
              "13:00",🏠 新居で荷おろし,部屋の名前を箱に書いておく
              "16:00",♻️ 段ボールをたたむ,
      - type: screen
        title: ✅ トラックが来る前に
        close: true
        blocks[1]:
          - type: checklist
            title: 朝までにやること
            items[5]{text,checked,note}:
              冷蔵庫の中を空にする,true,
              洗濯機の水を抜く,,前の晩
              かぎを2本そろえる,,
              掃除道具を最後の箱に,,
              床にしく毛布を出す,,
      - type: bubbles
        items[2]{who,text,side}:
          わたし,9時前に行って手伝うよ,right
          🚚 あにき,助かる。軍手は2組あるから手ぶらで来て,
~~~
---
**💬 ペットの世話の引き継ぎ（会話）**

留守のあいだの猫の世話を、時刻と場所、朝と夜のチェックつきで引き継ぐ

~~~toon
ui-mock:
  title: ペットの世話の引き継ぎ（会話）
  chrome: phone
  window_title: 🐈 となりのかなでさん
  parts[6]:
    - kind: bubble
      text: 土日、むぎのお世話をお願いします
      side: right
    - kind: card
      title: 🐾 むぎのお世話メモ
      close: true
      parts[4]:
        - kind: text
          text: 土曜の朝〜日曜の夕方
          look: muted
        - kind: tabs
          items[2]: 朝,夕方
          selected: 1
        - kind: rows
          items[3]{text,icon,note}:
            ごはんを皿に入れる,🍚,台所の棚
            水をかえる,💧,2か所
            トイレの砂をすくう,🧹,玄関わき
        - kind: accordion
          items[3]{text,open}:
            🙈 かくれ場所,true
            🔑 かぎ,
            ☎️ こまったとき,
    - kind: bubble
      text: わかりました。かぎは土曜の朝に
    - kind: chip
      text: 📷 写真を送る
      on: true
    - kind: chip
      text: 📞 電話する
    - kind: input
      text: メッセージ
~~~
---
**👆 ペットの世話の引き継ぎ（会話）**

動くところ: タブで切り替える・印を付ける・開け閉めする・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🐈 となりのかなでさん
    blocks[3]:
      - type: bubbles
        items[1]{who,text,side}:
          わたし,土日、むぎのお世話をお願いします,right
      - type: screen
        title: 🐾 むぎのお世話メモ
        note: 土曜の朝〜日曜の夕方
        close: true
        blocks[2]:
          - type: tabs
            tabs[2]:
              - label: 🌅 朝
                blocks[1]:
                  - type: checklist
                    title: 朝にすること
                    items[3]{text,checked,note}:
                      ごはんを皿に入れる,,台所の棚・青い袋
                      水をかえる,,台所と窓ぎわ
                      トイレの砂をすくう,,玄関わき
              - label: 🌆 夕方
                blocks[1]:
                  - type: checklist
                    title: 夕方にすること
                    items[4]{text,checked,note}:
                      ごはんを皿に入れる,,朝と同じ量
                      水をかえる,,
                      おもちゃで少し遊ぶ,,ひもは片づける
                      窓とカーテンを閉める,,
          - type: accordion
            one: true
            items[3]{text,note,open}:
              🙈 かくれ場所,押し入れの上の段か、ソファのうしろにいます。,true
              🔑 かぎ,帰りはポストに入れておいてください。,
              ☎️ こまったとき,いつでも連絡してください。見つからないだけなら夕方に出てきます。,
      - type: bubbles
        items[2]{who,text,side}:
          🌼 かなで,わかりました。かぎは土曜の朝に受け取りますね,
          わたし,ありがとう！写真を送ってくれるとうれしいです,right
~~~
---
**💬 読書会の予定（会話）**

月の表から次の日を決め、それぞれどこまで読んだかを確かめる

~~~toon
ui-mock:
  title: 読書会の予定（会話）
  chrome: window
  window_title: 📚 月曜の読書会 — チャット
  parts[4]:
    - kind: bubble
      text: 次の回、5月はいつにしましょう
    - kind: card
      title: 📅 次の回を決める
      close: true
      parts[4]:
        - kind: columns
          items[2]:
            - title: 2027年5月
              wide: true
              parts[1]:
                - kind: cells
                  header: true
                  rows[6]:
                    - [7]: 日,月,火,水,木,金,土
                    - [7]: "","","","","","",1
                    - [7]: 2,3,4,5,6,7,8
                    - [7]: 9,10,11,12,13,14,15
                    - [7]: 16,17,18,19,20,21,22
                    - [7]: 23,24,25,26,27,28,29
                  chosen[1]: "17"
                  off[3]: "3","4","5"
            - title: 「灯台の手紙」
              parts[2]:
                - kind: pairs
                  items[3]{label,value,look}:
                    範囲,第4〜6章,
                    場所,公民館 2階,
                    時間,"19:00〜20:30",muted
                - kind: rating
                  value: 4
                  text: 前回の本
        - kind: chip
          text: 10日
        - kind: chip
          text: 17日
          on: true
        - kind: chip
          text: 24日
    - kind: bubble
      text: 17日なら行けます
      side: right
    - kind: input
      text: メッセージを書く
      leading: 📎
~~~
---
**👆 読書会の予定（会話）**

動くところ: 選ぶと数と合計が変わる・カードを1行にしまう・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 📚 月曜の読書会（6人）
    blocks[4]:
      - type: bubbles
        items[1]{who,text}:
          🕯 世話役のしおり,次の回、5月はいつにしましょう
      - type: screen
        title: 🗓 5月の候補
        note: 月曜 19:00〜20:30・公民館 2階。3日は休み
        close: fold
        blocks[1]:
          - type: tally
            label: 行ける日を押す
            look: cells
            columns: 4
            unit: 日
            items[4]{text,note,value,count,off}:
              3日,休み,1,,true
              10日,3人,1,,
              17日,5人,1,1,
              24日,4人,1,,
      - type: screen
        title: 📖 「灯台の手紙」どこまで読んだ
        close: true
        blocks[2]:
          - type: table
            headers[3]: 名前,読んだ章,ひとこと
            rows[4]:
              - [3]: しおり,6章まで,手紙の場面がよかった
              - [3]: たくみ,5章まで,
              - [3]: わかな,4章まで,週末に進めます
              - [3]: わたし,5章まで,
          - type: rating
            items[1]{label,value,note}:
              前回の本,4,6人の平均
      - type: bubbles
        items[2]{who,text,side}:
          わたし,17日なら行けます,right
          🕯 世話役のしおり,では 17日に。範囲は第4〜6章です,
~~~
---
**💬 練習メニューの記録（会話）**

今日の練習メニューが届き、項目ごとの分数を数えて、流れを確かめる

~~~toon
ui-mock:
  title: 練習メニューの記録（会話）
  chrome: phone
  theme: dark
  window_title: 🎷 木管パート
  parts[4]:
    - kind: bubble
      text: 今日のメニューです。やった分を記録してね
    - kind: card
      title: 📒 今日の練習
      close: true
      parts[5]:
        - kind: stepper
          items[4]: 音出し,音階,曲A,合わせ
          selected: 3
        - kind: table
          rows[5]:
            - [3]: メニュー,予定,やった
            - [3]: 音出し,10分,10分
            - [3]: 音階,15分,15分
            - [3]: 曲A 前半,20分,10分
            - [3]: 合わせ,15分,—
        - kind: stats
          items[2]{label,value}:
            今日,35分
            今週,3回
        - kind: chip
          text: 記録する
          on: true
        - kind: chip
          text: メモを足す
    - kind: bubble
      text: 曲Aの前半、まだ途中です
      side: right
    - kind: input
      text: メッセージ
~~~
---
**👆 練習メニューの記録（会話）**

動くところ: 選ぶと数と合計が変わる・✕ でカードを片づける・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🎷 木管パートのトーク
    blocks[3]:
      - type: bubbles
        items[1]{who,text}:
          🎼 パートリーダーのりお,今日のメニューです。やった分を記録してね
      - type: screen
        title: 📒 今日の練習
        note: 5分きざみで数えます。記録は残りません
        close: true
        blocks[3]:
          - type: stepper
            label: きょうの流れ
            current: 3
            steps[4]{label,note}:
              音出し,ロングトーン
              音階,変ロ長調
              曲A,前半 1〜48小節
              合わせ,全員で通す
          - type: tally
            label: やった時間（5分で1つ）
            unit: 分
            items[4]{icon,text,note,value,most,count}:
              🌬,音出し,予定 10分,5,6,2
              🎹,音階,予定 15分,5,6,3
              🎵,曲A 前半,予定 20分,5,8,2
              👥,合わせ,予定 15分,5,6,
          - type: stats
            items[2]:
              - [2]: 今週の練習,3回
              - [2]: 次の合奏,土曜
      - type: bubbles
        items[2]{who,text,side}:
          わたし,曲Aの前半、まだ途中です,right
          🎼 パートリーダーのりお,大丈夫。合わせの前に 33小節からもう一度やろう,
~~~
---
**💬 調べものの出典カード（会話）**

質問に答えたあと、読んだ出典がカードで出て、種類でしぼれる

~~~toon
ui-mock:
  title: 調べものの出典カード（会話）
  chrome: phone
  window_title: 🫧 こだま（見本のアシスタント）
  parts[4]:
    - kind: bubble
      text: 米を長く置くとき、どこにしまうのがいい？
      side: right
    - kind: bubble
      text: 冷蔵庫の野菜室が向いています。読んだ先は下の4件です
    - kind: card
      title: 📚 読んだ先 4件
      close: true
      parts[5]:
        - kind: rows
          items[4]{text,icon,note}:
            お米の保存のしかた,①,見本の協会・公式
            野菜室と米びつの比べ,②,台所の手帖・解説
            夏の米の虫よけ,③,くらし相談・解説
            米びつの選び方,④,2019年・古い
        - kind: text
          text: 4件のうち 1〜3 を答えに使い、4 は古いので外しました
          look: muted
        - kind: chip
          text: 公式だけ
          on: true
        - kind: chip
          text: 解説も
        - kind: chip
          text: 古いものも
    - kind: input
      text: 続けて聞く
      leading: ＋
~~~
---
**👆 調べものの出典カード（会話）**

動くところ: 札で絞り込む・開け閉めする・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🫧 こだまとの会話
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          ,米を長く置くとき、どこにしまうのがいい？,right
          🫧 こだま,冷蔵庫の野菜室が向いています。読んだ先を並べます,
      - type: screen
        title: 📚 読んだ先 4件
        close: true
        blocks[2]:
          - type: filter
            label: どれを見る？
            tags[3]: 🏛 公式,📖 解説,🕰 古い
            items[4]{icon,text,tags}:
              🏛,お米の保存のしかた（見本の協会）,🏛 公式
              📖,野菜室と米びつの比べ（台所の手帖）,📖 解説
              📖,夏の米の虫よけ（くらし相談）,📖 解説
              🕰,米びつの選び方（2019年）,📖 解説|🕰 古い
          - type: accordion
            one: true
            items[2]{text,note}:
              答えに使ったところ,1 の「15度より低い所」と 2 の「野菜室なら2か月」を使いました
              外したところ,4 は道具が今と違うので答えに入れていません
      - type: bubbles
        items[2]{who,text,side}:
          ,公式の1件だけで足りそう。ありがとう,right
          🫧 こだま,では 1 を控えておきます。カードは ✕ でしまえます,
~~~
---
**💬 比較表のカード（会話）**

3つの候補が表のカードで並び、返事の札で1つ選ぶ

~~~toon
ui-mock:
  title: 比較表のカード（会話）
  chrome: window
  window_title: 🫧 こだま ／ 机のあかり選び
  parts[4]:
    - kind: bubble
      text: 机のあかり、3つの候補を比べて
      side: right
    - kind: bubble
      text: 明るさ・値段・置きやすさで並べました。太い枠がおすすめです
    - kind: card
      title: ⚖️ 机のあかり 3つ
      close: true
      parts[4]:
        - kind: cells
          look: grid
          header: true
          rows[4]:
            - [4]: "",ほたる,つきよ,ひなた
            - [4]: 明るさ,ふつう,明るい,とても明るい
            - [4]: 値段,"2,980円","4,480円","7,800円"
            - [4]: 台の幅,12cm,16cm,24cm
          chosen[1]: つきよ
          tones[2]{cell,tone}:
            "2,980円",success
            24cm,warning
        - kind: rating
          value: 4
          text: つきよ：机の幅 100cm に合う
        - kind: chip
          text: ほたる
        - kind: chip
          text: つきよにする
          on: true
    - kind: input
      text: ほかの条件を足す
~~~
---
**👆 比較表のカード（会話）**

動くところ: タブで切り替える・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 🫧 こだまとの会話
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          ,机のあかり、3つの候補を比べて,right
          🫧 こだま,3つを並べました。見出しを押すと1つずつ詳しく見られます,
      - type: screen
        title: ⚖️ 机のあかり 3つ
        close: true
        blocks[2]:
          - type: table
            caption: 名前も値段も架空の見本
            headers[4]: "",ほたる,つきよ,ひなた
            rows[3]:
              - [4]: 明るさ,ふつう,明るい,とても明るい
              - [4]: 値段,"2,980円","4,480円","7,800円"
              - [4]: 台の幅,12cm,16cm,24cm
          - type: tabs
            look: segments
            tabs[3]:
              - label: 💡 ほたる
                blocks[1]:
                  - type: rating
                    items[2]{label,value,note}:
                      明るさ,3,読書には少し足りない
                      置きやすさ,5,いちばん小さい
              - label: 🌙 つきよ
                blocks[1]:
                  - type: rating
                    items[2]{label,value,note}:
                      明るさ,4,手元まで届く
                      置きやすさ,4,机の幅 100cm に合う
              - label: ☀️ ひなた
                blocks[1]:
                  - type: rating
                    items[2]{label,value,note}:
                      明るさ,5,細かい作業向き
                      置きやすさ,2.5,台が大きい
      - type: bubbles
        items[2]{who,text,side}:
          ,つきよにする,right
          🫧 こだま,つきよで覚えておきます。表はもう要らなければ ✕ を押してください,
~~~
---
**💬 手順のチェックリスト（会話）**

答えがチェックリストのカードになり、進めながら印を付ける

~~~toon
ui-mock:
  title: 手順のチェックリスト（会話）
  chrome: phone
  theme: dark
  window_title: 🫧 こだま
  parts[6]:
    - kind: bubble
      text: 自転車の後ろのタイヤに空気を入れたい
      side: right
    - kind: bubble
      text: 5つの手順にしました。済んだら印を付けてください
    - kind: card
      title: 🚲 空気を入れる
      close: true
      parts[2]:
        - kind: checklist
          items[5]{text,checked}:
            口のふたを外す,true
            ポンプの口をまっすぐ差す,true
            レバーを倒して固定する,false
            横の数字まで入れる,false
            ふたを戻す,false
        - kind: progress
          text: 2 ／ 5 まで済み
          value: 40
    - kind: chip
      text: 次の手順は？
    - kind: chip
      text: うまく入らない
    - kind: input
      text: 困ったことを書く
~~~
---
**👆 手順のチェックリスト（会話）**

動くところ: 印を付ける・開け閉めする・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🫧 こだまとの会話
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          ,自転車の後ろのタイヤに空気を入れたい,right
          🫧 こだま,5つの手順にしました。済んだら印を付けてください,
      - type: screen
        title: 🚲 空気を入れる
        close: true
        blocks[2]:
          - type: checklist
            title: 手順
            items[5]{text,checked,note}:
              口のふたを外す,true,なくさないようポケットへ
              ポンプの口をまっすぐ差す,true,
              レバーを倒して固定する,,シューと鳴ったら差し直す
              横の数字まで入れる,,タイヤの横に書いてある数字
              ふたを戻す,,
          - type: accordion
            items[1]{text,note}:
              🔧 うまく入らないとき,口の形が合っていないことがあります。ポンプの口を裏返すと別の形になります
      - type: bubbles
        items[2]{who,text,side,reaction}:
          ,全部できた！,right,
          🫧 こだま,おつかれさまでした。手順のカードは ✕ でしまえます,,👍
~~~
---
**💬 下書きの確認（会話）**

下書きが2つの調子でカードに出て、送る前にどちらの言い回しにするかを決める

~~~toon
ui-mock:
  title: 下書きの確認（会話）
  chrome: browser
  window_title: kodama.example ／ 下書き
  parts[4]:
    - kind: bubble
      text: 町内会の掃除、来週に延ばすお知らせを書いて
      side: right
    - kind: bubble
      text: 下書きです。まだどこにも送っていません
    - kind: card
      title: ✍️ お知らせの下書き
      close: true
      parts[5]:
        - kind: tabs
          look: segments
          items[3]: ていねい,短く,やわらかく
          selected: 2
        - kind: card
          title: 掃除の日を変えます
          text: 12日（土）の掃除は雨の予報のため 19日（土）9時に変えます。集まる所は同じ公園です。
          note: 62字 ・ 宛先 町内会の皆さん
          tone: info
        - kind: pairs
          items[2]{label,value,look}:
            前の日,12日（土）,strike
            新しい日,19日（土）9時,total
        - kind: chip
          text: これでよい
          on: true
        - kind: chip
          text: 書き直す
    - kind: input
      text: 直したいところを書く
~~~
---
**👆 下書きの確認（会話）**

動くところ: タブで切り替える・印を付ける・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: 🫧 こだまとの会話
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          ,町内会の掃除、来週に延ばすお知らせを書いて,right
          🫧 こだま,3つの調子で書きました。まだどこにも送っていません,
      - type: screen
        title: ✍️ お知らせの下書き
        note: 送るのはあなたです。ここでは選ぶだけ
        close: true
        blocks[3]:
          - type: tabs
            look: segments
            tabs[3]:
              - label: ていねい
                blocks[2]:
                  - type: text
                    text: 12日（土）の清掃は、雨の予報のため 19日（土）9時に変更いたします。
                  - type: text
                    text: 清掃日の変更について ・ 71字
                    muted: true
              - label: 短く
                blocks[2]:
                  - type: text
                    text: 12日（土）の掃除は雨の予報のため 19日（土）9時に変えます。集まる所は同じ公園です。
                  - type: text
                    text: 掃除の日を変えます ・ 62字
                    muted: true
              - label: やわらかく
                blocks[2]:
                  - type: text
                    text: 12日は雨になりそうなので、掃除は 19日（土）の9時からにしませんか。いつもの公園で待っています。
                  - type: text
                    text: 掃除は来週にしましょう ・ 66字
                    muted: true
          - type: revision
            old: 12日（土）
            new: 19日（土）9時
          - type: checklist
            title: 送る前に
            items[3]{text,checked}:
              日と時刻が合っている,true
              集まる所が書いてある,true
              宛先を自分で確かめた,
      - type: bubbles
        items[2]{who,text,side}:
          ,短いのにする。自分で貼るね,right
          🫧 こだま,わかりました。下書きは ✕ でしまえます,
~~~
---
**💬 計画の候補（会話）**

空いた午後の過ごし方が2案でカードに出て、切り替えて見比べ、1つ選ぶ

~~~toon
ui-mock:
  title: 計画の候補（会話）
  chrome: phone
  window_title: 🫧 こだま
  parts[4]:
    - kind: bubble
      text: 土曜の午後、3時間で部屋を片づけたい
      side: right
    - kind: bubble
      text: 2つの案を作りました
    - kind: card
      title: 🗓 片づけの案
      close: true
      parts[4]:
        - kind: tabs
          items[2]: 案A 一気に,案B 休みながら
          selected: 2
        - kind: timeline
          items[4]{time,text,note,state}:
            "13:00",机の上,45分,now
            "13:45",休む,15分,todo
            "14:00",本だな,60分,todo
            "15:00",床と掃除機,60分,todo
        - kind: bars
          items[3]{label,from,value,note,tone}:
            机,0,25,45分,accent
            本だな,33,33,60分,info
            床,66,34,60分,success
        - kind: chip
          text: 案Bで始める
          on: true
    - kind: input
      text: 時間を変える
~~~
---
**👆 計画の候補（会話）**

動くところ: タブで切り替える・✕ でカードを片づける・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🫧 こだまとの会話
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          ,土曜の午後、3時間で部屋を片づけたい,right
          🫧 こだま,2つの案を作りました。見出しで見くらべてください,
      - type: screen
        title: 🗓 片づけの案
        close: true
        blocks[1]:
          - type: tabs
            tabs[2]:
              - label: 案A 一気に
                blocks[2]:
                  - type: stepper
                    look: timeline
                    label: 休みなしで 2時間40分
                    steps[3]{time,label,note}:
                      "13:00",🗄 本だな,60分・重い物から
                      "14:00",🖥 机の上,40分
                      "14:40",🧹 床と掃除機,60分
                  - type: kv
                    rows[2]:
                      - [2]: 終わり,"15:40"
                      - [2]: 向く人,勢いで進めたいとき
              - label: 案B 休みながら
                blocks[2]:
                  - type: stepper
                    look: timeline
                    label: 休みを入れて 3時間
                    steps[4]{time,label,note}:
                      "13:00",🖥 机の上,45分・軽い所から
                      "13:45",🍵 休む,15分
                      "14:00",🗄 本だな,60分
                      "15:00",🧹 床と掃除機,60分
                  - type: kv
                    rows[2]:
                      - [2]: 終わり,"16:00"
                      - [2]: 向く人,疲れやすいとき
      - type: bubbles
        items[2]{who,text,side}:
          ,案Bで始める,right
          🫧 こだま,13時に机の上からですね。45分たったら声をかけます,
~~~
---
**💬 画像の候補から選ぶ（会話）**

絵の候補が4つカードに出て、残すものを選ぶ

~~~toon
ui-mock:
  title: 画像の候補から選ぶ（会話）
  chrome: phone
  window_title: 🫧 こだま
  parts[4]:
    - kind: bubble
      text: 読書会のちらしに使う絵がほしい
      side: right
    - kind: bubble
      text: 4枚かきました。使うものを選んでください
    - kind: card
      title: 🖼 絵の候補
      close: true
      parts[3]:
        - kind: gallery
          columns: 2
          items[4]{title,note,art,tone}:
            1 本の山,暖かい色,📚,
            2 窓ぎわ,静かな色,🪟,accent
            3 湯のみ,和ふう,🍵,
            4 ふくろう,夜の色,🦉,
        - kind: chip
          text: 2 を使う
          on: true
        - kind: chip
          text: もう4枚
    - kind: input
      text: 色や向きを伝える
      leading: 🖼
~~~
---
**👆 画像の候補から選ぶ（会話）**

動くところ: 選ぶと数と合計が変わる・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🫧 こだまとの会話
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          ,読書会のちらしに使う絵がほしい,right
          🫧 こだま,4枚かきました。使うものを押してください。何枚でも選べます,
      - type: screen
        title: 🖼 絵の候補
        close: true
        blocks[2]:
          - type: tally
            label: 使う絵
            unit: 枚
            look: cells
            columns: 2
            note: 押すと選べます。絵は見本で、作られも保存されもしません
            items[4]{icon,text,note,value,count}:
              📚,1 本の山,暖かい色,1,
              🪟,2 窓ぎわ,静かな色,1,1
              🍵,3 湯のみ,和ふう,1,
              🦉,4 ふくろう,夜の色,1,
          - type: kv
            rows[2]:
              - [2]: 大きさ,たて長・A4 の上半分
              - [2]: かき方,やわらかい線の絵
      - type: bubbles
        items[2]{who,text,side}:
          ,2 を使う。文字を入れる所を空けて,right
          🫧 こだま,上の3分の1を空けてかき直します,
~~~
---
**💬 ファイルの変更の確認（会話）**

ファイルへ入れたい変更が一覧で出て、1つずつ開き、受け入れるものに印を付ける

~~~toon
ui-mock:
  title: ファイルの変更の確認（会話）
  chrome: window
  theme: dark
  window_title: 🫧 こだま ／ 献立メモの整理
  parts[4]:
    - kind: bubble
      text: 献立メモの表記をそろえて
      side: right
    - kind: bubble
      text: 3つのファイルを直したいです。まだ何も書き換えていません
    - kind: card
      title: 📝 変更の確認
      close: true
      parts[4]:
        - kind: pairs
          items[4]{label,value,look}:
            献立-1月.txt,＋4 －4,
            献立-2月.txt,＋2 －2,
            買い物.txt,＋1 －0,
            合わせて 3ファイル,＋7 －6,total
        - kind: canvas
          lines[4]:
            - "  3  月曜  カレー"
            - "- 4  火よう 焼き魚"
            - "+ 4  火曜  焼き魚"
            - "  5  水曜  うどん"
          text: 献立-1月.txt の 4行目
        - kind: checklist
          items[3]{text,checked}:
            献立-1月.txt,true
            献立-2月.txt,true
            買い物.txt,false
        - kind: buttons
          items[2]{label,tone,mark}:
            やめる,neutral,
            2つを書き換える,accent,cursor
    - kind: input
      text: 直し方を伝える
~~~
---
**👆 ファイルの変更の確認（会話）**

動くところ: 印を付ける・開け閉めする・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 🫧 こだまとの会話
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          ,献立メモの表記をそろえて,right
          🫧 こだま,3つのファイルを直したいです。まだ何も書き換えていません,
      - type: screen
        title: 📝 変更の確認
        note: 3ファイル ・ ＋7 －6
        close: true
        blocks[3]:
          - type: accordion
            one: true
            items[3]:
              - text: 献立-1月.txt
                note: ＋4 －4
                open: true
                blocks[2]:
                  - type: revision
                    old: 火よう 焼き魚
                    new: 火曜 焼き魚
                  - type: output
                    text: "  3  月曜  カレー\n- 4  火よう 焼き魚\n+ 4  火曜  焼き魚\n  5  水曜  うどん"
              - text: 献立-2月.txt
                note: ＋2 －2
                blocks[1]:
                  - type: revision
                    old: 土よう 鍋
                    new: 土曜 鍋
              - text: 買い物.txt
                note: ＋1 －0
                blocks[1]:
                  - type: output
                    text: "+ 9  しょうが 1かけ"
          - type: checklist
            title: 書き換えてよいファイル
            items[3]{text,checked,note}:
              献立-1月.txt,true,表記だけ
              献立-2月.txt,true,表記だけ
              買い物.txt,,行が増える
          - type: notice
            tone: info
            title: まだ書き換えていません
            text: 印を付けたものだけを、返事のあとで書き換えます。
      - type: bubbles
        items[2]{who,text,side}:
          ,献立の2つだけお願い。買い物はそのまま,right
          🫧 こだま,2つを書き換えました。買い物.txt には触れていません,
~~~
---
**💬 実行の許可（会話）**

コマンドを動かす前に、何を動かし何に触るかを見せ、カードの中のスイッチで許す

~~~toon
ui-mock:
  title: 実行の許可（会話）
  chrome: window
  window_title: 🫧 こだま ／ 写真フォルダ
  parts[4]:
    - kind: bubble
      text: 写真の名前を撮った日にそろえて
      side: right
    - kind: bubble
      text: 次の命令を動かしてよいですか？
    - kind: card
      title: 🔐 実行の許可
      close: true
      parts[5]:
        - kind: canvas
          lines[2]:
            - "$ narabe --by-date ./写真/2026-夏"
            - "  214枚の名前を変える（中身は変えない）"
          tone: warning
        - kind: pairs
          items[3]{label,value}:
            触れる所,写真/2026-夏 だけ
            元に戻す,できる（控えを残す）
            外への送信,なし
        - kind: radio
          items[3]: 今回だけ許す,この会話の間は許す,許さない
          selected: 1
        - kind: toggle
          text: 先に5枚だけ試す
          on: true
        - kind: buttons
          items[2]{label,tone,mark}:
            許さない,neutral,
            許す,warning,cursor
    - kind: input
      text: 条件を伝える
~~~
---
**👆 実行の許可（会話）**

動くところ: スイッチで出し分ける・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: window
    title: 🫧 こだまとの会話
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          ,写真の名前を撮った日にそろえて,right
          🫧 こだま,命令を1つ動かしたいです。中身を見て、よければ許してください,
      - type: screen
        title: 🔐 実行の許可
        close: true
        blocks[3]:
          - type: output
            text: "$ narabe --by-date ./写真/2026-夏\n  214枚の名前を変える（中身は変えない）"
          - type: kv
            rows[3]:
              - [2]: 触れる所,写真/2026-夏 だけ
              - [2]: 元に戻す,できる（控えを残す）
              - [2]: 外への送信,なし
          - type: switch
            label: 🔓 今回だけ許す
            on: false
            blocks[2]:
              - type: notice
                tone: info
                title: 許しました（見本）
                text: この画面は見本なので、実際には何も動きません。
              - type: progress
                label: 名前を変えた枚数
                value: 5
                maximum: 214
            off[1]:
              - type: notice
                tone: warn
                title: 待っています
                text: 許すまで何も動かしません。✕ でしまうと「許さない」と同じです。
      - type: bubbles
        items[2]{who,text,side}:
          ,先に5枚だけ試して,right
          🫧 こだま,5枚で試しました。名前は 2026-08-03-001 の形になります,
~~~
---
**💬 進み具合のカード（会話）**

長い作業のあいだ、今どの手順か、あとどれだけかを1枚のカードが示す

~~~toon
ui-mock:
  title: 進み具合のカード（会話）
  chrome: phone
  theme: dark
  window_title: 🫧 こだま
  parts[4]:
    - kind: bubble
      text: 去年の家計メモ12か月分を表にまとめて
      side: right
    - kind: bubble
      text: 始めました。途中のようすはこのカードで見られます
    - kind: card
      title: ⏳ 進み具合
      close: true
      parts[4]:
        - kind: timeline
          items[4]{text,time,note,state}:
            メモを読む,"10:02",12か月分,done
            費目に分ける,"10:03",食費・光熱・ほか,done
            月ごとに足す,"10:05",7月まで済み,now
            表にする,,,todo
        - kind: progress
          text: 7 ／ 12 か月
          value: 58
        - kind: chip
          text: 動いています
          tone: info
        - kind: chip
          text: ⏸ 止める
    - kind: input
      text: 待つ間に別のことを聞く
~~~
---
**👆 進み具合のカード（会話）**

動くところ: 開け閉めする・✕ でカードを片づける・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🫧 こだまとの会話
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          ,去年の家計メモ12か月分を表にまとめて,right
          🫧 こだま,始めました。途中のようすはこのカードで見られます,
      - type: screen
        title: ⏳ 進み具合
        note: 数字は見本で、止まったままです
        close: true
        blocks[3]:
          - type: stepper
            look: timeline
            label: 家計メモのまとめ
            current: 3
            steps[4]{time,label,note}:
              "10:02",📖 メモを読む,12か月分
              "10:03",🗂 費目に分ける,食費・光熱・ほか
              "10:05",➕ 月ごとに足す,7月まで済み
              "",📊 表にする,
          - type: progress
            shape: ticks
            label: 済んだ月
            value: 7
            maximum: 12
          - type: accordion
            items[1]{text,note}:
              🔎 途中で気づいたこと,3月のメモに日付のない行が2つあります。その月の合計に入れておきます
      - type: bubbles
        items[2]{who,text,side}:
          ,日付のない行はそれでいいよ,right
          🫧 こだま,わかりました。あと5か月分です,
~~~
---
**💬 まとめのカード（会話）**

長い会話の終わりに、数字・決めたこと・残ったことが1枚にまとまる

~~~toon
ui-mock:
  title: まとめのカード（会話）
  chrome: browser
  window_title: kodama.example ／ 引っ越しの相談
  parts[4]:
    - kind: bubble
      text: ここまでの話をまとめて
      side: right
    - kind: bubble
      text: 決めたこと4つと、まだのこと2つです
    - kind: card
      title: 🧾 引っ越しの相談のまとめ
      close: true
      parts[5]:
        - kind: stats
          items[3]{label,value}:
            決めたこと,4つ
            まだのこと,2つ
            話した時間,38分
        - kind: pairs
          items[4]{label,value}:
            引っ越しの日,3月の第2土曜
            箱の数,30箱ほど
            先に運ぶ物,本と冬服
            手伝い,家族2人
        - kind: accordion
          items[2]{text,open}:
            まだ決めていないこと（2）,true
            話の流れ,false
        - kind: chip
          text: 📋 写す
        - kind: chip
          text: やることにする
          on: true
    - kind: input
      text: 足りないところを伝える
~~~
---
**👆 まとめのカード（会話）**

動くところ: 印を付ける・開け閉めする・✕ でカードを片づける・手順が分かる

~~~toon
blocks[1]:
  - type: screen
    chrome: browser
    title: 🫧 こだまとの会話
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          ,ここまでの話をまとめて,right
          🫧 こだま,決めたこと4つと、まだのこと2つです,
      - type: screen
        title: 🧾 引っ越しの相談のまとめ
        close: true
        blocks[3]:
          - type: stats
            items[3]:
              - [2]: 決めたこと,4
              - [2]: まだのこと,2
              - [2]: 話した時間,38分
          - type: kv
            rows[4]:
              - [2]: 引っ越しの日,3月の第2土曜
              - [2]: 箱の数,30箱ほど
              - [2]: 先に運ぶ物,本と冬服
              - [2]: 手伝い,家族2人
          - type: accordion
            items[2]:
              - text: ❓ まだ決めていないこと
                note: 2つ
                open: true
                blocks[1]:
                  - type: checklist
                    items[2]{text,checked,note}:
                      車を借りるか頼むか,,来週までに
                      古い本だなをどうするか,,ゆずる先を探す
              - text: 🧵 話の流れ
                note: 3つの山
                blocks[1]:
                  - type: stepper
                    look: timeline
                    steps[3]{time,label,note}:
                      はじめ,日を決めた,土曜がよいとのこと
                      中ごろ,荷物を数えた,部屋ごとに箱を見積もった
                      おわり,順番を決めた,重い物を先に
      - type: bubbles
        items[2]{who,text,side}:
          ,車は頼むことにする,right
          🫧 こだま,では「まだのこと」は1つになります。まとめは ✕ でしまえます,
~~~
---
**💬 次にすることの提案（会話）**

作業が済むと、次にできることが手間の大きさごとにカードで並ぶ

~~~toon
ui-mock:
  title: 次にすることの提案（会話）
  chrome: phone
  window_title: 🫧 こだま
  parts[6]:
    - kind: bubble
      text: 旅行の持ち物の表ができました
      reaction: 👍
    - kind: bubble
      text: ありがとう。次は何をするといい？
      side: right
    - kind: card
      title: 💡 次にできること
      close: true
      parts[3]:
        - kind: radio
          items[3]: すぐ済む,少しかかる,あとで
          selected: 1
        - kind: rows
          items[3]{text,icon,note}:
            忘れやすい物に印を付ける,⭐,1分
            家族ごとに分ける,👪,2分
            前の旅の表と比べる,🔁,3分
        - kind: card
          title: 💡 いちばんのおすすめ
          text: 雨の日の持ち物を足す
          note: 行き先は雨が多い季節です
          action: これをする
          tone: accent
    - kind: chip
      text: 印を付けて
      on: true
    - kind: chip
      text: きょうはここまで
    - kind: input
      text: 自分で決めて書く
~~~
---
**👆 次にすることの提案（会話）**

動くところ: 札で絞り込む・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🫧 こだまとの会話
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side,reaction}:
          🫧 こだま,旅行の持ち物の表ができました,,👍
          ,ありがとう。次は何をするといい？,right,
      - type: screen
        title: 💡 次にできること
        close: true
        blocks[2]:
          - type: filter
            label: どのくらい手間をかける？
            one: true
            tags[3]: ⚡ すぐ済む,🕐 少しかかる,📌 あとで
            items[6]{icon,text,tags}:
              ⭐,忘れやすい物に印を付ける,⚡ すぐ済む
              👪,家族ごとに分ける,⚡ すぐ済む
              ☔,雨の日の持ち物を足す,⚡ すぐ済む
              🔁,前の旅の表と比べる,🕐 少しかかる
              ⚖️,かばんの重さを見積もる,🕐 少しかかる
              🧺,帰ってからの洗濯の段取り,📌 あとで
          - type: card
            title: ☔ いちばんのおすすめ
            text: 雨の日の持ち物を足す
            note: 行き先は雨が多い季節です（見本）
      - type: bubbles
        items[2]{who,text,side}:
          ,忘れやすい物に印を付けて,right
          🫧 こだま,充電の線・薬・かぎの3つに ⭐ を付けました,
~~~
---
**💬 設定の切り替え（会話）**

答えを短くと頼むと、関係する設定がカードで出て、その場で切り替えられる

~~~toon
ui-mock:
  title: 設定の切り替え（会話）
  chrome: phone
  theme: light
  window_title: 🫧 こだま
  parts[5]:
    - kind: bubble
      text: 答えが長いので、もっと短くして
      side: right
    - kind: bubble
      text: 話し方の設定を出しました。ここで変えられます
    - kind: card
      title: ⚙️ 話し方の設定
      close: true
      parts[4]:
        - kind: tabs
          look: segments
          items[3]: 短く,ふつう,くわしく
          selected: 1
        - kind: toggle
          text: 出典をいつも付ける
          on: true
        - kind: toggle
          text: 絵文字を使う
          on: false
        - kind: slider
          text: ことばのやさしさ
          value: 70
    - kind: toast
      icon: ✓
      tone: success
      text: この会話から「短く」で答えます
    - kind: input
      text: ほかの設定を聞く
      leading: ⚙
~~~
---
**👆 設定の切り替え（会話）**

動くところ: タブで切り替える・スイッチで出し分ける・✕ でカードを片づける

~~~toon
blocks[1]:
  - type: screen
    chrome: phone
    title: 🫧 こだまとの会話
    blocks[3]:
      - type: bubbles
        items[2]{who,text,side}:
          ,答えが長いので、もっと短くして,right
          🫧 こだま,話し方の設定を出しました。押すと答えの見本が変わります,
      - type: screen
        title: ⚙️ 話し方の設定
        note: 見本なので、設定は保存されません
        close: true
        blocks[3]:
          - type: tabs
            look: segments
            tabs[3]:
              - label: 短く
                blocks[1]:
                  - type: bubbles
                    items[1]{who,text}:
                      🫧 こだま,野菜室です。
              - label: ふつう
                blocks[1]:
                  - type: bubbles
                    items[1]{who,text}:
                      🫧 こだま,冷蔵庫の野菜室が向いています。涼しくて湿り気が少ないからです。
              - label: くわしく
                blocks[1]:
                  - type: bubbles
                    items[1]{who,text}:
                      🫧 こだま,野菜室が向いています。涼しく、虫も出にくいからです。ふたつきの入れ物へ。
          - type: switch
            label: 📚 出典をいつも付ける
            on: true
            blocks[1]:
              - type: badges
                items[2]: 1 見本の協会,2 台所の手帖
            off[1]:
              - type: text
                text: 出典は聞かれたときだけ出します。
                muted: true
          - type: switch
            label: 😀 絵文字を使う
            on: false
            blocks[1]:
              - type: text
                text: 🥬 野菜室がおすすめです 👍
            off[1]:
              - type: text
                text: 野菜室がおすすめです。
      - type: bubbles
        items[2]{who,text,side}:
          ,短くで、出典は付けたままにして,right
          🫧 こだま,はい。,
~~~
:::
::::

## 🔁 近いけれど別々に残した画面

中身が近い 2 枚は、良いところを 1 枚に集めて作り直してあります。下の組は見比べたうえで別々に残したもので、判断に迷ったものも含みます。
1 枚にまとめたくなったら、「残した理由」がいまも当てはまるかを見てください。当てはまらなければ、片方を土台にして、もう片方にしかない部品を足します（部品は 10 個まで）。

| 画面 | 近い画面 | ちがい | 残した理由 |
| --- | --- | --- | --- |
| 搭乗券（見本） | デジタル搭乗券 | 紙と携帯 | 紙には切り取り線と控えがある。携帯には搭乗口の変更の知らせがある |
| ライブの入場券 | イベントのチケット | 紙と携帯 | 紙には半券がある。携帯には同行者へ渡す操作がある |
| お薬手帳の1ページ | おくすり手帳 | 紙と携帯 | 紙は薬局が貼る1回分の記録。携帯は毎日の飲んだ印まで持つ |
| 回覧板 | 町内会の回覧板 | 紙と携帯 | 紙は「済」を書く升目で回す。携帯は見た人の一覧と返事 |
| 駐車場の満空表示 | 駐車場の空き状況 | 掲げる画面と手元 | 入口の大きな表示と、探して選ぶアプリ |
| バス停の接近表示 | バスの接近表示 | 腕時計と停留所 | ひと目で見る 1 系統と、停留所の全系統 |
| 野球の得点板 | 試合速報（架空のチーム） | 球場と手元 | 得点板は数字だけ。速報は経過の文がある |
| 投票の結果 | 投票のダイアログ | 掲げる画面と入力 | 結果を見せる画面と、1 票を入れる窓 |
| 動画配信のホーム | テレビのホーム | 携帯とテレビ | 指で送る並びと、リモコンで選ぶ並び |
| デジタルカメラの撮影画面 | カメラの撮影画面 | カメラと携帯 | 露出や絞りの数字が並ぶ本体と、モードを選ぶだけのアプリ |
| ランキング | ゲームのランキング（携帯ゲーム機） | 携帯とゲーム機 | 切り替えは指とボタンでちがう。中身はほぼ同じ |
| 読み込み中の骨組み | 読み込み中のスケルトン | 窓と携帯 | 3 列の骨組みと、1 列の骨組み。考え方は同じ |
| タクシー配車 | 配車の手配 | 場面がちがう | 迎えを待つ画面と、車を選んで頼む画面 |
| 顧客の一覧 | 顧客管理の顧客詳細 | 一覧と詳細 | 同じ道具の 2 枚 |
| 課題の一覧 | 課題票の詳細 | 一覧と詳細 | 同じ道具の 2 枚 |
| ATMの取引選択（見本） | ATMの引き出し | 手順がちがう | 同じ機械の 1 歩目と 3 歩目 |
| お店の口コミ | レビュー投稿 | 読むと書く | 集まった評価を読む画面と、1 件を書く窓 |
| 夜の呼び出し | 監視アラートの一覧 | 1 件と一覧 | いま鳴っている 1 件への対応と、発生中の一覧 |
| 緊急のお知らせ（訓練） | 防災速報 | 通知と中身 | ロック画面に出る 1 通と、アプリの中の詳しい画面 |
| 美容室の予約台帳 | 美容院の予約 | 店と客 | 店が見る台帳と、客が選ぶ予約 |
| EV 充電スポット | EV充電スタンド | 探すと使う | 近くの充電器を探すアプリと、充電器そのものの画面 |
| 成績のふりかえり | 成績表 | 画面と紙 | 学期を切り替えて見る画面と、印刷された通知表 |
| クラウドストレージ | ストレージの使用量 | 置き場所がちがう | ネット上のファイルと、端末の空き |
| APIを試す画面 | APIコンソール | 並べ方がちがう | 上から下へ 1 列と、要求・応答の 2 列。目的は同じ |
| 掲示板のスレッド | 質問掲示板のスレッド | 型がちがう | 書き込みが時刻順に並ぶ板と、質問に答えを付ける場 |
| イベントの募集ページ | イベント告知ページ | 並べ方がちがう | 申し込みまで 2 列で見せるページと、1 列の告知 |
| 定期便の管理 | サブスクの管理 | 題材がちがう | 届く品の間隔と残りを扱うものと、月額の契約を並べるもの |
| サブスクの管理 | 定期契約の詳細と次回請求 | 一覧と詳細 | 契約の一覧と、1 件の請求の詳細 |
| ペット手帳 | ペットの世話当番 | 記録と当番 | 予防接種などの長い記録と、今日だれが何をしたか |
| 宿の検索結果 | 論文の検索結果・不動産の検索結果・図書館の検索結果・航空券の検索結果 | 同じ型で題材がちがう | どれも「しぼり込み＋結果」。型だけなら 1 枚で足りる |
| 物件の比較 | 商品の比較 | 同じ型で題材がちがう | どちらも横に並べて、ちがう項目だけを見る切り替えがある |
| 行政手続きのオンライン申請 | 経費精算・お問い合わせフォーム | 同じ型で題材がちがう | 段・入力欄・まちがいの示し方が共通する入力の画面 |

- 💬 会話の中の画面は、同じ題材の画面（出前、返品、割り勘など）があっても、会話にカードを出す別の型なので、ここには並べていません。
- 👆 動く版は、同じ名前の絵と対になるものなので、ここには並べていません。
