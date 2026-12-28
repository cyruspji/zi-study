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

    # ================= band 0 · extra characters
    (0, "build", "父+巴", "爷|爸|吧|把", 1, "父 + 巴 = 爸 (father)."),
    (0, "build", "讠+吾", "话|请|语|谁", 2, "讠 + 吾 = 语 (language)."),
    (0, "build", "讠+隹", "谁|准|难|请", 0, "讠 + 隹 = 谁 (who)."),
    (0, "build", "宀+子", "学|字|家|子", 1, "宀 (roof) + 子 = 字 (character)."),
    (0, "build", "木+交", "较|交|校|样", 2, "木 + 交 = 校 (school)."),
    (0, "build", "囗+玉", "图|园|国|回", 2, "囗 (enclosure) + 玉 = 国 (country)."),
    (0, "build", "夕+口", "名|外|多|各", 0, "夕 + 口 = 名 (name)."),

    # ================= band 1 · extra characters
    (1, "build", "日+十", "早|草|昨|明", 0, "日 (sun) + 十 = 早 (early)."),
    (1, "build", "日+生", "姓|星|性|生", 1, "日 + 生 = 星 (star)."),
    (1, "build", "其+月", "朋|明|期|棋", 2, "其 + 月 = 期 (period, term)."),
    (1, "build", "广+占", "点|站|店|占", 2, "广 (shelter) + 占 = 店 (shop)."),
    (1, "build", "木+娄", "数|梯|楼|矮", 2, "木 + 娄 = 楼 (building)."),
    (1, "build", "讠+舌", "活|话|括|舌", 1, "讠 + 舌 = 话 (speech)."),

    # ================= band 2 · extra characters
    (2, "build", "门+日", "问|间|们|闻", 1, "门 + 日 = 间 (room, space)."),
    (2, "build", "走+召", "招|照|超|越", 2, "走 + 召 = 超 (to exceed), as in 超市."),
    (2, "build", "木+奇", "骑|椅|寄|奇", 1, "木 + 奇 = 椅 (chair)."),
    (2, "build", "亻+本", "休|本|体|林", 2, "亻 + 本 = 体 (body)."),
    (2, "build", "礻+见", "现|观|视|见", 2, "礻 + 见 = 视 (to look at), as in 电视."),
    (2, "build", "饣+交", "较|饺|校|饭", 1, "饣 (food) + 交 = 饺 (dumpling)."),
    (2, "build", "饣+官", "管|饭|馆|官", 2, "饣 + 官 = 馆 (hall, shop)."),

    # ================= band 3 · extra characters
    (3, "build", "阝+由", "油|邮|抽|由", 1, "阝 + 由 = 邮 (post), as in 邮局."),
    (3, "build", "覀+示", "飘|漂|票|示", 2, "覀 + 示 = 票 (ticket)."),
    (3, "build", "囗+元", "圆|元|园|国", 2, "囗 + 元 = 园 (garden, park)."),
    (3, "build", "亻+言", "言|信|语|住", 1, "亻 + 言 = 信 (letter)."),
    (3, "build", "圭+寸", "对|寸|封|街", 2, "圭 + 寸 = 封, the measure word for letters."),
    (3, "build", "纟+圣", "红|经|绿|圣", 1, "纟 + 圣 = 经, as in 已经."),

    # ================= band 4 · extra characters
    (4, "build", "辶+力", "过|边|动|力", 1, "辶 (walk) + 力 = 边 (side)."),
    (4, "build", "辶+寸", "对|近|过|寸", 2, "辶 + 寸 = 过 (to pass, to cross)."),
    (4, "build", "辶+斤", "听|斤|近|远", 2, "辶 + 斤 = 近 (near)."),
    (4, "build", "辶+元", "园|完|远|元", 2, "辶 + 元 = 远 (far)."),
    (4, "build", "木+弟", "第|梯|妹|弟", 1, "木 + 弟 = 梯 (stairs), as in 电梯."),
    (4, "build", "阝+完", "完|园|院|馆", 2, "阝 + 完 = 院 (courtyard, institution)."),
    (4, "build", "辶+甬", "痛|勇|通|用", 2, "辶 + 甬 = 通 (through), as in 交通."),

    # ================= band 5 · extra characters
    (5, "build", "火+尧", "浇|烧|绕|尧", 1, "火 (fire) + 尧 = 烧 (to burn, to have a fever)."),
    (5, "build", "口+亥", "该|孩|咳|亥", 2, "口 + 亥 = 咳 (to cough)."),
    (5, "build", "月+半", "伴|半|胖|判", 2, "月 (flesh) + 半 = 胖 (fat)."),
    (5, "build", "矢+豆", "知|豆|短|矮", 2, "矢 + 豆 = 短 (short)."),
    (5, "build", "衤+库", "库|裙|裤|被", 2, "衤 (clothing) + 库 = 裤 (trousers)."),
    (5, "build", "革+圭", "封|圭|鞋|靴", 2, "革 (leather) + 圭 = 鞋 (shoe)."),

    # ================= band 6 · extra characters
    (6, "build", "冫+令", "冷|准|令|凉", 0, "冫 (ice) + 令 = 冷 (cold)."),
    (6, "build", "冫+京", "京|谅|凉|冷", 2, "冫 + 京 = 凉 (cool)."),
    (6, "build", "执+灬", "热|熟|执|点", 0, "执 + 灬 (fire) = 热 (hot)."),
    (6, "build", "阝+月", "阳|阴|明|月", 1, "阝 + 月 = 阴 (cloudy)."),
    (6, "build", "舌+刂", "乱|话|刮|到", 2, "舌 + 刂 = 刮, as in 刮风."),
    (6, "build", "予+页", "预|顶|页|领", 0, "予 + 页 = 预, as in 预报."),
    (6, "build", "氵+显", "温|显|湿|洗", 2, "氵 + 显 = 湿 (wet)."),

    # ================= band 7 · extra characters
    (7, "build", "土+成", "城|成|地|诚", 0, "土 + 成 = 城 (city)."),
    (7, "build", "丷+天", "天|关|送|美", 1, "丷 + 天 = 关 (to close)."),
    (7, "build", "土+不", "环|不|坏|杯", 2, "土 + 不 = 坏 (broken, bad)."),
    (7, "build", "钅+失", "铁|失|银|线", 0, "钅 + 失 = 铁 (iron), as in 地铁."),
    (7, "build", "亻+叚", "段|假|报|住", 1, "亻 + 叚 = 假 (holiday; false)."),
    (7, "build", "宀+各", "各|家|客|房", 2, "宀 + 各 = 客 (guest)."),
]

