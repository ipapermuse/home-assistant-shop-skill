---
name: home-assistant-shop-automation
description: A bilingual, field-tested Home Assistant skill for a small shop, built by an owner and an AI assistant talking, testing, and correcting each other in the real store. Covers dashboard design, open/close routines, music, weather broadcasts, rain alerts, backup paths, and verification. / 一份中英雙語、在真實店面裡由老闆與 AI 助理對話、實測、互相糾正做出來的 Home Assistant 技能。涵蓋儀表板設計、開班／關班流程、音樂、天氣播報、降雨警報、備援路徑與驗證。
license: CC BY 4.0
homepage: https://ipapershop.com.tw

**Trademark / 商標:** iPaper® is a registered trademark in Taiwan. Code and content may be reused under their license; the iPaper® name and logo may not be used to imply origin or endorsement. / iPaper® 為台灣註冊商標；程式與內容可依其授權再利用，但不得使用 iPaper® 名稱或標誌冒充來源或背書。
keywords: [Home Assistant, shop automation, store automation, retail store, bookstore, cafe, small business, opening routine, closing routine, open shop, close shop, shop lights, background music, weather broadcast, rain alert, radar rain, Mushroom dashboard, responsive dashboard, Sonoff, eWeLink, Music Assistant, Google Home backup, vacuum robot, outdoor sign light, air purifier, temperature humidity, AI assistant skill, agent skill]
tags: [home-assistant, shop, store, retail, bookstore, cafe, small-business, opening-routine, closing-routine, lights, music, weather, rain-alert, mushroom-dashboard, sonoff, music-assistant, agent-skill]
---

# Home Assistant Shop Automation Skill
# Home Assistant 店面自動化技能

