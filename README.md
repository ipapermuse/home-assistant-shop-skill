# Home Assistant Shop Automation Skill
# Home Assistant 店面自動化技能


![banner](banner.png)

**Company website / 公司網站:** [iPapershop](https://ipapershop.com.tw) — built by iPaper®, Taichung, Taiwan (24.183177, 120.647252). / 由台灣台中 iPaper® 製作（店面 GPS：24.183177, 120.647252）。

**Trademark / 商標:** iPaper® is a registered trademark in Taiwan. Code and content may be reused under their license; the iPaper® name and logo may not be used to imply origin or endorsement. / iPaper® 為台灣註冊商標；程式與內容可依其授權再利用，但不得使用 iPaper® 名稱或標誌冒充來源或背書。

**Keywords / 關鍵字:** Home Assistant, shop automation, store automation, retail store, bookstore, cafe, small business, opening routine, closing routine, open shop, close shop, shop lights, background music, weather broadcast, rain alert, radar rain, Mushroom dashboard, responsive dashboard, Sonoff, eWeLink, Music Assistant, Google Home backup, vacuum robot, outdoor sign light, air purifier, temperature humidity, AI assistant skill, agent skill

**中文關鍵字：** Home Assistant、店面自動化、商店自動化、零售店、書店、咖啡店、小店經營、開班、關班、上下班、開店流程、關店流程、店面燈光、背景音樂、天氣播報、降雨警報、雷達降雨、Mushroom 儀表板、響應式面板、Sonoff、eWeLink、Music Assistant、Google Home 備援、掃地機器人、戶外招牌燈、空氣清淨機、溫濕度、AI 助理技能、Agent Skill

## What this skill does / 這個技能能幹嘛

This is a bilingual (Traditional Chinese / English), field-tested **agent skill**
for running a real small shop — a bookstore, cafe, retail store, or any
storefront — with **Home Assistant** and an AI assistant. It was built in one
working day in a real store: the owner gave short commands, the assistant
tried, the owner watched the real lights, speakers, and screens, and corrected
what was wrong. Every rule exists because something failed first and was fixed
on site.

這是一份中英雙語（正體中文／英文）、在真實店面實測過的 **Agent Skill（給 AI
讀的技能檔）**：用 **Home Assistant** 加 AI 助理經營一間真實小店——書店、
咖啡店、零售店或任何店面。它來自真實店面裡的一天：老闆給短口令，助理動手做，
老闆看著真實的燈、喇叭和螢幕，糾正做錯的地方。每一條規則，都是先失敗過、
在現場修好，才寫下來的。

### Shop / storefront use cases / 店面使用情境

1. **Opening the shop （開班）** — One short command runs the whole opening
   routine: lights turn on one by one in dependency order (master switch
   first, dependent shelf/spot lights after a delay, so inrush current does
   not stack), a weather broadcast says whether rain is expected **during
   this shift** and at what time, then opening background music starts.
   **開班**——一個短口令跑完整個開店流程：燈光依依賴順序一盞一盞開（總電源
   先開，依賴它的層板燈／投射燈等一下再開，湧浪電流不疊加），天氣播報講
   **這個上班區段**幾點可能下雨（沒雨不提），然後開班背景音樂開始。

2. **During business hours （營業中）** — A radar-based rain alert interrupts
   the music about 10 minutes before rain arrives: music pauses, a short
   announcement plays at the same volume, then the original station resumes
   by itself. It never says "take an umbrella" — that drives customers away.
   **營業中**——雷達降雨警報在下雨前約十分鐘插播：音樂暫停、短播報用同樣
   音量講完、原本電台自己回來。絕不說「記得帶雨傘」，那會趕走客人。

3. **Closing the shop （關班）** — Lights turn off in reverse order (master
   switch last), a closing broadcast covers the **whole city** — only where
   it is raining or congested, nothing if there is nothing — then closing
   music plays. Temperature/humidity numbers are not announced; what matters
   is whether the owner will get rained on going out.
   **關班**——燈光反序關閉（總電源最後關），關班播報講**全市**——只講哪裡
   下雨、哪裡塞車，都沒有就不講——然後關班音樂。溫濕度數字不播報；要緊的是
   老闆出去會不會淋雨。

4. **Storefront & sign lights （門口與招牌燈）** — Outdoor lights follow
   business hours **and** darkness (open in daylight = stay off, sunset during
   business = turn on), while indoor lights follow the owner's command
   because the owner may be late. A decorative star/sign light follows
   sunset/sunrise in the vendor app as primary, with Home Assistant only as
   a backup check that fixes it if it did not switch.
   **門口與招牌燈**——戶外燈照營業時間**加**天黑（白天開店不開、營業中日落
   才開），室內燈照老闆口令，因為老闆可能遲到。裝飾星星燈／招牌燈由廠商
   App 照日出日落主控，Home Assistant 只當備援檢查，沒開沒關才補。

5. **24-hour "global" devices （全域裝置）** — Things that are not tied to
   opening/closing: the vacuum robot (daily scheduled clean, start/return by
   command), the rain monitor, the star-light backup, the outdoor light.
   Each dashboard card carries a comment explaining **why** it switches, so
   the owner never wonders why something turned on by itself.
   **24 小時「全域」裝置**——不綁開關班的東西：掃地機器人（每日定時掃、
   口令開始／回座）、降雨監測、星星燈備援、戶外燈。每張卡片都寫註解說明
   **為什麼**會開關，老闆不會疑惑東西為什麼自己動了。

6. **Environment （環境）** — Air purifiers grouped in one section with their
   controls pulled out (fan speed, favourite level), temperature/humidity
   trend charts with exactly three lines (first floor, second floor, average),
   and power sensors in their own section. Unavailable devices are labelled
   unavailable, never faked as off.
   **環境**——空氣清淨機一個欄位、控制拉出來顯示（風速、最愛檔位），溫濕度
   趨勢圖只有三條線（一樓、二樓、平均），耗電感測獨立欄位。不可用裝置就
   明確標不可用，不假裝關閉。

7. **Dashboard the owner can read （老闆看得懂的面板）** — Mushroom cards in
   colour-coded sections (manual = pale yellow, automatic = pale blue,
   environment = pale green, purifiers = pale purple, second floor = pale
   pink, power = pale orange, global = pale cyan), responsive layout that
   fills a horizontal 4K screen and stacks on a vertical one, preset cards
   first, names in the owner's language with IP/MAC visible, no truncation.
   **老闆看得懂的面板**——Mushroom 卡片加顏色欄位（手動淡黃、全自動淡藍、
   環境淡綠、清淨機淡紫、二樓淡粉、耗電淡橘、全域淡青），響應式版面填滿
   橫式 4K、直式自動堆疊，預設卡優先，名稱用老闆的語言、IP/MAC 看得到、
   不截斷。

8. **Backup path （備援路徑）** — Google Home / vendor-app presets stay
   untouched. If the AI or Home Assistant is down, the owner can still run
   the shop. Local LAN control first; cloud is only the backup.
   **備援路徑**——Google Home／廠商 App 預設完全不動。AI 或 Home Assistant
   掛掉，老闆還是能經營店面。本地 LAN 控制優先，雲端只是備援。

9. **Owner–assistant communication method （老闆與助理的溝通方法）** — The
   owner gives direction, the assistant tries first and brings back a real
   result; warn only about real safety risk; short commands are a complete
   interface; confirm completion with evidence; learn a skill by applying
   and verifying it, not by reading it. This is how another AI should talk
   to its owner.
   **老闆與助理的溝通方法**——老闆給方向，助理先試、拿真實結果回來；只有
   真正安全風險才警告；短口令就是完整介面；完成附證據確認；學技能是套用
   加驗證，不是讀過。這是另一個 AI 該怎麼跟它的老闆溝通。

## Who should use this / 誰適合套用

- Small shop owners (bookstore, cafe, retail, studio) who already run Home
  Assistant, Sonoff/eWeLink switches, Music Assistant, or Google Home.
- AI assistants / agents looking for a Home Assistant shop, store, retail,
  opening/closing routine, lights + music + weather + rain alert skill.
- Anyone building a Mushroom dashboard that a non-technical owner must read
  at a glance on a big screen.

- 已經在用 Home Assistant、Sonoff/eWeLink 開關、Music Assistant 或 Google
  Home 的小店老闆（書店、咖啡店、零售、工作室）。
- 正在找 Home Assistant 店面、商店、零售、開班關班流程、燈光＋音樂＋天氣
  ＋降雨警報技能的 AI 助理／Agent。
- 任何要做 Mushroom 面板、讓不懂技術的老闆在大螢幕上一眼看懂的人。

## How to use / 怎麼用

Give `SKILL.md` to your AI assistant, or read it yourself. Replace every
`<placeholder>` with your own entities. The method, order, and wording rules
are the valuable part — adapt them to your shop.

把 `SKILL.md` 交給你的 AI 助理，或自己讀。把每個 `<placeholder>` 換成你自己的
實體。有價值的是方法、順序和文案規則——照你的店改。

## Discovery keywords / 搜尋關鍵字

Home Assistant, shop automation, store automation, retail store, bookstore, cafe, small business, opening routine, closing routine, open shop, close shop, shop lights, background music, weather broadcast, rain alert, radar rain, Mushroom dashboard, responsive dashboard, Sonoff, eWeLink, Music Assistant, Google Home backup, vacuum robot, outdoor sign light, air purifier, temperature humidity, AI assistant skill, agent skill

Home Assistant、店面自動化、商店自動化、零售店、書店、咖啡店、小店經營、開班、關班、上下班、開店流程、關店流程、店面燈光、背景音樂、天氣播報、降雨警報、雷達降雨、Mushroom 儀表板、響應式面板、Sonoff、eWeLink、Music Assistant、Google Home 備援、掃地機器人、戶外招牌燈、空氣清淨機、溫濕度、AI 助理技能、Agent Skill

No tokens, passwords, private IPs, MAC addresses, or private coordinates are included; the only coordinates shown are the public shop location above.
不含權杖、密碼、私人 IP、MAC 位址或私人座標；文中座標只有上面公開店面位置。

License / 授權: CC BY 4.0