# One reading for every character used above: "pinyin|english"
RADICAL_GLOSS = {
    "你": "nǐ|you (singular)", "好": "hǎo|good, well", "们": "men|(plural ending for people)",
    "妈": "mā|mother", "请": "qǐng|please; to invite", "的": "de|(possessive particle)",
    "她": "tā|she, her", "明": "míng|bright", "汉": "hàn|Chinese (language)",
    "时": "shí|time", "朋": "péng|friend", "问": "wèn|to ask", "晚": "wǎn|late, evening",
    "妹": "mèi|younger sister", "床": "chuáng|bed", "吃": "chī|to eat", "钱": "qián|money",
    "喝": "hē|to drink", "茶": "chá|tea", "吧": "ba|(suggestion particle)", "菜": "cài|dish, vegetable",
    "找": "zhǎo|to look for", "住": "zhù|to live, to stay", "咖": "kā|coffee (in 咖啡)",
    "借": "jiè|to borrow; to lend", "骑": "qí|to ride", "站": "zhàn|station; to stand",
    "辆": "liàng|(measure word for vehicles)", "课": "kè|class, lesson", "路": "lù|road, way",
    "洗": "xǐ|to wash", "泳": "yǒng|to swim", "跑": "pǎo|to run", "踢": "tī|to kick",
    "球": "qiú|ball", "房": "fáng|room, house", "层": "céng|floor, storey", "厨": "chú|kitchen",
    "厕": "cè|toilet", "病": "bìng|illness", "疼": "téng|painful", "药": "yào|medicine",
    "蓝": "lán|blue", "绿": "lǜ|green", "瘦": "shòu|thin, slim", "唱": "chàng|to sing",
    "晴": "qíng|clear, sunny", "雪": "xuě|snow", "零": "líng|zero", "红": "hóng|red",
    "读": "dú|to read aloud", "秋": "qiū|autumn", "试": "shì|to try", "暖": "nuǎn|warm",
    "海": "hǎi|sea", "树": "shù|tree", "迟": "chí|late", "银": "yín|silver",
    "照": "zhào|to shine; photograph", "想": "xiǎng|to think; to miss",
    "爸": "bà|father", "语": "yǔ|language", "谁": "shéi|who", "字": "zì|character",
    "校": "xiào|school", "国": "guó|country", "名": "míng|name", "早": "zǎo|early",
    "星": "xīng|star", "期": "qī|period, term", "店": "diàn|shop", "楼": "lóu|building, storey",
    "话": "huà|speech, words", "间": "jiān|room, space", "超": "chāo|to exceed",
    "椅": "yǐ|chair", "体": "tǐ|body", "视": "shì|to look at", "饺": "jiǎo|dumpling",
    "馆": "guǎn|hall, shop", "邮": "yóu|post", "票": "piào|ticket", "园": "yuán|garden, park",
    "信": "xìn|letter", "封": "fēng|(measure word for letters)", "经": "jīng|to pass, to undergo",
    "边": "biān|side", "过": "guò|to pass, to cross", "近": "jìn|near", "远": "yuǎn|far",
    "梯": "tī|stairs, ladder", "院": "yuàn|courtyard, institution", "通": "tōng|through, to connect",
    "烧": "shāo|to burn; to have a fever", "咳": "ké|to cough", "胖": "pàng|fat",
    "短": "duǎn|short", "裤": "kù|trousers", "鞋": "xié|shoe", "冷": "lěng|cold",
    "凉": "liáng|cool", "热": "rè|hot", "阴": "yīn|cloudy", "刮": "guā|to blow",
    "预": "yù|in advance", "湿": "shī|wet", "城": "chéng|city", "关": "guān|to close",
    "坏": "huài|broken, bad", "铁": "tiě|iron", "假": "jiǎ|holiday; false", "客": "kè|guest",
}