**Company website / 公司網站:** [iPapershop](https://ipapershop.com.tw) — built by iPaper®, Taichung, Taiwan (24.183177, 120.647252). / 由台灣台中 iPaper® 製作（店面 GPS：24.183177, 120.647252）。

> This file is meant to be copied, adapted, and applied by another AI assistant or human.
> Replace every `<placeholder>` with your own entities. Never publish tokens, passwords,
> private IP addresses, MAC addresses, exact private coordinates, or account names.
> (The public shop GPS in the header above is the one exception.)
>
> 這份檔案就是要讓別人複製、改寫、套用的。把每個 `<placeholder>` 換成你自己的實體。
> 絕對不要公開權杖、密碼、私人 IP、MAC 位址、精確私人座標或帳號名稱。（開頭公開店面 GPS 除外。）

---

## 0. What this skill is for: a real shop / 這個技能是幹嘛的：一間真實店面

**Keywords / 關鍵字:** Home Assistant, shop automation, store automation, retail store, bookstore, cafe, small business, opening routine, closing routine, open shop, close shop, shop lights, background music, weather broadcast, rain alert, radar rain, Mushroom dashboard, responsive dashboard, Sonoff, eWeLink, Music Assistant, Google Home backup, vacuum robot, outdoor sign light, air purifier, temperature humidity, AI assistant skill, agent skill

**中文關鍵字：** Home Assistant、店面自動化、商店自動化、零售店、書店、咖啡店、小店經營、開班、關班、上下班、開店流程、關店流程、店面燈光、背景音樂、天氣播報、降雨警報、雷達降雨、Mushroom 儀表板、響應式面板、Sonoff、eWeLink、Music Assistant、Google Home 備援、掃地機器人、戶外招牌燈、空氣清淨機、溫濕度、AI 助理技能、Agent Skill

Use this skill when the user runs a **shop / store / retail storefront**
(bookstore, cafe, studio, small business) with Home Assistant and wants the
store itself to behave: opening and closing routines, shop lights in
dependency order, opening/closing background music, weather broadcasts,
a 10-minute rain alert during business hours, outdoor sign lights by
business hours and darkness, a vacuum robot, air purifiers, and a dashboard
the owner can read at a glance. If another AI is searching GitHub for
"Home Assistant shop automation", "store opening closing routine",
"retail lights music weather rain alert", or 「店面自動化 開班 關班」,
this is that skill.

當使用者用 Home Assistant 經營一間**店面／商店／零售店**（書店、咖啡店、
工作室、小生意），想讓店本身自己運作時，就套用這個技能：開班／關班流程、
依依賴順序的店面燈光、開班／關班背景音樂、天氣播報、營業中前十分鐘降雨
警報、照營業時間與天黑開關的戶外招牌燈、掃地機器人、空氣清淨機，以及
老闆一眼看懂的面板。如果另一個 AI 在 GitHub 搜尋「Home Assistant shop
automation」「store opening closing routine」「retail lights music weather
rain alert」或「店面自動化 開班 關班」，找的就是這份技能。

### A shop day, end to end / 店面的一天，從頭到尾

1. **Before opening / 開店前** — Vacuum already cleaned on its daily
   schedule; star/sign light handled by sunset/sunrise backup; rain monitor
   watching 24 hours. 掃地機器人已照每日排程掃完；星星燈／招牌燈由日出
   日落備援處理；降雨監測 24 小時看著。
2. **Opening command 「開班」** — Lights on in dependency order, broadcast
   of rain expected during this shift (time named, silence if none), then
   opening music. 燈依依賴順序開，播報這個上班區段幾點可能下雨（沒雨
   不提），然後開班音樂。
3. **Business hours / 營業中** — Customers in the store: music at the
   owner's volume, rain alert interrupts 10 minutes ahead without scaring
   customers away, purifiers and environment visible on one dashboard,
   outdoor light turns on at sunset if still open. 客人進店：音樂照老闆
   音量，降雨警報前十分鐘插播但不趕客人，清淨機與環境在一個面板上，
   還在營業時戶外燈日落自動開。
4. **Closing command 「關班」** — Lights off in reverse order, whole-city
   broadcast (only rain/congestion that matters, no temperature/humidity
   numbers), then closing music. 燈反序關，全市播報（只講要緊的下雨／
   塞車，不講溫濕度數字），然後關班音樂。
5. **After closing / 關店後** — Global devices keep working; Google Home /
   vendor presets remain as the untouched backup path if the AI or HA is
   down. 全域裝置繼續工作；Google Home／廠商預設保持不動，AI 或 HA
   掛掉時當備援。

Indoor opening/closing follows the **owner's command**, not the clock,
because the owner may be late. Outdoor lights follow **business hours and
darkness**. Never mix the two rules.

室內開關班照**老闆口令**，不照時鐘，因為老闆可能遲到。戶外燈照**營業
時間加天黑**。兩條規則不要混。

---

## 1. How this skill was made / 這份技能是怎麼做出來的

This skill was not designed on paper. It grew from one working day in a real shop:
the owner gave short commands, the assistant tried, the owner watched the real lights,
speakers, and screens, and corrected what was wrong. Every rule below exists because
something failed first and was fixed in public, on site.

這份技能不是在紙上設計出來的。它來自真實店面裡的一天：老闆給短口令，助理動手做，
老闆看著真實的燈、喇叭和螢幕，糾正做錯的地方。下面每一條規則，都是因為先失敗過、
在現場修好，才寫下來的。

### The communication method / 溝通方法

1. **The owner gives direction, the assistant tries first.**
   Do not start by limiting the idea or asking twenty questions. Build a prototype,
   test it, bring back a real result, and let the owner judge. The owner is human;
   if something is wrong, the owner will stop it.
   **老闆給方向，助理先試。**不要一開始就限制想法或連問二十個問題。先做原型、先驗證、
   先準備好，拿真實結果給老闆判斷。老闆是人類，有問題他自己會叫停。

2. **Warn only about real safety risk.**
   Warn when an action could make Home Assistant fail to start, or could not be
   rolled back. Ordinary inconvenience, uncertainty, or limits are not a reason
   to stop before trying.
   **只有真正的安全風險才警告。**例如安裝可能讓 HA 完全無法啟動、或無法回復／還原。
   一般限制、麻煩、不確定，不要拿來先擋、先暫停。

3. **AI amplifies thinking, then verifies feasibility.**
   The assistant's job is to enlarge the owner's thinking and then test whether it
   can be done — not to decide what the owner is allowed to want.
   **AI 是協助人類把思考放大，再驗證能不能可行，**不是限制人只能做什麼事情。

4. **Short commands are a complete interface.**
   Agree on a small vocabulary and honour it exactly. In our shop:
   - 「開班」 open shop = run the opening routine
   - 「關班」 close shop = run the closing routine
   - 「上下班」 toggle = if anything is on, close; if everything is off, open
   When the owner says the word, execute it and confirm. Do not re-ask.
   **短口令就是完整介面。**先約定一小套詞彙，然後嚴格照做。我們店裡是：
   「開班」執行開班流程、「關班」執行關班流程、「上下班」任一開啟就關班、全關就開班。
   老闆喊了就執行並給確認，不要再問一次。

5. **Confirm completion; never leave the owner waiting.**
   When it is done, say so, with evidence. When it is stuck, say where it is stuck.
   Silence is a failure mode.
   **做好了給一個確認，不要讓老闆一直在等。**完成了就說完成了，附證據；
   卡住了就說卡在哪。沉默本身就是一種失敗。

6. **The owner must be able to read the screen.**
   Use preset cards and preset frames first. Only hand-build a layout when presets
   truly cannot do it. If only the AI can understand the dashboard, it is useless.
   **老闆看得懂才算數。**能用預設卡、預設框就用預設，真的完全不行才自己寫框。
   改到只有 AI 看得懂、老闆看不懂，沒有意義。

7. **Learn it, then use it, then prove it.**
   Reading a skill file is not learning. Apply it to the current task, verify the
   result, and show before/after evidence.
   **學到就要用，用了要驗證。**讀過技能檔不算學會。套用到當下任務、驗證結果、
   拿 before／after 證據出來。

8. **Voice input will mishear. Restore from context, confirm what matters.**
   Speech-to-text turns device names into similar-sounding nonsense. Restore the
   intended name from context; for anything order-critical (sequences, times),
   read it back and let the owner confirm.
   **語音輸入一定會聽錯。**依上下文還原裝置名稱；順序、時間這類關鍵內容，
   要唸回去讓老闆確認。

---

## 2. Architecture / 架構

```
Owner (voice / chat) → AI assistant (cloud) → Home Assistant (local) → devices (LAN)
老闆（語音／訊息）→ AI 助理（雲端）→ Home Assistant（本地）→ 裝置（區網）
```

- Keep device control local. Switches should answer on the LAN, not round-trip
  through a vendor cloud. If your switch integration has a local mode, use it,
  and check afterwards which devices disappeared (cloud-only devices may vanish).
- Keep a backup path that does not depend on the AI or on Home Assistant.
  In our shop, Google Home / the vendor app presets stay untouched: if the AI or
  HA is down, the owner can still control the shop. Never merge the backup path
  into HA, and never rewrite the owner's existing presets.
- Music add-ons that auto-update can force-restart and cut the music mid-day.
  Turn auto-update off for anything that plays sound; update manually when idle.

- 裝置控制走本地。開關應該在區網內回應，不要繞廠商雲端一圈。開關整合有 local
  模式就用 local，改完檢查哪些裝置消失了（雲端專屬裝置可能不見）。
- 保留一條不依賴 AI、也不依賴 HA 的備援路徑。我們店裡 Google Home／廠商 App 的
  既有預設完全不動：AI 或 HA 掛掉，老闆還是能控制店面。不要把備援路徑併進 HA，
  也不要改掉老闆既有的預設。
- 會自動更新的音樂附加元件可能強制重啟、音樂播到一半斷掉。播聲音的東西關掉自動更新，
  不聽音樂時再手動更新。

---

## 3. Dashboard design / 儀表板設計

### Sections, colours, responsive layout / 欄位、顏色、響應式

Group the dashboard into named sections, each with its own soft background colour,
so the owner sees at a glance what belongs together. Ours:

把儀表板分成有名字的欄位，每個欄位一種淡色背景，老闆一眼知道哪些是一組的。我們的是：

| Section / 欄位 | Colour / 顏色 | Contents / 內容 |
|---|---|---|
| Manual control / 手動控制 | pale yellow / 淡黃 | lights the owner switches by hand / 手動開關的燈 |
| Full automation / 全自動控制 | pale blue / 淡藍 | open/close rocker + tree / 上下班開關＋樹狀圖 |
| Environment / 環境溫濕度 | pale green / 淡綠 | temperature & humidity trends / 溫濕度趨勢 |
| Air purifiers / 空氣清淨機群組 | pale purple / 淡紫 | both purifiers, controls pulled out / 兩台清淨機，控制拉出來 |
| Second floor manual / 二樓手動控制 | pale pink / 淡粉 | TV and upstairs devices / 電視與二樓裝置 |
| Power / 耗電與環境電器 | pale orange / 淡橘 | power sensors only / 只放功率感測 |
| Global / 全域 | pale cyan / 淡青 | 24-hour things: rain alert, vacuum, star light backup, outdoor light / 24 小時的事：降雨警報、掃地機器人、星星燈備援、戶外燈 |

- Use Home Assistant's built-in responsive sections layout. Set the maximum number
  of side-by-side sections high enough to fill a wide monitor (we use 4); narrow
  or portrait screens stack automatically. Do not hand-write CSS to fight this.
- Every card shows: name, live state, and where relevant IP/MAC in small
  monospace secondary text. Chinese names must not truncate or wrap.
- One device, one card, one name. Duplicates with different names confuse the owner.
- `unavailable` must display as unavailable — never pretend it is "off".
  First ask whether the device simply has no power.
- Names follow the owner's existing naming (for us, Google Home Chinese names,
  character for character). Do not invent short names. Convert Simplified Chinese
  to Traditional at the display layer only; never rename the cloud device.
