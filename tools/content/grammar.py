"""Grammar bank: (band, sentence with ___, "opt|opt|opt|opt", answer index, why)."""

GRAMMAR = [
    # ---------------- band 0 · Lessons 1-4
    (0, "我___学生，他是老师。", "是|有|的|在", 0, "是 links two nouns: A 是 B."),
    (0, "这本词典___我哥哥的。", "是|有|在|和", 0, "是 … 的 says whose something is."),
    (0, "你是___国人？", "哪|什么|谁|几", 0, "哪国人 = which country's person."),
    (0, "我们班___二十个学生。", "有|是|在|和", 0, "有 states how many there are."),
    (0, "他不是中国人，我___不是中国人。", "也|都|不|很", 0, "也 = also, used after the subject."),
    (0, "我们___是留学生。", "都|很|不|在", 0, "都 gathers everything before it into “all”."),
    (0, "这是我的书，那是___书。", "他的|他|也|和", 0, "Whose it is needs 的: 他的书."),
    (0, "___是你的汉语老师？", "谁|什么|哪|几", 0, "谁 asks “who”."),
    (0, "你们班有___学生？", "多少|什么|谁|哪", 0, "多少 asks for a number of people or things."),

    # ---------------- band 1 · Lessons 5-7
    (1, "我___学校学习汉语。", "在|是|有|和", 0, "在 marks where the action happens."),
    (1, "今天___星期五。", "是|在|有|的", 0, "Dates and days of the week take 是."),
    (1, "我每天七点___起床。", "半|分|点|号", 0, "七点半 = half past seven."),
    (1, "这是我的书，___是他的书。", "那|这|哪|谁", 0, "那 points to something far away."),
    (1, "我___十点睡觉。", "晚上|上午|早上|中午", 0, "十点 at night is 晚上十点."),
    (1, "你去___？", "哪儿|什么|谁|几", 0, "哪儿 asks “where”."),

    # ---------------- band 2 · Lessons 8-11
    (2, "这件衣服太贵___，我不买了。", "了|的|吧|呢", 0, "太 + adjective + 了: 太贵了."),
    (2, "苹果三块，香蕉两块，___五块。", "一共|一起|一些|一直", 0, "一共 adds everything up."),
    (2, "你要茶___咖啡？", "还是|或者|和|跟", 0, "Questions choose with 还是; 或者 is for statements."),
    (2, "我喜欢喝茶，你___？", "呢|吗|吧|了", 0, "呢 sends the question back: 你呢？"),
    (2, "这个字___写？", "怎么|怎么样|什么|哪", 0, "怎么 asks “how” before a verb."),
    (2, "那个饭馆___？", "怎么样|怎么|什么|哪", 0, "怎么样 asks for an opinion."),
    (2, "我想喝___茶。", "一点儿|一下儿|一起|一共", 0, "一点儿 = a little, before a noun."),
    (2, "我们___去公园，好吗？", "一起|一共|一点儿|一下儿", 0, "一起 = together."),
    (2, "请你看___，这是不是你的书？", "一下儿|一点儿|一起|一共", 0, "一下儿 softens a request after a verb."),

    # ---------------- band 3 · Lessons 12-15
    (3, "我___星期一到星期五在学校。", "从|在|到|跟", 0, "从 … 到 … gives a starting point."),
    (3, "我___星期六去公园。", "每|从|第|常", 0, "每 + time word = every (Saturday)."),
    (3, "你___我一起去银行，好吗？", "跟|给|从|到", 0, "跟 + person = together with someone."),
    (3, "我晚上看书___看电视。", "或者|还是|跟|从", 0, "或者 joins options in a statement."),
    (3, "他是我___一个汉语老师。", "第|每|从|跟", 0, "第一个 = the first one."),
    (3, "我___走路去学校，有时候坐公共汽车。", "有时候|常常|一直|一起", 0, "有时候 … 有时候 … is a pair."),

    # ---------------- band 4 · Lessons 16-19
    (4, "我家___学校很近，走路五分钟。", "离|从|到|往", 0, "离 measures the distance from one place to another."),
    (4, "我家比你家___。", "远|很|太|非常", 0, "比 already carries the comparison, so no 很."),
    (4, "___前走，过了马路就是银行。", "往|从|离|到", 0, "往 + direction = towards that way."),
    (4, "你先看书，___我们一起去吃饭。", "然后|和|但是|因为", 0, "先 … 然后 … gives the order."),
    (4, "我___这个电影很好看。", "觉得|知道|可以|会", 0, "觉得 gives a personal opinion."),
    (4, "我很喜欢___篮球。", "打|踢|跑|走", 0, "打 is used for ball games played with the hands."),
    (4, "你去___长城吗？", "过|了|着|一下儿", 0, "过 marks an experience you have had."),
    (4, "妈妈___我去买饭。", "让|把|给|跟", 0, "让 + person + verb = make/let someone do it."),
    (4, "下课___,我去操场跑步。", "后|前|里|上", 0, "下课以后 = after class."),

    # ---------------- band 5 · Lessons 20-23
    (5, "这件衣服___大，有没有小一点儿的？", "有点儿|一点儿|一下儿|一起", 0, "有点儿 + adjective = a bit too …."),
    (5, "我妹妹比我___高。", "更|最|很|太", 0, "更 = even more, used in comparisons."),
    (5, "他___是我们班最高的学生。", "最|更|太|真", 0, "最 marks the superlative."),
    (5, "他跑___很快。", "得|的|地|了", 0, "Verb + 得 + how well it is done."),
    (5, "他高兴___说：“我又考了一百分！”", "地|的|得|了", 0, "Adjective + 地 turns it into an adverb before the verb."),
    (5, "我___吃了药，现在好多了。", "已经|一起|一定|一共", 0, "已经 = already."),

    # ---------------- band 6 · Lessons 24-26
    (6, "___天气不好，所以我们没有去公园。", "因为|虽然|或者|不但", 0, "因为 … 所以 … gives the reason."),
    (6, "虽然天气很冷，___我们还是去跑步了。", "但是|因为|所以|或者", 0, "虽然 … 但是 … takes a turn."),
    (6, "他一边听音乐，___做作业。", "一边|一起|一直|一下儿", 0, "一边 … 一边 … = two actions at once."),
    (6, "春天了，天气___暖和了。", "越来越|比较|最|有点儿", 0, "越来越 + adjective = more and more."),
    (6, "今天比昨天___。", "冷一点儿|很冷|太冷|非常冷", 0, "比 accepts a small difference: 冷一点儿."),
    (6, "___说话了，上课了。", "别|不|没|无", 0, "别 + verb = don't do it."),
    (6, "___汉语，他还会说法语。", "除了|因为|虽然|或者", 0, "除了 … 还 … adds one more thing."),
    (6, "他说中文说___很流利。", "得|的|地|了", 0, "说得很流利: verb + 得 + degree."),
    (6, "这个字很___写，我写了几次就会了。", "容易|难|会|好", 0, "容易 + verb = easy to do."),

    # ---------------- band 7 · Lessons 27-28
    (7, "放假以后我___去南方旅行。", "打算|想法|意思|觉得", 0, "打算 + verb = plan to do it."),
    (7, "他今天上课又___了，老师说以后早点儿来。", "迟到|晚|后|错", 0, "迟到 is the verb “to be late”."),
    (7, "我的想法跟他一___。", "样|个|起|直", 0, "一样 = the same."),
    (7, "我们___是同学。", "俩|两|二|双", 0, "俩 already means 两个, so no measure word follows."),
    (7, "出去的时候请___门。", "关|开|进|出", 0, "关门 = close the door."),
    (7, "这个城市有很多___，我们去看看吧。", "名胜古迹|照相机|明信片|商店", 0, "名胜古迹 = famous places and old sights."),
]
