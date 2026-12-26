"""Listening bank.

RAW rows: (band, mode, chinese audio, english meaning, "opt|opt|opt|opt", answer index, why)
Pinyin is generated with pypinyin so it always matches the characters.

mode "meaning" -> the options are English translations.
mode "text"    -> the options are Chinese sentences that sound close.
"""
try:                                    # pypinyin is only needed for new rows
    from pypinyin import Style, pinyin
except ImportError:                     # fall back to the cached readings
    Style = pinyin = None


def _py(zh):
    if pinyin is None:
        import json
        import os
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pinyin_cache.json")
        return json.load(open(path, encoding="utf-8")).get("l:" + zh, "")
    return " ".join(x[0] for x in pinyin(zh, style=Style.TONE))


RAW = [
    # ---------------- band 0 · Lessons 1-4
    (0, "meaning", "我是学生。", "I am a student.",
     "I am a student.|I am a teacher.|My dad is a doctor.|I have two books.", 0,
     "我是学生 — I am a student."),
    (0, "meaning", "这是我妈妈的照片。", "This is a photo of my mum.",
     "This is my teacher's book.|This is a photo of my mum.|My mum is in Japan.|Our class has a photo.", 1,
     "照片 is a photo; 我妈妈的 = my mum's."),
    (0, "meaning", "他有两个妹妹。", "He has two younger sisters.",
     "He has two elder sisters.|His two sisters are students.|He has two younger sisters.|His family has four people.", 2,
     "妹妹 is a younger sister; 两个 counts them."),
    (0, "meaning", "我们班有二十个学生。", "There are twenty students in our class.",
     "There are twelve students in our class.|Our class has two teachers.|We are all students.|There are twenty students in our class.", 3,
     "二十 = twenty, 个 is the measure word."),
    (0, "meaning", "这个汉字很难。", "This character is very difficult.",
     "This character is very difficult.|This word is very easy.|I can write that character.|This is a Chinese word.", 0,
     "很难 = very difficult."),
    (0, "text", "他是我们学校的老师。", "He is a teacher at our school.",
     "他是我们学校的老师。|他们是我们的汉语老师。|她是我们班的老师。|他是我的同学。", 0,
     "Listen for 他 (he), 我们学校 (our school) and 老师 (teacher)."),

    # ---------------- band 1 · Lessons 5-7
    (1, "meaning", "我每天早上七点起床。", "I get up at seven every morning.",
     "I go to bed at seven every morning.|I get up at seven every morning.|I get up at half past six.|I have class at seven every morning.", 1,
     "起床 = to get up (out of bed)."),
    (1, "meaning", "请问，书店在哪儿？", "Excuse me, where is the bookshop?",
     "Excuse me, is the school far from here?|Excuse me, where is the bank?|Excuse me, where is the bookshop?|Excuse me, where are the students?", 2,
     "书店 = book shop; 在哪儿 = where is it."),
    (1, "meaning", "今天是我妹妹的生日。", "Today is my younger sister's birthday.",
     "Today is my birthday.|Tomorrow is my sister's birthday.|Today is my brother's birthday.|Today is my younger sister's birthday.", 3,
     "生日 = birthday."),
    (1, "meaning", "我住在学校的东边。", "I live east of the school.",
     "I live east of the school.|My school is on the east side.|I live south of the school.|I live far from the school.", 0,
     "东边 = east side."),

    # ---------------- band 2 · Lessons 8-11
    (2, "meaning", "这件衣服太贵了，我不买。", "This piece of clothing is too expensive, so I won't buy it.",
     "This piece of clothing is too small, so I won't buy it.|This piece of clothing is too expensive, so I won't buy it.|This piece of clothing is quite cheap, so I'll take it.|This piece of clothing is not expensive, but I don't like it.", 1,
     "太贵了 = too expensive."),
    (2, "meaning", "我们一起去喝茶，好吗？", "Shall we go and drink tea together?",
     "Shall we go and drink tea together?|Shall we go and buy some tea?|Are you going to drink tea with your teacher?|Let's go and eat something together.", 0,
     "一起 = together, 喝茶 = drink tea."),
    (2, "meaning", "这个超市的东西很便宜。", "The things in this supermarket are very cheap.",
     "The things in this supermarket are very fresh.|The things in this shop are very expensive.|The things in this supermarket are very cheap.|There is not much in this supermarket.", 2,
     "便宜 = cheap."),
    (2, "meaning", "我家旁边没有超市。", "There is no supermarket next to my home.",
     "There is a supermarket next to my home.|There is no bookshop next to my home.|There is no supermarket near my school.|There is no supermarket next to my home.", 3,
     "旁边 = next to; 没有 = there is not."),
    (2, "meaning", "你还想喝点儿什么？", "What else would you like to drink?",
     "What else would you like to drink?|What would you like to eat?|Do you still want to drink it?|What did you drink just now?", 0,
     "还 = still/more, 点儿 = a little."),
    (2, "text", "我买了三斤苹果。", "I bought three jin of apples.",
     "我买了三斤苹果。|我买了四斤苹果。|我买了三件衣服。|我买了三斤香蕉。", 0,
     "三斤苹果 — three jin of apples."),

    # ---------------- band 3 · Lessons 12-15
    (3, "meaning", "我每天从星期一到星期五都很忙。", "I am busy from Monday to Friday every week.",
     "I am busy from Monday to Saturday every week.|I am free from Monday to Friday every week.|I am busy from Monday to Friday every week.|I go to school from Tuesday to Friday.", 2,
     "从 … 到 … = from … to …."),
    (3, "meaning", "我家离学校不远，走路十分钟。", "My home is not far from school — ten minutes on foot.",
     "My home is far from school — ten minutes by bus.|My home is not far from school — ten minutes on foot.|My home is next to the school — five minutes on foot.|My home is not far from the bank — ten minutes on foot.", 1,
     "离 … 不远 = not far from; 走路 = on foot."),
    (3, "meaning", "他平常骑自行车去上课。", "He usually rides a bike to class.",
     "He usually walks to class.|He usually takes a bus to class.|He usually rides a bike to class.|He usually rides a bike to work.", 2,
     "骑自行车 = ride a bicycle."),
    (3, "meaning", "请把你的词典借给我，好吗？", "Please lend me your dictionary, all right?",
     "Please give me your dictionary, all right?|Please lend me your book, all right?|Please lend your dictionary to my friend, all right?|Please lend me your dictionary, all right?", 3,
     "借给我 = lend to me."),

    # ---------------- band 4 · Lessons 16-19
    (4, "meaning", "我家离地铁站只走五分钟。", "It is only a five-minute walk from my home to the subway station.",
     "It is only a five-minute walk from my home to the subway station.|It is only a ten-minute walk from my home to the bus stop.|My home is only five minutes from the train station.|It takes fifteen minutes to walk to the subway station.", 0,
     "只走五分钟 = only five minutes on foot."),
    (4, "meaning", "下课后我们去操场打球吧。", "Let's go and play ball on the playground after class.",
     "Let's go and run on the playground after class.|Let's go and play ball on the playground after class.|Let's go and play ball before class.|Let's go to the gym after class.", 1,
     "操场 = playground, 打球 = play ball."),
    (4, "meaning", "往前走，过了十字路口就是医院。", "Go straight ahead: past the crossroads is the hospital.",
     "Go straight ahead: past the bank is the hospital.|Turn left: past the crossroads is the hospital.|Go straight ahead: past the crossroads is the hospital.|Go straight ahead: past the crossroads is the school.", 2,
     "往前走 = go straight ahead; 过 = pass."),
    (4, "meaning", "这个卫生间在二楼的左边。", "This toilet is on the left of the second floor.",
     "This toilet is on the right of the second floor.|This toilet is on the left of the third floor.|This toilet is behind the second floor.|This toilet is on the left of the second floor.", 3,
     "二楼 = second floor; 左边 = left side."),
    (4, "meaning", "我先做作业，然后去洗澡。", "First I do my homework, then I have a shower.",
     "First I have a shower, then I do my homework.|First I do my homework, then I have a shower.|I do my homework and then go to bed.|I have a shower before I do my homework.", 1,
     "先 … 然后 … gives the order."),
    (4, "text", "他在附近的一家电脑公司工作。", "He works at a computer company nearby.",
     "他在附近的一家电脑公司工作。|他在我楼的一家电脑公司工作。|他在附近的一家电话公司工作。|我在附近的一家电脑公司工作。", 0,
     "附近 = nearby; 电脑公司 = computer company."),

    # ---------------- band 5 · Lessons 20-23
    (5, "meaning", "这件衣服有点儿大，有小一点儿的吗？", "This piece of clothing is a bit big — do you have a smaller one?",
     "This piece of clothing is a bit small — do you have a bigger one?|This piece of clothing is a bit big — do you have a smaller one?|This piece of clothing is too big — do you have another colour?|This piece of clothing is not big — I'll take it.", 1,
     "有点儿 + adjective = a bit too …."),
    (5, "meaning", "我妹妹比我高一点儿。", "My younger sister is a little taller than me.",
     "My younger sister is a little shorter than me.|My younger sister is much taller than me.|My younger sister is a little taller than me.|My younger sister is as tall as me.", 2,
     "比 + 高一点儿 = a little taller than."),
    (5, "meaning", "今天有点儿冷，你要多穿一件衣服。", "It's a bit cold today — you should put on one more layer.",
     "It's a bit cold today — you should put on one more layer.|It's very cold today — you should wear a coat.|It's a bit hot today — you should take off one layer.|It's a bit cold today — you should not go out.", 0,
     "多穿一件 = wear one more."),
    (5, "meaning", "他今年二十四岁，在市中心的医院工作。", "He is 24 this year and works at a hospital in the city centre.",
     "He is 24 this year and works at a hospital in the city centre.|He is 24 this year and studies at a school in the city centre.|He is 42 this year and works at a hospital in the city centre.|He is 24 this year and works at a clinic in the south.", 0,
     "今年 = this year; 岁 = years old."),

    # ---------------- band 6 · Lessons 24-26
    (6, "meaning", "因为今天刮风，所以我们没有去公园。", "Because it is windy today, we didn't go to the park.",
     "Because it is windy today, we didn't go to the park.|Because it rained today, we didn't go to the park.|Because it is windy today, we went to the park.|Because it is cold today, we stayed at home.", 0,
     "刮风 = the wind blows; 因为 … 所以 …."),
    (6, "meaning", "虽然这件衣服很贵，但是我很喜欢。", "Although this piece of clothing is expensive, I like it very much.",
     "Although this piece of clothing is expensive, I don't like it.|Although this piece of clothing is cheap, I like it very much.|Although this piece of clothing is expensive, I like it very much.|This piece of clothing is expensive and I don't need it.", 2,
     "虽然 … 但是 … = although …."),
    (6, "meaning", "春天的时候，这里的天气不冷也不热。", "In spring the weather here is neither cold nor hot.",
     "In autumn the weather here is neither cold nor hot.|In spring the weather here is warm and windy.|In spring the weather here is neither cold nor hot.|In spring the weather here is cold and wet.", 2,
     "不冷也不热 = neither cold nor hot."),
    (6, "meaning", "听说明天会下雪，是吗？", "I hear it will snow tomorrow — is that right?",
     "I hear it will rain tomorrow — is that right?|I hear it will be windy tomorrow — is that right?|I hear it will snow today — is that right?|I hear it will snow tomorrow — is that right?", 3,
     "下雪 = to snow."),
    (6, "meaning", "他的发音很准，说话也很流利。", "His pronunciation is very accurate and he speaks fluently.",
     "His pronunciation is not accurate but he speaks fluently.|His pronunciation is very accurate and he speaks fluently.|His pronunciation is accurate but he speaks slowly.|His grammar is very good and he writes well.", 1,
     "发音 = pronunciation; 流利 = fluent."),
    (6, "text", "这里的天气比我的家乡湿润。", "The weather here is more humid than in my home town.",
     "这里的天气比我的家乡干燥。|这里的天气比我的家乡湿润。|这里的夏天比我的家乡湿润。|这里的气候比我的家乡冷。", 1,
     "湿润 = humid, 干燥 = dry."),

    # ---------------- band 7 · Lessons 27-28
    (7, "meaning", "放假以后我打算去南方旅行。", "After the holiday I plan to travel in the south.",
     "After the holiday I plan to travel in the south.|After the holiday I plan to travel in the north.|Before the holiday I plan to travel in the south.|After the holiday I plan to go back to my home town.", 0,
     "放假 = holiday starts; 打算 = plan to."),
    (7, "meaning", "这部电影太糟糕了，我们回去吧。", "This film is terrible — let's go back.",
     "This film is wonderful — let's stay to the end.|This film is too long — let's watch half and go.|This film is terrible — let's go back.|This film is boring but we have to finish it.", 2,
     "糟糕 = terrible."),
    (7, "meaning", "妈妈让我关上门，因为风很大。", "Mum asked me to close the door because the wind is strong.",
     "Mum asked me to open the door because the room is hot.|Mum asked me to close the window because the wind is strong.|Mum asked me to close the door because the wind is strong.|Mum asked me to put on more clothes because it is cold.", 2,
     "让我 = asked me to; 关门 = close the door."),
    (7, "meaning", "我们俩打算下星期六去名胜古迹照相。", "The two of us plan to go and take photos at the famous sights next Saturday.",
     "The two of us plan to go and take photos at the famous sights next Sunday.|The two of us plan to go and take photos at the famous sights next Saturday.|The two of us went to the famous sights last Saturday.|The two of us plan to go shopping near the famous sights.", 1,
     "俩 = 两个; 照相 = take photos."),
]


def _build():
    out = []
    for band, mode, zh, en, opts, ans, why in RAW:
        py = _py(zh)
        out.append({
            "mode": mode,
            "audio": zh,
            "pinyin": py,
            "en": en,
            "q": "Listen and choose the meaning." if mode == "meaning" else "Listen and choose what you heard.",
            "options": opts.split("|"),
            "answer": ans,
            "why": why,
            "_band": band,
        })
    return out


ITEMS = _build()