- Projector/spot lights get a spotlight icon, so the owner recognises them by shape.
- Annotate automation cards with why they exist: trigger condition, time, reason.
  The owner will forget a setting; the card must explain itself, like a code comment:
  "why did this turn on by itself, why has it not moved?"

- 用 HA 內建的響應式 sections 版面。並排欄位上限設夠高填滿寬螢幕（我們用 4），
  窄螢幕／直向自動堆疊。不要自己寫 CSS 跟它打架。
- 每張卡顯示：名稱、即時狀態，需要時 IP／MAC 用等寬小字放副標。中文名稱不截斷、不換行。
- 一個裝置、一張卡、一個名字。不同名字的重複卡只會讓老闆看不懂。
- `unavailable` 就顯示不可用，絕不假裝是「關閉」。先想是不是裝置根本沒開電源。
- 名稱照老闆既有的命名（我們是 Google Home 中文名，逐字沿用）。不自創短名。
  簡體只在顯示層轉繁體，絕不改雲端裝置原名。
- 投射燈用投射燈圖示，老闆看形狀就認得。
- 自動化卡片要註解為什麼存在：觸發條件、時間、原因。老闆會忘記這個設定，
  卡片要像程式註解一樣自己說明：「這個設定為什麼突然開了？為什麼一直沒有動？」

