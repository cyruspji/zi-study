"""Radical bank.

RADICAL rows: (band, "build" | "split", parts-or-character, "opt|opt|opt|opt", answer index, why)
  build  a = "亻+尔"  -> "Which character is built from these parts?"
  split  a = "汉"     -> "Which parts build this character?"
"""

RADICAL = [
    # ---------------- band 0 · Lessons 1-4
    (0, "build", "亻+尔", "他|你|们|好", 1, "亻 (person) + 尔 = 你."),
    (0, "build", "女+子", "好|姐|妹|妈", 0, "女 (woman) + 子 (child) = 好."),
    (0, "build", "亻+门", "问|们|门|你", 1, "亻 + 门 = 们, the plural ending for people."),
    (0, "build", "女+马", "马|吗|妈|妹", 2, "女 + 马 = 妈 (mother)."),
    (0, "build", "讠+青", "清|请|情|晴", 1, "讠 (speech) + 青 = 请."),
    (0, "build", "白+勺", "白|的|百|勺", 1, "白 + 勺 = 的, the possessive particle."),
    (0, "build", "女+也", "他|地|她|姐", 2, "女 + 也 = 她 (she)."),
    (0, "build", "日+月", "明|朋|期|用", 0, "日 (sun) + 月 (moon) = 明 (bright)."),
    (0, "split", "汉", "氵+又|讠+又|氵+叉|亻+又", 0, "汉 = 氵 (water) + 又."),

    # ---------------- band 1 · Lessons 5-7
    (1, "build", "日+寸", "对|时|村|讨", 1, "日 + 寸 = 时 (time)."),
    (1, "build", "月+月", "明|朋|用|期", 1, "Two 月 side by side make 朋 (friend)."),
    (1, "build", "门+口", "间|问|们|闻", 1, "门 + 口 = 问 (to ask)."),
    (1, "build", "日+免", "明|昨|晚|时", 2, "日 + 免 = 晚 (late, evening)."),
    (1, "build", "女+未", "姐|妹|妈|味", 1, "女 + 未 = 妹 (younger sister)."),
    (1, "split", "床", "广+木|广+本|厂+木|广+林", 0, "床 = 广 (shelter) + 木 (wood)."),

    # ---------------- band 2 · Lessons 8-11
    (2, "build", "口+乞", "吃|喝|叫|咬", 0, "口 + 乞 = 吃 (to eat)."),
    (2, "build", "钅+戋", "线|钱|银|铁", 1, "钅 (metal) + 戋 = 钱 (money)."),
    (2, "build", "口+曷", "喝|吃|唱|渴", 0, "口 + 曷 = 喝 (to drink)."),
    (2, "build", "艹+人+木", "菜|茶|草|果", 1, "艹 + 人 + 木 = 茶 (tea)."),
    (2, "build", "口+巴", "把|吧|爸|爬", 1, "口 + 巴 = 吧, the suggestion particle."),
    (2, "build", "艹+采", "茶|菜|草|采", 1, "艹 (grass) + 采 = 菜."),
    (2, "build", "扌+戈", "找|打|我|战", 0, "扌 (hand) + 戈 = 找 (to look for)."),
    (2, "build", "亻+主", "住|注|往|位", 0, "亻 + 主 = 住 (to live somewhere)."),
    (2, "split", "咖", "口+加|口+力|日+加|口+如", 0, "咖 = 口 + 加, as in 咖啡."),

    # ---------------- band 3 · Lessons 12-15
    (3, "build", "亻+昔", "惜|借|错|请", 1, "亻 + 昔 = 借 (to borrow, to lend)."),
    (3, "build", "马+奇", "寄|骑|妈|椅", 1, "马 (horse) + 奇 = 骑 (to ride)."),
    (3, "build", "立+占", "点|站|产|钻", 1, "立 + 占 = 站 (station, to stand)."),
    (3, "build", "车+两", "辆|轻|输|较", 0, "车 + 两 = 辆, the measure word for vehicles."),
    (3, "build", "讠+果", "棵|课|颗|果", 1, "讠 + 果 = 课 (lesson)."),
    (3, "split", "路", "足+各|足+合|口+各|足+名", 0, "路 = 足 + 各; 足 on the left becomes ⻊."),

    # ---------------- band 4 · Lessons 16-19
    (4, "build", "氵+先", "选|洗|澡|酒", 1, "氵 (water) + 先 = 洗 (to wash)."),
    (4, "build", "氵+永", "泳|永|冰|求", 0, "氵 + 永 = 泳, as in 游泳."),
    (4, "build", "足+包", "跑|踢|饱|炮", 0, "足 + 包 = 跑 (to run)."),
    (4, "build", "足+易", "踢|跑|场|踩", 0, "足 + 易 = 踢 (to kick)."),
    (4, "build", "王+求", "球|救|环|现", 0, "王 (jade) + 求 = 球 (ball)."),
    (4, "build", "户+方", "房|所|放|仿", 0, "户 + 方 = 房 (room, house)."),
    (4, "build", "尸+云", "屋|层|尽|局", 1, "尸 + 云 = 层 (storey, layer)."),
    (4, "split", "厨", "厂+豆+寸|广+豆+寸|厂+豆+十|厂+喜+寸", 0, "厨 = 厂 + 豆 + 寸, as in 厨房."),
    (4, "split", "厕", "厂+则|广+则|厂+贝|厂+到", 0, "厕 = 厂 + 则, as in 厕所."),

    # ---------------- band 5 · Lessons 20-23
    (5, "build", "疒+丙", "病|疼|瘦|痛", 0, "疒 (illness) + 丙 = 病."),
    (5, "build", "疒+冬", "疼|病|瘦|冷", 0, "疒 + 冬 = 疼 (to hurt)."),
    (5, "build", "艹+约", "药|菜|约|蓝", 0, "艹 + 约 = 药 (medicine)."),
    (5, "build", "艹+监", "蓝|篮|绿|盐", 0, "艹 + 监 = 蓝 (blue)."),
    (5, "build", "纟+录", "绿|红|线|绳", 0, "纟 (silk) + 录 = 绿 (green)."),
    (5, "split", "瘦", "疒+叟|疒+嫂|广+叟|疒+更", 0, "瘦 = 疒 + 叟."),

    # ---------------- band 6 · Lessons 24-26
    (6, "build", "口+昌", "唱|喝|明|尝", 0, "口 + 昌 = 唱 (to sing)."),
    (6, "build", "日+青", "清|晴|情|请", 1, "日 (sun) + 青 = 晴 (clear weather)."),
    (6, "build", "雨+彐", "雪|雷|零|雨", 0, "雨 (rain) on top + 彐 = 雪 (snow)."),
    (6, "build", "雨+令", "零|雪|雨|铃", 0, "雨 + 令 = 零 (zero)."),
    (6, "build", "纟+工", "红|绿|江|线", 0, "纟 + 工 = 红 (red)."),
    (6, "build", "讠+卖", "读|续|卖|请", 0, "讠 + 卖 = 读 (to read)."),
    (6, "build", "禾+火", "秋|种|和|炎", 0, "禾 (grain) + 火 = 秋 (autumn)."),
    (6, "build", "讠+式", "试|式|识|诗", 0, "讠 + 式 = 试 (to try)."),
    (6, "split", "暖", "日+爰|日+爱|目+爰|日+友", 0, "暖 = 日 + 爰."),

    # ---------------- band 7 · Lessons 27-28
    (7, "build", "氵+每", "海|悔|梅|洗", 0, "氵 + 每 = 海 (sea)."),
    (7, "build", "木+对", "树|村|对|林", 0, "木 + 对 = 树 (tree)."),
    (7, "build", "辶+尺", "迟|近|过|远", 0, "辶 (walk) + 尺 = 迟, as in 迟到."),
    (7, "build", "钅+艮", "银|很|根|眼", 0, "钅 + 艮 = 银 (silver), as in 银行."),
    (7, "split", "照", "日+召+灬|日+召+火|日+刀+灬|日+台+灬", 0, "照 = 日 + 召 + 灬 (the four dots of fire)."),
    (7, "split", "想", "相+心|木+目+心|相+必|目+木+心", 0, "想 = 相 + 心 (heart)."),
]
