> 📊 **free trading signals — daily picks** · [daily picks](https://194-242-56-10.sslip.io/m/gh)

# 🐟 大肥鱼 · Bilibili AI Auto-Commenter

A small GUI tool for auto-commenting on Bilibili: it randomly browses homepage recommendations → has DeepSeek write a comment that sounds human → posts it. Along the way it also picks up the **@** mentions and **comment replies** addressed to you in the message center and answers a few of them.

- Change every setting in the UI — **no need to touch `.env`**
- **QR-code login** grabs your cookies automatically (or paste them by hand)
- **Three run modes**: full auto / reply only / comment only — reply only means "never comment on your own initiative, just answer @s and replies"
- Local JSON dedup: BVs you've already commented on are skipped, messages you've already replied to aren't answered again
- A random wait before every action, a daily cap, and an immediate shutdown on a 412 rate-limit
- **One-click comment**: paste a BV number and the AI comments on that video right away
- **Preset comments fire on a probability**: `{owner}` / `{up}` / `{title}` / `{section}` placeholders; only on a hit is the text handed to the AI to rewrite — never copied verbatim
- **Comments can carry a meme**: images in `meme/` use their filename as a mood tag, and one is picked by probability and posted along with the comment
- **No slang invented from scratch**: the colloquial dictionary is only fed to the AI when the other person used it first; comments never introduce slang on their own
- **Three separate lanes**: comments, @s/replies and DMs each have their own pacing and quota
- **Owner feature**: when asked "who is your owner" it actually @s you, and your own messages get priority
- **Iconed UI**: overview cards at the top plus icons on buttons and tabs (RemixIcon pre-rendered to static PNGs — no new library needed at runtime)
- Packaged as a single-file exe — hand it to someone and they just double-click

> ⚠️ Auto-commenting violates Bilibili's terms of service and puts your account at risk of restrictions. Judge for yourself, and keep it small-scale on your own account.

Author: **余子与余**　Group chat: **1126991500**

---

## Download

No Python needed — just grab the packaged build:

**[⬇️ Download from Releases](https://github.com/Eule-Lawrence/BiliFish/releases/latest)**

| System | File | Notes |
|---|---|---|
| Windows 10/11 (64-bit) | `BiliFish.exe` | Double-click to run; SmartScreen may block it the first time — click "More info → Run anyway" |
| macOS (Apple silicon M1~M4) | `BiliFish-macos-arm64.zip` | Unzip, then right-click → Open |
| macOS (Intel) | `BiliFish-macos-x86_64.zip` | Same as above |

Config, logs and dedup records all live on your machine (on Windows under `%APPDATA%\BiliFish`, on macOS under
`~/Library/Application Support/BiliFish`) — they don't travel with the package.

---

## Screenshots

**Main window**: a light-blue water surface up top with a round avatar; when the window is wide enough (≥1150px) a character panel appears on the right.

![Main window](docs/screenshot-main.png)

**QR-code login**: click "扫码登录" and a QR code pops up — scan it with the Bilibili mobile app and confirm, and the cookie fills itself in.

![QR-code login](docs/screenshot-login.png)

**Closing the window doesn't quit (Windows only)**: clicking the × in the corner just tucks the app into the system tray and it keeps running in the background (right-click the tray icon to quit). Double-click the tray icon to bring the window back. macOS doesn't use a tray — × quits.

**No double-launching**: if one copy is already running, double-clicking the exe just brings its existing window to the front and the second process exits immediately (so two instances never comment at once or overwrite each other's dedup records).

---

## Quick start

### Option 1: Use the packaged build

**Windows**: double-click `dist\windows\大肥鱼.exe`
**macOS**: drag `dist/mac/大肥鱼.app` into Applications, then right-click → Open (Gatekeeper blocks it the first time)

1. Double-click to open
2. Click "扫码登录" and scan the code with the Bilibili mobile app, then confirm
3. Enter your DeepSeek API key (get one at [platform.deepseek.com](https://platform.deepseek.com))
4. "保存设置" → "测试登录" → "测试 AI"
5. Tick "演练模式", run one round to see how it goes, then untick it and run for real

### Option 2: Run from source

```bat
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

Or from the command line:

```bat
python main.py --login      :: QR login, writes the cookie into the config
python main.py --cli        :: run one round headless
python main.py --cli --loop :: run headless, continuously
python main.py --selftest   :: environment self-check
```

---

## Run modes: full auto / reply only / comment only

At the top of "运行设置" in the UI there's a "运行模式" group with three choices:

| Mode | Posts new comments? | Answers @s / comment replies? |
|---|---|---|
| Full auto (default) | Yes | Yes |
| **Reply only** | **No** | **Yes** |
| Comment only | Yes | No |

"Reply only" is the one you're after: the bot doesn't browse videos or post new comments — it just watches the message center, and **when someone @s you or replies to one of your comments, it answers that one**. DMs still follow the "reply to DMs" switch, and the manual "一键评论" button still works too (that's a one-off manual action, not auto-commenting).

Switching takes effect immediately on the top cards and in the UI text, and is written to `run_mode` in `config.json` when you save:

```json
{ "run_mode": "reply_only" }
```

Older configs with `comment_enabled` / `reply_enabled` are converted to the matching mode automatically — no manual edits needed.

> Polling is still governed by "message interval" (default: one round every 10 minutes). Lower the interval if you want faster replies, but not too low — every message fetch is also subject to the delay and the daily cap.

---

## What you can change in the UI

| Group | Setting | Notes |
|---|---|---|
| Run mode | Full auto / Reply only / Comment only | See the previous section |
| Bilibili account | SESSDATA / bili_jct / buvid3 / DedeUserID | Filled in automatically after QR login; you can also paste browser cookies |
| DeepSeek | API key, model, base URL, temperature, max length | Model defaults to `deepseek-chat` |
| Run parameters | Daily cap, videos per round, replies per round, delay range, loop interval | Comments and replies share the daily cap |
| Video source | Homepage recommendations / Trending / Ranking / Search keyword / Mixed | Where videos come from, see below |
| Search keyword | e.g. "猫" "原神" "编程" | Only used when the source is "Search keyword"; leave it blank to fall back to homepage recommendations |
| Reply freshness | Only reply to messages from the last N days | Default 3 days, 0 = no limit |
| Comment / message interval | The two lanes run separately | Default 30 minutes for comments, 10 for messages |
| Replies per person/day | How many times the same person can be answered in a day | Default 3, 0 = no limit |
| DMs | Reply-to-DM switch + daily cap + poll interval | Off by default; DMs are counted separately and don't eat the quota, but they also stop once the comment quota is used up |
| Theme | Sea salt blue / Sakura pink / Mint green / Warm sand | Each comes with its own character art |
| Reference top comments | Look at the video's 5 top-voted comments before commenting | On by default; costs 1 extra request per video |
| Reference subtitles | Take the first 600 characters of CC/AI subtitles when available | Off by default; low hit rate and 1–2 extra requests |
| Preset comment probability | Chance that a comment goes through the preset path | Default 30%, 0 = never; one independent roll per comment |
| Meme probability | Chance that a comment carries an image | Default 20%, 0 = off |
| 表情包目录 | `meme/` 文件夹 | 文件名 = 情绪，点「打开表情包文件夹」直达 |
| 开关 | 参考热评 / 参考字幕 / 回复私信 / 演练模式 / 循环运行 | 演练模式只生成不发送 |
| 人设 | 评论 Prompt、回复 Prompt | 可随时改，改完立刻生效 |
| 评论预设 | 可写 `{owner}` 等占位符的模板 | 一行一条，命中时 AI 只学句式不照抄，见下面「预制评论」 |
| 口语/网络用语 | 「词=意思」的词典 | 例如 何意味=不知道对方的话有什么意义 |
| 一键评论 | 输入 BV 号 / 视频链接 | 立刻对那条视频评一条，同样受每日上限和去重约束 |

还有几个参数界面没开放，只能手改 `config.json`：`fail_stop_after`（同一条消息连续失败几次放弃，默认 3）、
`max_dm_per_round`（每轮最多回几条私信）、`dm_prompt`（私信的 Prompt）。

配置文件、日志、去重记录都在 `%APPDATA%\BiliFish\`，点界面右下角「打开数据目录」就能看到：

```
%APPDATA%\BiliFish\
├─ config.json        # 所有设置（含 Cookie 和 API Key，注意别外传）
├─ state.json         # 评论过的 BV、回复过的消息、每日计数
├─ login_qrcode.png   # 最近一次扫码的二维码
└─ logs\
   ├─ bot-20261018.log
   └─ inbox_raw.jsonl # 解析不出来的消息原文（排查用）
```

---

## 目录结构

```
b站自动评论/
├─ main.py           入口（GUI / CLI / 扫码登录 / 自检）
├─ gui.py            Tkinter 界面 + 系统托盘
├─ runner.py         调度：评论一轮 + 回复一轮 + 私信
├─ bili_client.py    B站接口封装（视频来源 / 详情 / 热评 / 字幕 / 发评论 / 带图 / 消息）
├─ llm_client.py     DeepSeek 调用 + 文案清洗
├─ presets.py        预制评论模板：占位符解析、渲染、按概率抽取
├─ memes.py          表情包：扫描 meme/、按文件名归情绪、按概率抽取
├─ login.py          扫码登录 / Cookie 解析
├─ storage.py        去重与每日计数的本地 JSON
├─ risk.py           风控识别 + 随机延迟
├─ config.py         配置与路径（Win/mac 自动选目录）
├─ themes.py         4 套浅色主题（配色 + 头部背景 + 立绘 + 卡片/强调色）
├─ icons.py          运行时图标：把 assets/icons 的 PNG 按尺寸/颜色染色并缓存
├─ platform_utils.py 平台差异：字体/主题/打开文件/单实例/托盘
├─ logutil.py        日志
├─ build.py          打包入口（按系统分派）
├─ build_windows.py  → dist/windows/大肥鱼.exe
├─ build_mac.py      → dist/mac/大肥鱼.app
├─ BiliFish.spec     PyInstaller 生成的 spec（本地产物，`.gitignore` 里忽略）
├─ tools/gen_icons.py    构建期工具：把 RemixIcon 的 SVG 渲染成 assets/icons/*.png（需要 Edge）
├─ assets/theme_*.png    顶部背景（每套主题一张）
├─ assets/panel_*.png    右侧立绘面板（宽窗口才显示，每套主题一张）
├─ assets/avatar.png     圆形头像
├─ assets/icons/*.png    界面图标（24 个，白色 + alpha，运行时染色；随 assets 一起打包）
├─ meme/                 表情包（自己往里放图，文件名 = 情绪；见「表情包」一节）
├─ docs/                 界面截图
├─ .github/workflows/build.yml   CI：Windows + macOS 打包
├─ icon.ico          窗口 / 托盘 / exe 图标
└─ requirements.txt
```

界面图标来自 [Remix Icon](https://remixicon.com)（Remix Icon License v1.0，可自由用于商业项目，
只要不是把图标本身当商品卖）。运行时只读 PNG，不依赖任何 SVG 库。

---

## 回复是怎么工作的

每一轮发完评论（「仅回复」模式没有这一步），程序还会查一次消息中心：

- `session.get_at()` → 谁 **@** 了我
- `session.get_replies()` → 谁 **回复了我的评论**

跳过自己的消息、已经回过的消息、超过「回复时效」的旧消息，剩下的让 DeepSeek 生成一句，
再用 `send_comment(root=对方评论ID)` 回到对方那条下面。回过的消息记在 `state.json` 里，不会重复回。

- **@ 我的** 和 **回复我的** 都会处理；消息里没带 rpid 时，会去视频最新评论里按「同一个人 + 同样内容」找一次。
- 主人的消息排在最前面。
- @ 消息只处理视频评论（`business_id=1`），动态/专栏里的 @ 暂时跳过。

⚠️ 程序没开的时候不会回。想及时回复就勾上「循环运行」（比如 30 分钟一轮）。

## 视频从哪来

| 来源 | 说明 | 随机性 |
|---|---|---|
| 首页推荐 | B站按你账号兴趣推的 rcmd 流 | 在推荐批次里随机 |
| 热门榜 | 全站热门（`hot.get_hot_videos`） | 在全站热门里随机 |
| 搜索关键词 | `search.search_by_type` 搜出来的结果 | 在搜索结果里随机；不填关键词就退回首页推荐 |
| 排行榜 | 三天榜 100 条（`rank.get_rank`） | 在榜单里随机 |
| 混合 | 每轮随机挑上面一个源 | 最分散 |

所有来源都会先过滤掉直播、番剧、课程、广告和已经评论过的，再 `shuffle` 取前 N 个。
所以是「**在某个池子里随机**」，不是全站完全随机——真正的随机 aid 探测基本都打不开或没有评论区。

---

## 主人功能

在「主人 UID」里填你自己的 B站 UID（个人空间 `space.bilibili.com/123456` 里的那串数字）：

- 有人问「你主人是谁 / 谁在管你 / 背后是谁」，回复里会真的 `@你`——不是纯文字，
  发请求时带了 `at_name_to_mid`，对方能收到 @ 通知；
- 你自己的号来 @ 或评论，会**排在队首**优先回，语气也更亲近；
- 预制评论里写 `{owner}`，写出来的评论也会真的 @ 你（见下面「预制评论」）；
- 不填就关闭这个功能，被问起时它会说自己是野生的。

实现细节：昵称是先按 UID 查出来的（`user.User(uid).get_user_info()`），因为 `at_name_to_mid`
必须用「@昵称」+ `{"昵称": UID}` 的映射；`bilibili-api` 的 `send_comment` 没暴露这个字段，
所以带 @ 的那次请求在 [bili_client.py](bili_client.py) 里自己拼，普通回复仍然走库。

> ⚠️ 如果机器人就跑在你自己这个大号上，别填（@ 自己很怪）。
> ⚠️ `at_name_to_mid` 不在官方文档的公开字段表里，是社区通行做法；没登录态我没法替你验证，
> 第一次跑请看一眼实际评论里 @ 有没有变蓝。

---

## 它怎么知道视频内容

**它看不到画面，只读文字。** 默认喂给 DeepSeek 的只有：

```text
视频标题 / 视频简介（前 400 字）/ UP主 / 分区 / 播放量
```

这对“网感短评”够用，但简介为空时容易写出放之四海皆准的废话。所以有两个可选增强：

| 开关 | 拿什么 | 做法 | 代价 |
|---|---|---|---|
| 参考热评（默认开） | 这个视频的前 5 条高赞评论 | `comment.get_comments(order=LIKE)` | 每个视频 +1 次请求 |
| 参考字幕（默认关） | CC / AI 字幕前 600 字 | `Video.get_subtitle(cid)` + 取 `subtitle_url` 的 JSON | +1~2 次请求，大部分视频没字幕 |

加进 prompt 后大概长这样：

```text
视频标题：班长的心脏有多大？卡壳处理真是这样吗？
视频简介：…
热评参考（帮你理解大家在聊什么，别照抄、别复读）：
- 小时候看觉得没啥，真当过安全员就感觉班长反应还是慢了…
- 晚上的班长
字幕片段（自动生成，可能有错字，只用来理解内容）：
…
```

两个开关都关掉时，行为和最早一样，只看标题+简介，最省请求。

> 顺带一提：浏览器自动化（Playwright 之类的 MCP 工具）看起来能“打开视频看”，
> 本质也只是抓 DOM 文本 + 截一张图，并不会真的理解 30 分钟的视频；
> 对 B站 来说，直接调接口拿热评/字幕比开浏览器更稳、更省资源。

---

## 预制评论：按概率触发 + 占位符

「人设提示词」页的「评论预设」一行一条，可以写占位符：

| 占位符 | 换成什么 |
|---|---|
| `{owner}` | 主人（变成真的 @昵称，对方能收到提醒；没填「主人 UID」时降级成「我主人」） |
| `{up}` | UP主昵称 |
| `{title}` | 视频标题（超过 30 字截断） |
| `{section}` | 分区名，例如「生活区」 |

写起来像这样：

```text
{owner}你来看看这个视频！
{up}这期拍得也太顶了，蹲个后续
{title}，我先码住慢慢看
{section}也能整这种活啊
```

它怎么用：

1. 每条评论都按「预制评论概率」（默认 30%）**独立**掷一次骰子；
2. 命中才随机挑一条（不会连着抽到同一条），交给 DeepSeek 当「路子」—— 只学句式和语气，
   结合当前视频改写成自己的话，**不照抄**；
3. 没命中就完全不把预制评论喂给模型，让它自由发挥，避免条条都一个味儿；
4. `{owner}` 喂给模型时写成 `@主人` 这个记号，发出去之前换成真实昵称，
   并带上 `at_name_to_mid`，所以对方收到的是真的 @ 通知；
5. 写错的占位符（比如 `{name}`）会原样发出去，日志里有 `预制评论命中｜…` 可以对照。

> 老写法 `@主人 你来看看这个视频` 仍然兼容，等价于 `{owner}你来看看这个视频`。

## 表情包（带图评论）

把图片丢进 `meme/`，**文件名就是情绪标签**。界面「人设提示词」页有「打开表情包文件夹」直达。

```text
meme/开心.png
meme/生气_2.jpg
meme/哈哈哈.gif
```

- 支持 png / jpg / jpeg / webp / gif / bmp；同一个情绪可以放多张，用 `开心_1`、`开心(2)` 这类
  序号区分，程序会把它们归到「开心」再随机挑一张；
- 每条评论按「表情包概率」（默认 20%）独立掷骰子，命中才带图；
- 图片先传到 B站图床（`x/dynamic/feed/draw/upload_bfs`），再以 `pictures` 字段跟着评论发出去；
- 账号发不了图、或者图片本身有问题时，这条会**自动退回纯文字**，日志里写明原因，不会卡住整轮；
- `meme/` 可以放在 exe 旁边（源码运行时就是项目目录），也可以放 `%APPDATA%\BiliFish\meme`；
- 文件夹里没有图片时，这个功能自动跳过，不影响正常评论。

> B站对评论发图可能有等级/权限限制。第一次用建议先开「演练模式」看一眼，
> 或者拿一条不重要的视频点「立即评论」试试，成功后再放开门槛。

---

## 风控与安全

**程序里的硬性规则：**

1. 全程串行，绝不并发请求；
2. 每个动作前随机等 `15~45` 秒（可改）；
3. 每天最多 `20` 条（可改），评论和回复共用；
4. 发成功才写去重记录，失败不会误标；
5. 识别到 `412`（HTTP）/ `-412`、`-352`、`-509`（接口 code）→ 打印原因并**立即停机**，不原地重试。

**被风控了怎么办：**

1. 关掉程序，隔 6~24 小时再试；
2. 用浏览器正常刷几分钟 B站，有验证码就过一下；
3. 延迟调到 60~120 秒，每日上限降到 5；
4. Cookie 太旧就重新扫码登录。

---

## 打包（两个平台分开）

PyInstaller **不能交叉编译**：Windows 的 exe 只能在 Windows 上打，mac 的 .app 只能在 Mac 上打。
两边跑同一个入口，产物各进各的文件夹：

| 系统 | 命令 | 产物 |
|---|---|---|
| Windows | `.venv\Scripts\python.exe build.py` | `dist/windows/大肥鱼.exe` |
| macOS | `.venv/bin/python build.py` | `dist/mac/大肥鱼.app` |

打包耗时 2~5 分钟，单文件约 40~60 MB。PyInstaller 已配置好：

- `--collect-data bilibili_api`：把库内置的接口 JSON 打进去（缺了会启动就报错）
- `--hidden-import bilibili_api.clients.HTTPXClient`：这个客户端是动态导入的，静态分析扫不到
- `--windowed`：不显示黑框；日志写到 `%APPDATA%\BiliFish\logs\`

打包后想排查环境问题，可以命令行运行：

```bat
set BILIFISH_NO_DIALOG=1
大肥鱼.exe --selftest
```

结果写在 `%APPDATA%\BiliFish\logs\selftest.log`。

### 发给别人

只需要发 `dist\大肥鱼.exe` 这一个文件。对方双击后：

1. 扫码登录自己的号（Cookie 存在他自己的电脑上，互不影响）；
2. 填他自己的 DeepSeek Key；
3. 建议先开演练模式跑一轮。

两个常见拦路虎：

- **Windows 提示"已保护你的电脑"**：点「更多信息」→「仍要运行」。没有代码签名的 exe 都会这样。
- **杀毒软件误报**：PyInstaller 打包的 exe 偶尔会被误判，加白名单即可；不放心可以自己用源码跑。

---

## 一键评论

「运行设置」右上角有一栏「一键评论」：粘 BV 号（或整条视频链接）→ 点「立即评论」。

- 会现拉这条视频的标题、简介、热评（和字幕，如果开了），生成一条评论发出去；
- 同样按概率走预制评论、按概率带表情包，跟自动评论是一套逻辑；
- 受「每日上限」限制，评过的会写进去重记录，不会评第二次；
- 开着「演练模式」时只生成、不发送（弹窗里会写「带表情包：xxx」但不会真的上传）。
- 机器人正在跑的时候按钮不可用，先停止。

## 常见问题

**Q：为什么跑完一轮（大概半小时）就自己停了？**
没勾「循环运行」。一轮 = 看 15 个视频 + 回消息，延迟 15~45 秒，所以一轮就要二三十分钟；
勾上「循环运行」才会一轮接一轮地跑。新版本默认是勾上的。

**Q：为什么不回复别人的追评？**
v1.0.1 修好了：`bilibili-api` 的 `session.get_replies()` 会传 `id=None`，实测返回空数据，
现在直接请求 `/x/msgfeed/reply`，能正常拿到回复列表。

**Q：扫码后提示「已确认登录，但没换到 Cookie」**
2025 年底 B站 把扫码登录改成了两步：poll 只给一个 `ticket`，还要再访问一次 crossDomain
才会用 `Set-Cookie` 下发真正的 Cookie。程序已经适配了这个新流程（旧流程也兼容）；
如果还遇到，用「从剪贴板导入 Cookie」兜底：浏览器登录 B站 → F12 → Application → Cookies
→ 复制整段，回到程序点「从剪贴板导入 Cookie」。

**Q：点「测试登录」报 -101 / 账号未登录**
Cookie 失效了，重新扫码登录。

**Q：点「测试 AI」报 401**
API Key 填错或被删了，去 DeepSeek 控制台重新生成。

**Q：点「测试 AI」连不上**
开了代理的话确认代理可用；也可以在设置里把 Base URL 换成可访问的中转地址。

**Q：推荐列表是空的**
账号太新、或者当前 IP 被风控。先手动刷一会儿 B站，隔天再试。

**Q：回复消息没内容 / 回错人**
消息中心返回的字段偶尔会变，程序会把解析不出来的原始消息写到
`%APPDATA%\BiliFish\logs\inbox_raw.jsonl`，把它发出来就能修。

**Q：预制评论怎么没生效？**
概率是「每条评论」独立掷的，默认 30%，0 = 不用。日志里出现 `预制评论命中｜…` 才说明这次用上了，
没命中就完全不喂给模型。另外只有发评论会走预制评论，回 @ / 回评论不走。

**Q：表情包没带出去？**
先看日志：`表情包命中｜开心.png（情绪：开心）` 表示抽中了；如果紧跟着
`带表情包发送失败（…），这条改成纯文字再发一次`，说明账号发不了图、或者这张图被图床拒了。
换张更小的 png/jpg 再试，或者把「表情包概率」调低。

**Q：预制评论里的 `{owner}` 没变成 @？**
需要先在「主人 UID」里填你的 B站 UID；没填会降级成「我主人」纯文字。
如果填了还不行，看日志有没有「预制评论要求 @主人，但模型没保留 @主人」，那是模型把记号改掉了，重跑一条即可。

**Q：选了「仅回复」，为什么一条新评论都不发？**
这是「仅回复」的正常表现：它只处理别人 @ 你和回复你的评论，不主动找视频评。
顶部第一张卡片会显示当前模式；想让它重新评论就把模式切回「全自动」。
手动点「一键评论」不受影响，照常能发。

**Q：仅回复模式下会不会漏消息？**
程序按「消息间隔」（默认 10 分钟）拉一次消息中心，每次拉到的都会处理、并写进去重记录；
程序没开着的时候当然不会回，想及时回就勾上「循环运行」并把间隔调小。

**Q：exe 启动很慢**
单文件版每次启动都要解压，等 3~10 秒是正常的。想要秒开可以改成 `--onedir`（build.py 里去掉 `--onefile`）。


---

### 📡 Follow

free trading signals — daily picks → https://194-242-56-10.sslip.io/m/gh