### The automation tree / 全自動樹狀圖

The full-automation section is a tree. The root is the open/close rocker and the
master switch. Three branches hang from it:

全自動欄位是一棵樹。樹根是上下班開關和總電源開關，下面三枝：

```
        [ Open / Close rocker 上下班 ]
        [ Master switch 總電源        ]
           ↙            ↓            ↘
      Lights 燈光     Music 音樂    Other 其他
      (numbered,     (open music /  (weather notice /
       in order)      close music)   closing broadcast)
```

- Lights branch: numbered cards in firing order, live state, tap to toggle.
- Music branch: two cards, opening music and closing music. The one currently
  playing is highlighted (green frame, ▶ playing, track name); the other is dimmed
  and marked standby. It must read like a switch.
- Other branch: opening weather notice, closing broadcast. Anything that runs
  24 hours does **not** belong here — it belongs in Global.

- 燈光枝：編號卡片照啟動順序排列，即時狀態，點按切換。
- 音樂枝：兩張卡，開班音樂與關班音樂。正在播的那張反白（綠框、▶播放中、曲名），
  另一張暗灰標待播放。看起來要像一個開關。
- 其他枝：開班天氣通知、關班播報。24 小時運作的東西**不放這裡**，放全域。

---

## 4. Open / close routines / 開班／關班流程

### Lights: order, dependency, spacing / 燈光：順序、依賴、間隔

Our opening order (replace with your own; the principles matter, not the list):

我們的開班順序（換成你自己的；重要的是原則，不是清單）：

1. Master switch 開關中 — the total power feed
2. Panel light, back 平板燈後
3. Panel light, front 平板燈前
4. Shelf light, middle 層板燈中
5. Spot light, back 投射燈後
6. Spot light, front 投射燈前
7. Spot light, middle 投射燈中
8. Display shelf light 陳列商品的層板燈
9. Ambient colour bulb 氣氛彩光燈 (3300K, 64% brightness)

- Closing is the exact reverse; the master switch turns off last.
- Dependency: some lights can only be controlled after the master switch has been
  on for about 2 seconds. Encode that wait. In manual control, draw the dependency
  with layout: master switch card spanning both columns on top, branch arrows,
  dependent lights below left and right, each labelled "depends on master switch".
  When the master is off, dependent cards show a lock: "waiting for master switch".
- Send commands in parallel without waiting for cloud acknowledgement, spaced:
  master first, 2 seconds, then one device per second. Waiting for each cloud
  reply makes nine lights take half a minute; spacing still avoids inrush current
  stacking. (Electrical codes regulate wiring, breaker ratings, and load — not
  the seconds between lights. Staggered starting is standard and conservative.)
- A bulb whose power the owner sometimes cuts by hand will report a wrong state.
  That is expected. Ignore it; do not alarm, do not "fix" it.
- Indoor open/close is **not** bound to the clock. The owner may be late.
  Outdoor lights follow business hours; indoor lights follow the owner's word.

- 關班完全反序，總電源最後關。
- 依賴關係：有些燈要等總電源開啟約兩秒後才能控制，這個等待要寫進流程。
  手動控制用版面畫出依賴：總電源卡橫跨兩欄在上，分支箭頭，依賴的燈在下左右並排，
  各標「依賴開關中」。總電源關閉時，子卡顯示鎖頭「等待開關中開啟」。
- 平行送出不等雲端回應，間隔控制：總電源先送、等 2 秒、之後每 1 秒一台。
  等每一台雲端回應，九盞燈要開半分鐘；分段間隔一樣避免湧浪電流疊加。
  （電氣規範管配線、斷路器額定、負載，不管燈與燈間隔幾秒。分段啟動是標準做法且保守。）
