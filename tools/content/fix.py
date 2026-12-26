"""Find-the-mistake bank.

WORD rows: (band, "tok|tok|*wrong|tok...", "fix|fix|fix", answer index, why)
SWAP rows: (band, "tok|*a|*b|tok...", why)
The * marks the token that is wrong (word rows) or the two tokens to swap (swap rows),
so no index has to be counted by hand. Punctuation stays glued to the word before it.
"""

WORD_RAW = [
    # ================= band 0 · Lessons 1-4
    (0, "我|有|一个|姐姐，|她|*是|中国|学习|汉语。",
     "在|也|都", 0, "在 marks the place: 她在中国学习汉语。"),
    (0, "这|本|词典|是|我|姐姐|*得。",
     "的|地|和", 0, "The possessive particle is 的, never 得."),
    (0, "我们|班|有|二十|个|学生，|他们|*很|是|中国人。",
     "都|太|也", 0, "都 goes before 是: 他们都是中国人."),
    (0, "我|的|爸爸|是|大夫，|我|的|妈妈|是|老师，|我|*都|是|学生。",
     "也|还|很", 0, "也 = also; 都 only works with a plural subject."),
    (0, "请问|你|叫|什么|名字？|你|是|*那|国人？",
     "哪|什么|谁", 0, "哪国人 = which country's person."),
    (0, "我|有|两|个|妹妹，|*他们|都|是|学生。",
     "她们|他们|她", 0, "Two sisters are 她们, not 他们."),
    (0, "你们|学校|*是|多少|个|学生？",
     "有|在|和", 0, "有 states how many there are."),
    (0, "他|*没|是|法国人，|他|是|日本人。",
     "不|无|别", 0, "Negate 是 with 不: 他不是法国人."),
    (0, "这个|班|的|学生|都|学|汉语，|他们|的|老师|*很|学|汉语。",
     "也|再|太", 0, "Use 也 for 'also'; 很 cannot come before 学."),
    (0, "我|的|名字|叫|王明，|我|是|北京大学|*了|学生。",
     "的|地|得", 0, "The link between two nouns is 的: 大学的学生."),

    # ================= band 1 · Lessons 5-7
    (1, "现在|是|下午|三|*号，|我们|四点|去|上课。",
     "点|分|层", 0, "Days use 号; clock time uses 点."),
    (1, "今天|是|九月|二十三|*点，|星期|四。",
     "号|分|日", 0, "A date takes 号 (or 日), not 点."),
    (1, "我|*得|宿舍|在|六楼，|你|的|呢？",
     "的|地|了", 0, "我得的宿舍 is wrong; possession needs 的."),
    (1, "请问，|附近|有|书店|*呢？",
     "吗|吧|的", 0, "Yes/no questions end with 吗."),
    (1, "你|家|有|*多少|口|人？",
     "几|什么|哪", 0, "几口人 asks how many people are in the family."),
    (1, "我|的|生日|是|一月|十二|*点，|星期五。",
     "号|分|刻", 0, "12 January = 一月十二号."),
    (1, "他|每天|上午|都|*是|学校|上课，|下午|在家|学习。",
     "在|从|离", 0, "在 marks the place before the verb."),
    (1, "这个|书店|*很|小|了，|我|要|去|那个|大|的。",
     "太|最|非", 0, "太 … 了: 太小了."),
    (1, "现在|是|上午|八点，|我|和|同学|*一共|去|上课。",
     "一起|一直|一样", 0, "一起 = together; 一共 = in total."),
    (1, "我们|学校|有|*二|个|食堂，|一个|书店。",
     "两|几|多", 0, "Before a measure word use 两, not 二."),

    # ================= band 2 · Lessons 8-11
    (2, "这个|西瓜|*很|大|了，|我|不|买。",
     "太|最|非", 0, "太 … 了 expresses 'too …'."),
    (2, "你|要|茶|*或者|咖啡？",
     "还是|和|跟", 0, "In a question use 还是: 你要茶还是咖啡？"),
    (2, "我|想|喝|*一点|茶，|不|想|喝|咖啡。",
     "一点儿|有点儿|一下儿", 0, "一点儿 comes before the noun: 喝一点儿茶."),
    (2, "这个|字|*怎么样|写？|你|能|教|我|吗？",
     "怎么|什么|哪", 0, "怎么 asks 'how' before a verb."),
    (2, "这|本|书|两块，|那|本|三块，|*一起|五块。",
     "一共|一直|一样", 0, "一共 adds things up."),
    (2, "我|的|身体|*有点儿|好|了，|谢谢|你。",
     "一点儿|一下儿|一起", 0, "好一点儿了 = a little better."),
    (2, "我|的|妈妈|是|老师，|*他|在|学校|工作。",
     "她|他|它", 0, "She is 她."),
    (2, "他|的|汉语|说|*的|很|好。",
     "得|的|地", 0, "Verb + 得 + how well: 说得很好."),
    (2, "我|不|*很|喜欢|喝|咖啡，|我|喜欢|喝|茶。",
     "太|最|更", 0, "不太喜欢 = don't really like."),
    (2, "他|买|了|*二|斤|苹果|和|三|个|面包。",
     "两|几|多", 0, "Before a measure word use 两斤, not 二斤."),

    # ================= band 3 · Lessons 12-15
    (3, "我|每天|从|七点|*在|八点|在|图书馆|复习|汉语。",
     "到|在|从", 0, "从 … 到 … pairs the start and the end."),
    (3, "他|每|星期|*也|去|公园|跑步。",
     "都|又|还", 0, "每 … 都 … is the fixed pair."),
    (3, "我|想|跟|同学|*一共|去|公园|玩儿。",
     "一起|一直|一样", 0, "一起 = together."),
    (3, "晚上|我|复习|语法|*还是|写|汉字。",
     "或者|还是|和", 0, "Statements join options with 或者."),
    (3, "这|是|我|*二|次|来|中国。",
     "第二|二|两", 0, "The second time is 第二次."),
    (3, "我|昨天|去|邮局|寄|了|三|*本|信。",
     "封|本|张", 0, "Letters are counted with 封."),
    (3, "学校|门口|有|三|*个|出租车。",
     "辆|个|条", 0, "Vehicles take 辆."),
    (3, "他|昨天|*不|来|上课，|因为|他|去|医院|了。",
     "没|不|无", 0, "A past action is negated with 没."),
    (3, "这|本|书|是|我|从|图书馆|借|*了。",
     "的|了|着", 0, "是 … 的 frames the whole past event."),
    (3, "他|*把|我|一样|，|都|是|这个|学校|的|学生。",
     "跟|比|离", 0, "跟 … 一样 = the same as."),

    # ================= band 4 · Lessons 16-19
    (4, "我|家|离|学校|*比|近，|走路|五分钟。",
     "很|比|太", 0, "离 … 很近 describes distance; 比 is for comparisons."),
    (4, "今天|的|天气|比|昨天|*很|冷。",
     "更|很|太", 0, "比 … 更 …; 很 never follows 比."),
    (4, "一直|*到|前|走，|到|了|路口|再|往左|拐。",
     "往|到|从", 0, "往 + direction + verb: 往前走."),
    (4, "你|先|洗|澡，|*以后|去|睡觉。",
     "然后|以后|后来", 0, "先 … 然后 … gives the order."),
    (4, "我|没有|去|过|长城，|*所以|我|去|过|上海。",
     "但是|所以|因为", 0, "The two clauses contrast, so 但是."),
    (4, "妈妈|*把|我|放学|以后|去|买|饭。",
     "让|把|被", 0, "让 + person + verb = ask someone to do it."),
    (4, "我|不|会|做饭，|但是|我|会|*是|面条。",
     "做|是|用", 0, "会做面条 = can make noodles."),
    (4, "这|是|我|第一次|坐|地铁，|*一点儿|不|习惯。",
     "有点儿|一点儿|一下儿", 0, "有点儿 + negative: 有点儿不习惯."),
    (4, "这|件|衣服|*跟|那|件|便宜。",
     "比|跟|离", 0, "Comparison needs 比."),
    (4, "我们|公司|的|附近|*在|一个|地铁|站。",
     "有|在|对", 0, "有 says that something exists there."),

    # ================= band 5 · Lessons 20-23
    (5, "这|件|衣服|*一点儿|大，|有|小一号|的|吗？",
     "有点儿|一点儿|一下儿", 0, "有点儿 + adjective = a bit too …."),
    (5, "他|跑|*的|比|我|快。",
     "得|的|地", 0, "Verb + 得 before the comparison."),
    (5, "他|比|我|*最|高。",
     "更|最|太", 0, "In a 比 sentence use 更, not 最."),
    (5, "我|*一起|写|完|作业|了。",
     "已经|一起|一直", 0, "已经 … 了 = already done."),
    (5, "他|高兴|*的|告诉|我，|他|考上|大学|了。",
     "地|的|得", 0, "Adjective + 地 before the verb."),
    (5, "这个|颜色|的|衣服|我|穿|起来|很|*适合。",
     "合适|适合|舒服", 0, "合适 is the adjective; 适合 is a verb."),
    (5, "他|今年|二十三|岁，|*跟|我|大|三|岁。",
     "比|跟|离", 0, "比 + person + 大 + number + 岁."),
    (5, "他|发烧|了，|所以|今天|*不|来|上课。",
     "没|不|无", 0, "Report the past with 没来."),
    (5, "我|最|喜欢|*得|颜色|是|蓝|色。",
     "的|得|地", 0, "喜欢得颜色 is wrong; possession needs 的."),
    (5, "这|双|鞋|*很|小|了，|我|要|试|大一号|的。",
     "太|很|最", 0, "太 … 了: 太小了."),

    # ================= band 6 · Lessons 24-26
    (6, "因为|今天|下雨，|*但是|我们|没有|去|公园。",
     "所以|但是|因为", 0, "因为 pairs with 所以."),
    (6, "虽然|天气|很|冷，|*所以|我们|还是|去|跑步|了。",
     "但是|所以|因为", 0, "虽然 pairs with 但是."),
    (6, "他|一边|听|音乐，|一边|*听|作业。",
     "做|听|看", 0, "做作业 = do homework."),
    (6, "我们|班|的|学生|*比|多，|有|三十|个。",
     "比较|比|更", 0, "比较 + adjective = quite; 比 needs something to compare."),
    (6, "他|说|汉语|说|*的|很|流利。",
     "得|的|地", 0, "说得 + degree: 说得很流利."),
    (6, "他|的|*声音|很|准，|说话|也|很|流利。",
     "发音|声音|声调", 0, "发音 = pronunciation; 声音 = a sound."),
    (6, "明天|的|天气|*通知|说，|下午|会|下|大雨。",
     "预报|通知|报告", 0, "天气预报 = weather forecast."),
    (6, "这个|菜|有点儿|辣，|*和|很|好吃。",
     "但是|和|或者", 0, "Two clauses need a connector like 但是."),
    (6, "我们|学校|的|学生|比|去年|多|*过。",
     "了|过|着", 0, "A change of state takes 了."),
    (6, "请你|把|窗户|关上，|外边|的|风|太|大|*了。",
     "了|的|吧", 0, "太 … 了 needs 了 at the end."),

    # ================= band 7 · Lessons 27-28
    (7, "我|打算|放假|*后来|坐|火车|去|南方|旅行。",
     "以后|后来|以前", 0, "以后 follows a verb: 放假以后."),
    (7, "为什么|你|昨天|*不|来|上课？",
     "没|不|无", 0, "昨天 … 没来 — a past event takes 没."),
    (7, "我|的|想法|*比|他|的|一样。",
     "跟|比|离", 0, "跟 … 一样 = the same as."),
    (7, "我们|*两|都|是|这个|城市|的|学生。",
     "俩|两|二", 0, "我们俩 already means the two of us."),
    (7, "出去|的|时候|*把|关|门。",
     "请|把|被", 0, "请 + verb makes a polite request."),
    (7, "这个|城市|的|气候|*跟|我|的|家乡|湿润|多了。",
     "比|跟|离", 0, "比 … 多了 = much more …."),
    (7, "这个|城市|中心|有|很多|*名胜|，|我们|去|照相|吧。",
     "名胜古迹|名胜|故事", 0, "The full set phrase is 名胜古迹."),
    (7, "他|每天|都|迟到，|老师|*把|他|早|一点儿|来。",
     "让|把|被", 0, "让 + person + verb = tell someone to do it."),
    (7, "我|*父亲|都|想|去|南方|旅行。",
     "父母|父亲|母亲", 0, "都 needs a plural subject: 我父母."),
    (7, "这个|假期|我|*想法|去|北方|看|海。",
     "打算|想法|意思", 0, "打算 is the verb 'to plan'; 想法 is a noun."),

    # ================= band 3+ extra rows keep every bank above quota
    (3, "我|每天|都|在|食堂|吃|午饭，|*或者|我|去|图书馆|复习|语法。",
     "有时候|或者|有时", 0, "Sometimes … uses 有时候, not 或者."),
    (4, "我|的|同事|都|在|这家|公司|工作|*过|三年|了。",
     "了|过|着", 0, "Verb + 了 + duration: 工作三年了."),
    (5, "这|件|衣服|的|颜色|很|好看，|*有点|贵。",
     "有点儿|一点儿|一下儿", 0, "有点儿贵 = a bit expensive."),
    (6, "除了|汉语，|他|*也|会|说|英语|和|法语。",
     "还|也|都", 0, "除了 … 还 … is the fixed pair."),
    (7, "这|个|城市|的|文化|*比|我们|家乡|不|一样。",
     "跟|比|离", 0, "Not the same = 跟 … 不一样."),
    (2, "这|个|房间|有|空儿|吗？|我|要|*往|三天。",
     "住|往|坐", 0, "住 = to stay; 往 is a direction word."),
    (1, "我|每天|*在|早上|六点|起床。",
     "的|在|有", 0, "Time phrases take no 在: 每天早上六点起床."),
    (0, "这|是|谁|的|本子？|是|*我|。",
     "我的|我|也", 0, "Mine = 我的."),
]