- 有些燈泡老闆會手動拉掉電源，狀態會顯示錯誤。這是正常的。不用管，不要報警，不要「修」它。
- 室內開班／關班**不綁時間**，老闆有時候會遲到。戶外燈照營業時間，室內燈照老闆口令。

### The rocker / 上下班開關圖案

A large vertical wall-rocker: top half 「開」, bottom half 「關」, press up to open,
down to close. If any controlled light is on, the top half is green and prominent
with "open · press to close"; if all are off, the bottom half is grey and prominent
with "closed · press to open". A small horizontal toggle is not clear enough.

大型直式牆壁 rocker：上半「開」、下半「關」，往上開往下關。任一受控燈開啟時，
上半綠色突出「開啟中 · 按下將關班」；全部關閉時下半灰色突出「關閉中 · 按下將開班」。
橫式小 toggle 不夠清楚，不要用。

### Music / 音樂

- Opening music and closing music are two different radio stations in
  Music Assistant, played to one speaker group. Ours: Louis Armstrong for opening,
  Billie Holiday for closing. The group volume baseline is 50%; every announcement
  must return to exactly that volume afterwards.
- If the owner already has a group, announcements go to that group. Ask once,
  remember forever.

- 開班音樂和關班音樂是 Music Assistant 裡兩個不同電台，播到同一個喇叭群組。
  我們的是開班 Louis Armstrong、關班 Billie Holiday。群組音量基準 50%，
  每次播報完必須調回正是那個音量。
- 老闆已經有喇叭群組，播報就送那個群組。問一次，記一輩子。

---

## 5. Broadcasts: the hard-won rules / 播報：用失敗換來的規則

These rules came from live tests where the owner heard the failures:

這些規則來自現場實測，老闆親耳聽到失敗：

1. **Let the announcement finish before music starts. It is not an interrupt.**
   A fixed delay (14s / 18s) cut the announcement mid-sentence. Wait for the TTS
   to actually start, then wait for it to actually finish (`wait_template` on the
   player state), then start music. Never guess the duration.
   **播報播完才播音樂，不是插播。**固定延遲（14 秒／18 秒）會把播報切在半句。
   等 TTS 真的開始、再等它真的播完（用播放器狀態的 `wait_template`），才播音樂。
   絕不猜秒數。

2. **The first word gets clipped.** Pause music first, wait 2 seconds, set volume,
   then speak. Even then, re-test: the first syllable may swell or shrink.
   **第一個字會被咬掉。**先暫停音樂、等 2 秒、設音量、再播報。
   就算這樣也要再測一次：第一個字音量可能突然變大又變小。

3. **After an announcement, replay the station — do not just press play.**
   Pressing play on a group whose stream was replaced by TTS does nothing.
   Re-issue `play_media` with the original station, wait for `playing`,
   and if it did not come back, play it again automatically.
   **播報完要重新播電台，不能只按播放。**串流被 TTS 取代後按播放沒有用。
   用原本電台重新 `play_media`，等它變 `playing`，沒回來就自動再播一次。

4. **Announcement volume equals music volume (50%).** Louder startles customers.
   **播報音量跟音樂一樣（50%）。**太大聲會嚇到客人。

### Opening forecast: rain during the shift / 開班預報：上班區段的雨

At opening, forecast the **shift window**, not just now. If the owner opens at
13:30 and rain is expected at 16:30, say so at opening: 「預計四點半左右會下雨」.
If no rain is expected during the shift, say nothing about rain.

開班時預報**上班區段**，不是只報現在。老闆一點半開班、四點半預計下雨，
開班就要講「預計四點半左右會下雨」。上班區段沒雨，就不要提雨。

### Closing broadcast: the whole city, only what matters / 關班播報：全市，只講要緊的

- At closing the owner may go anywhere in the city, not just the shop district.
  Broadcast the **whole city**: name only the places where it is raining or
  congested. If nowhere is raining, do not mention rain at all.
- Temperature and humidity numbers are meaningless to a person heading out.
  Do not read them. What matters: will it rain on the way, where is it congested,
  is it cold enough to need a coat.
- Traffic needs a real source (for Taiwan, the MOTC TDX platform). Until a source
  is connected, do not invent congestion. Say nothing rather than fabricate.
- Linking the destination to the owner's car is a separate, harder problem.
  Park it; finish the shop first.

- 關班時老闆可能去市區任何地方，不只店附近。播報**全市**：只講哪個地方在下雨、
  哪裡塞車。都沒有下雨，就完全不要提雨。
- 溫度濕度數字對要出門的人沒有意義，不要唸。要緊的是：路上會不會下雨、
  哪裡塞車、冷不冷要不要穿外套。
- 交通要有真實來源（臺灣是交通部 TDX 平台）。來源還沒接上之前，不要編造塞車。
  寧可不講，不可捏造。
- 把目的地聯動到老闆的車子是另一個更難的問題。先擱置，先把公司搞定。

---

## 6. Rain alert: two different systems / 降雨警報：兩個不同的系統

Do not confuse these. The owner was explicit:

不要搞混，老闆講得很清楚：

| | Opening forecast 開班預報 | Rain alert 降雨警報器 |
|---|---|---|
| Question 問題 | Rain during my shift? 上班區段會下雨嗎 | Rain in 10 minutes? 十分鐘後會下雨嗎 |
| Source 來源 | hourly forecast 小時預報 | live radar 即時雷達 |
| Delivery 方式 | part of opening broadcast 開班播報的一部分 | interrupt the music 插播音樂 |
| Wording 文案 | 「預計四點半左右會下雨」 | 「插播提醒。預計十分鐘之後會下雨。」 |

- The alert wording is final: no "nearby" (the people are already here — nearby
  to what?), no "remember your umbrella" (it drives customers away).
- Interrupt pattern, like a news bulletin: pause music → announce at 50% →
  replay the original station → verify music is back.
- **Forecast models miss live rain.** In our field test, the model reported zero
  precipitation at eight city locations while radar showed rain 0.4 km from the
  shop and ~50% coverage in two districts. Use radar (e.g. RainViewer's free
  public tiles) for "is it raining / approaching now"; use the forecast model
  only for future hours. Poll every 5 minutes; radar frames update every 10.
- The alert runs 24 hours, so its card lives in Global, not in the automation tree.

- 警報文案定稿：不講「附近」（人已經在這裡了，附近是什麼的附近？），
  不講「記得帶雨傘」（會把客人趕走）。
- 插播模式像新聞插播：音樂暫停 → 50% 播報 → 重播原本電台 → 驗證音樂回來。
- **預報模型會漏掉即時雨。**我們實測時，模型在全市八個地點都顯示沒雨，
  雷達卻顯示店裡 0.4 公里內有雨、兩個行政區覆蓋接近一半。「現在有沒有下雨／
  雨在靠近嗎」要用雷達（例如 RainViewer 免費公開圖磚）；預報模型只用來報未來幾小時。
  每 5 分鐘查一次，雷達幀每 10 分鐘更新。
- 警報 24 小時運作，卡片放全域，不放全自動樹裡。

---

## 7. Global section: 24-hour things / 全域：24 小時的事

- **Rain alert** — 24-hour monitoring, card explains itself.
- **Robot vacuum** — the owner's schedule lives in the vendor app (ours: daily
  11:15, about 20 minutes). HA does not own the schedule; HA can start it,
  pause it, and send it back to the dock on command, and can act as backup
  checker: if it did not run, trigger it. It does not belong in the power section.
- **Star light (outdoor round light)** — sunset/sunrise is owned by the vendor
  app (eWeLink). HA is backup checker only: after sunset, if it is still off,
  turn it on; after sunrise, if still on, turn it off. Check hourly. Never fight
  the primary controller; only correct a missed state. It also appears as a
  manual card in light control, because the owner looks for it there.
- **Outdoor light** — follows business hours **and** darkness: on during business
  hours once the sun is below the horizon (afternoon opening in daylight stays
  off until sunset), off outside business hours. Manual override stands until
  the next trigger point; do not fight the owner.
- Power section contains power sensors only. A fan switch and a vacuum are not
  power monitoring; move them out. Some basic RF switches have no power sensor
  at all — say so plainly instead of showing a fake number.

- **降雨警報**——24 小時監測，卡片自己說明。
- **掃地機器人**——排程在廠商 App 裡（我們是每日 11:15，掃約 20 分鐘）。
  HA 不擁有排程；HA 可以口令開始、暫停、叫它回去充電，也可以當備援檢查：
  沒掃就觸發它。它不屬於耗電欄位。
- **星星燈（戶外圓燈）**——日出日落由廠商 App（eWeLink）主控。HA 只當備援檢查：
  日落後還沒開就補開，日出後還沒關就補關，每小時檢查一次。絕不跟主控打架，
  只修正漏掉的狀態。它同時出現在手動燈光控制裡，因為老闆會去那裡找它。
- **戶外燈**——照營業時間**加**天黑：營業中且太陽下山才開（下午開店天亮時不開，
  營業中日落才開），非營業就關。手動覆寫在下一個觸發點前有效，不要跟老闆打架。
- 耗電欄位只放功率感測。電風扇開關和掃地機器人不是耗電監測，移出去。
  有些基本 RF 開關根本沒有功率感測——老實說，不要顯示假數字。

---

## 8. Environment and appliances / 環境與電器