SWAP_RAW = [
    # ================= band 0
    (0, "我|的|爸爸|*是|*也|大夫。", "也 comes before 是: 我爸爸也是大夫."),
    (0, "她|的|汉语|很好，|她|的|老师|*也|*很|好。", "也 sits before 很: 也很好."),
    (0, "他|有|*两|*个|姐姐，|一个|妹妹。", "The number comes before the measure word."),
    # ================= band 1
    (1, "我|*也|*是|这个|学校|的|学生。", "也是, not 是也."),
    (1, "我们|班|的|同学|*是|*都|中国人。", "都 comes before 是: 都是中国人."),
    (1, "这|本|词典|*了|*太|贵。", "太 … 了 keeps 太 first and 了 last."),
    # ================= band 2
    (2, "我|想|*喝|*一点儿|茶。", "喝一点儿茶: 一点儿 stays with the verb."),
    (2, "这个|字|我|不|知道|*怎么|*写。", "怎么 comes before the verb 写."),
    (2, "我|*住|*也|在|三楼。", "也 goes before the verb: 我也住在三楼."),
    # ================= band 3
    (3, "我|昨天|*在|*寄了|邮局|三封|信。", "在邮局寄了三封信: the place comes before the verb."),
    (3, "他|每星期|都|给|家里|*电话|*打。", "打电话 is a fixed pair: 打 first."),
    (3, "明天|的|考试|我|*要|*一定|考好。", "一定要: 一定 comes before 要."),
    # ================= band 4
    (4, "我|*离|*家|学校|不|远。", "我家离学校不远: the subject comes first."),
    (4, "妈妈|让|我|*先|*洗手|，|然后|吃饭。", "The adverb 先 comes before the verb 洗手."),
    (4, "你|去|过|*吗|*北京|？", "北京 comes before the final 吗."),
    # ================= band 5
    (5, "我|的|作业|*写|*已经|完|了。", "已经 comes before the verb: 已经写完了."),
    (5, "他|唱歌|唱|*得|*很|好。", "得 comes right after the verb, then 很 + adjective."),
    (5, "这|件|衣服|比|那件|*更|*便宜|。", "更 comes before the adjective: 更便宜."),
    # ================= band 6
    (6, "他|一边|*听|*音乐|，|一边|做|作业。", "听音乐: the verb comes before its object."),
    (6, "因为|今天|下雨，|所以|我|*去|*没有|公园。", "没有去: the negative comes before the verb."),
    (6, "别|*了|*说话|，|老师|已经|进来|了。", "别说话了: 别 comes first."),
    # ================= band 7
    (7, "我|打算|放假|以后|*去|*南方|旅行。", "The place comes before the verb: 去南方旅行."),
    (7, "这个|城市|的|气候|比|我|*的|*家乡|湿润。", "我的家乡: 的 comes before the noun."),
    (7, "他|为什么|今天|*了|*迟到|？", "为什么今天迟到了 — 了 goes at the end."),
    # ================= extra rows
    (2, "我们|班|有|二十|*个|*学生|。", "个 comes after the number, before the noun."),
    (4, "我|每天|*在|*先|图书馆|看书，|然后|吃饭。", "先 comes before 在 + place: 先在图书馆看书."),
    (5, "他|*比|*我|还|高。", "比 + person, then the adjective: 他比我还高."),
    (6, "我们|的|汉语|*越来越|*流利|了。", "越来越 + adjective + 了."),
    (7, "这个|假期|我们|打算|*坐|*火车|去|北方。", "坐火车: the verb comes before the noun."),
]


def _parse_word(row):
    band, marked, fixes, answer, why = row
    tokens = []
    wrong = -1
    for i, tok in enumerate(marked.split("|")):
        if tok.startswith("*"):
            wrong = i
            tok = tok[1:]
        tokens.append(tok)
    return (band, "|".join(tokens), wrong, fixes, answer, why)


def _parse_swap(row):
    band, marked, why = row
    tokens = []
    pair = []
    for i, tok in enumerate(marked.split("|")):
        if tok.startswith("*"):
            pair.append(i)
            tok = tok[1:]
        tokens.append(tok)
    return (band, "|".join(tokens), pair[0], pair[1], why)


FIX_WORD = [_parse_word(r) for r in WORD_RAW]
FIX_SWAP = [_parse_swap(r) for r in SWAP_RAW]