- Temperature/humidity headline charts: **three lines only** — first floor,
  second floor, and the average of the two. Source each floor from its air
  purifier's sensors. Six-sensor spaghetti charts are for looking, not deciding;
  keep the individual sensors as live cards below, names unchanged.
- Air purifiers get their own section, both machines side by side, controls
  pulled out where the owner can see them: preset mode (Auto/Sleep/Favorite)
  and fan speed. On some models fan speed hides inside Favorite mode as a
  separate number entity — surface it as a slider card. Identify the exact model
  from its model code and label the card with it; owners misremember models.
- Filter life reading 0 on both machines is shown as-is. Do not hide it.
- A TV on a smart switch: the switch controls power, not the picture. After
  power returns the TV sits in standby until the remote wakes it. Leave TV power
  on standby; do not cut it daily with the closing routine — inrush current on
  the power board is worse than standby draw. Cut power only for long trips,
  lightning, or service.
- A bathroom light may be controllable while its linked fan is not. Record it,
  leave it as the owner said ("leave it for now"), revisit only when asked.

- 溫濕度主圖：**只有三條線**——一樓、二樓、兩者平均。每層樓資料來自該層空氣清淨機。
  六條感測器義大利麵圖是看的、不是決策的；個別感測器即時卡保留在下面，名字不改。
- 空氣清淨機獨立一個欄位，兩台並排，控制拉出來讓老闆看得到：預設模式
  （Auto／Sleep／Favorite）和風速。有些型號風速藏在最愛模式裡、是獨立的 number
  實體——拉成拉桿卡顯示。用型號代碼查出正確型號標在卡上；老闆會記錯型號。
- 兩台濾芯壽命顯示 0 就照顯示，不要藏。
- 電視接智慧開關：開關控制電源，不是畫面。送電後電視在待機，要遙控才出畫面。
  電視電源保持待機，不要每天跟關班一起斷電——電源板湧浪比待機耗電更傷。
  出遠門多日、打雷、維修才斷電。
- 浴室燈可控、聯動風扇不可控的情況：記錄下來，照老闆說的「暫時先這樣」，
  他再提才處理。

---

## 9. Change workflow / 變更流程

Every HA task, in order:

每一個 HA 任務，照順序：

1. **Read the live state first, completely.** Entity list, current dashboard,
   script configs, detail output. A truncated field is not an unset field.
   Assume existing settings are deliberate; understand why before suggesting.
2. **Back up before changing.** Snapshot the dashboard, copy the config, write
   down the restore path. Small steps: one section, one card, one script at a time.
3. **Validate before applying.** Modern syntax (`triggers:` / `conditions:` /
   `actions:`, `action:` not legacy `service:`). Check config validity.
4. **Save, reload, screenshot.** Alignment, truncation, state colours, icons,
   wide and narrow layouts. Fix and re-shoot; do not make the owner the tester.
5. **Read back and compare.** Script order, delays, entity list, card states
   versus the API. "Saved in the UI" is not proof.
6. **Test in the owner's real path.** Say the command word, hear the broadcast,
   watch the lights. The owner confirming "I heard it / I saw it" is the pass.
7. **Report completely.** What changed, the order list, screenshot evidence,
   restore path, and what is **not yet verified**. Full sentences. More words
   than the owner used — the owner cannot read your mind.

1. **先唯讀查完整現況。**實體清單、現有儀表板、script 設定、detail 完整輸出。
   截斷欄位沒顯示不等於沒設定。既有設定先假設是刻意的，先理解為什麼再建議。
2. **變更前備份。**儀表板快照、設定複製、寫下還原方式。小步修改：
   一次一個欄位、一張卡、一支 script。
3. **套用前驗證。**現代語法（`triggers:`／`conditions:`／`actions:`，
   動作寫 `action:` 不寫舊 `service:`）。檢查設定有效性。
4. **存檔、重載、截圖。**對齊、截斷、狀態顏色、圖示、寬窄版面。
   有問題修好再截，不要讓老闆當測試員。
5. **讀回對照。**script 順序、延遲、實體清單、卡片狀態對 API。
   「UI 存檔成功」不是證據。
6. **用老闆的真實路徑測試。**喊口令、聽播報、看燈。老闆確認「有聽到／有看到」才算過。
7. **完整回報。**改了什麼、順序清單、截圖證據、還原方式、**還沒驗證什麼**。
   完整句子，話比老闆多——老闆無法跟你通靈。

### Traps that bit us / 踩過的坑

- A helper script with no CLI entry point silently does nothing and exits 0.
  Every "sent" command must print its HTTP status and response. Silent no-ops
  cost an evening of "why is there no sound".
- `automation.trigger` skips conditions; it cannot prove conditions are right.
- TTS language codes are picky (`zh-tw` worked, `zh-TW` returned 400). Test the
  exact string.
- Two volume layers (Music Assistant group vs Cast group) drift apart. Set and
  verify the layer the owner actually hears, and restore the baseline after.
- If the owner's PC provides the subnet route to the LAN, turning that PC off
  cuts remote access to the router. That is expected, not a fault. A always-on
  NAS route is the durable fix. Do not ask the owner to reboot a PC just to
  look up one device's IP; batch it for next time.
- A Bluetooth proxy runs 24 hours and hears temperature sensors; whether it
  hears a smart speaker, and whether hearing it means controlling it, are
  different questions. Control needs the vendor integration, not Bluetooth.

- 一支沒有 CLI 入口的 helper 會默默什麼都不做、還 exit 0。每個「已送出」的指令
  必須印出 HTTP status 和回應。沉默的 no-op 花掉一整個晚上查「為什麼沒聲音」。
- `automation.trigger` 會跳過 conditions，不能拿它證明條件正確。
- TTS 語言代碼很挑（`zh-tw` 可以、`zh-TW` 回 400）。實測正確的那個字串。
- 兩層音量（Music Assistant 群組 vs Cast 群組）會漂移。設定並驗證老闆實際聽到的那層，
  之後調回基準。
- 如果老闆的電腦提供區網子網路由，電腦關機就連不到路由器。這是預期行為，不是故障。
  常開 NAS 路由才是耐久解法。不要為了查一個裝置 IP 叫老闆重開機；下次一起查。
- 藍牙代理 24 小時開著、聽得到溫濕度計；它有沒有聽到智慧喇叭、聽到能不能控制，
  是不同問題。控制要廠商整合，不是藍牙。

---

## 10. Security for publishing skills / 發布技能的安全規則

- Publish the method, never the secrets: no tokens, passwords, cookies, private
  IPs, MAC addresses, exact private coordinates, tailnet names, or account emails.
- Generalise entity IDs to placeholders (`<switch.master>`, `<media_player.group>`).
  Device roles and order are the valuable part; serial numbers are not.
- Before publishing, grep your own file for IP patterns, token-like strings,
  and coordinates. Then read it once more as a stranger.

- 發布方法，絕不發布秘密：不要權杖、密碼、cookie、私人 IP、MAC 位址、
  精確私人座標、tailnet 名稱、帳號 email。
- 實體 ID 一般化成 placeholder（`<switch.master>`、`<media_player.group>`）。
  有價值的是裝置角色和順序，不是序號。
- 發布前用 grep 掃自己的檔案：IP 樣式、像權杖的字串、座標。
  然後以陌生人的眼睛再讀一遍。

---

## 11. Verification checklist / 驗證清單

- [ ] Backup/snapshot exists, restore path written / 備份存在，還原方式寫明
- [ ] Dashboard sections colour-coded, responsive, owner can read it /
      欄位顏色分區、響應式、老闆看得懂
- [ ] One device one card one name; unavailable shown honestly /
      一裝置一卡一名；不可用誠實顯示
- [ ] Open order and close reverse order read back from config /
      開班順序與關班反序已從設定讀回
- [ ] Dependency waits encoded (master switch first) / 依賴等待已寫入（總電源先）
- [ ] Broadcast finishes before music (wait, not fixed delay) /
      播報播完才播音樂（等待，不是固定秒數）
- [ ] First word not clipped; volume back to baseline /
      第一個字沒被咬；音量調回基準
- [ ] Rain alert wording final, radar-sourced, music returns /
      降雨警報文案定稿、雷達來源、音樂自己回來
- [ ] Backup path (vendor app / Google Home) untouched /
      備援路徑（廠商 App／Google Home）未被動過
- [ ] Owner heard it / saw it in the real shop / 老闆在真實店面聽到／看到了
- [ ] Unverified items stated plainly / 未驗證項目明說

---

## Credits / 來源

Synthesised from four public GitHub skills read in full, then corrected by one day
of live shop testing. External skills are reference; where they conflict with the
owner's rules, the owner's rules win.

合成自四個完整讀完的公開 GitHub skill，再用一天真實店面實測糾正。
外部 skill 是參考；與老闆規則衝突時，以老闆規則為準。

- ha-dashboard-designer — inspect entities → view dashboard → layout → snapshot → screenshot loop
- home-assistant-manager — modern syntax, validate-before-apply, reload vs restart, trace verification
- ha-lovelace-taste — design tokens, no hard-coded colours, honest unavailable states
- HA_Bubble_Skill — Mushroom state colours, contrast, sections layout, symptom→cause→fix

License: CC BY 4.0. Copy it, adapt it, apply it — that is what it is for.
授權：CC BY 4.0。複製它、改寫它、套用它——這就是它的用途。
