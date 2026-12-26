"""Measure-word bank: (band, sentence with ___, "opt|opt|opt|opt", answer index, why)."""

MEASURE = [
    # ---------------- band 0 · Lessons 1-4
    (0, "我买了两___汉语词典。", "本|张|支|口", 0, "词典 is a book, so it takes 本."),
    (0, "这___地图是我爸爸的。", "张|本|个|支", 0, "Flat things — maps, photos, paper — take 张."),
    (0, "我有一___很贵的笔，借给你用。", "支|张|本|口", 0, "笔 (pen) takes 支."),
    (0, "我们班有二十___学生。", "个|本|张|支", 0, "个 is the everyday measure word for people."),
    (0, "他家有四___人。", "口|支|张|本", 0, "四口人 is the set phrase for the number of people in a family."),
    (0, "这___照片是在中国照的。", "张|本|支|口", 0, "照片 (photo) takes 张."),
    (0, "我妹妹昨天买了三___本子。", "本|张|支|口", 0, "本子 is a notebook, so 本."),
    (0, "我们公司有五十___人。", "个|支|本|张", 0, "People are counted with 个."),
    (0, "桌子上有两___汉语书。", "本|支|张|口", 0, "书 takes 本."),

    # ---------------- band 1 · Lessons 5-7
    (1, "现在七___了，我们去上课吧。", "点|分|号|层", 0, "点 tells the hour."),
    (1, "现在八点二十___。", "分|点|号|块", 0, "分 tells the minutes."),
    (1, "明天六月二十三___，我们考试。", "号|点|分|层", 0, "号 (or 日) is used for the day of the month."),
    (1, "图书馆在二___，教室在三___。", "层|号|点|分", 0, "Floors of a building are counted with 层."),
    (1, "那个面包两___钱。", "块|斤|层|号", 0, "块 is the spoken unit of money (元 on paper)."),
    (1, "我住三___，你呢？", "楼|点|号|分", 0, "楼 names the building: 住三楼."),

    # ---------------- band 2 · Lessons 8-11
    (2, "我妈妈买了五___苹果。", "斤|块|种|位", 0, "斤 is half a kilo, used for fruit and meat."),
    (2, "这儿有三___茶，你要哪一种？", "种|斤|块|位", 0, "种 counts kinds or types."),
    (2, "我们班来了两___新老师。", "位|本|张|块", 0, "位 is the polite measure word for people."),
    (2, "这___笔八毛钱。", "支|张|本|位", 0, "笔 takes 支; 毛 is the money unit in the sentence only."),
    (2, "那个书架两百___。", "块|斤|种|位", 0, "Prices in speech are counted with 块."),
    (2, "我买了三___面包。", "个|本|张|支", 0, "个 is the general measure word."),
    (2, "我去书店买了一___词典。", "本|张|支|口", 0, "词典 takes 本."),
    (2, "墙上有一___地图。", "张|本|支|个", 0, "地图 takes 张."),
    (2, "我送给他两___笔。", "支|张|本|个", 0, "笔 takes 支."),

    # ---------------- band 3 · Lessons 12-15
    (3, "学校门口有三___出租车。", "辆|个|本|张", 0, "Vehicles take 辆."),
    (3, "我们今天有三___课。", "节|个|封|张", 0, "节 counts class periods."),
    (3, "我写了三___信，还没有寄。", "封|张|节|辆", 0, "Letters take 封."),
    (3, "桌子上有一___电影票。", "张|封|节|辆", 0, "票 (ticket) takes 张."),
    (3, "我们学校有二十四___教室。", "个|辆|封|节", 0, "个 is the general measure word."),
    (3, "我昨天晚上看了两___电影。", "场|封|节|辆", 0, "场 counts events such as films and matches."),

    # ---------------- band 4 · Lessons 16-19
    (4, "他们的办公室在五___。", "层|只|台|场", 0, "Floors are counted with 层."),
    (4, "树上有一___小鸟。", "只|台|部|场", 0, "只 counts small animals such as birds and cats."),
    (4, "爸爸买了一___新电脑。", "台|只|部|场", 0, "台 is used for machines: 电脑, 电视."),
    (4, "我很喜欢这___电影。", "部|台|只|场", 0, "部 counts films and books with many parts."),
    (4, "昨天下午有一___足球比赛。", "场|部|台|只", 0, "场 counts a match or an event."),
    (4, "这个月我去了三___公园。", "次|场|部|只", 0, "次 counts how many times something happens."),
    (4, "这本书很好看，我看过两___。", "遍|次|场|部", 0, "遍 means doing it from beginning to end, so 两遍 for a whole book."),
    (4, "我们学校开了三___汉语课。", "门|只|台|场", 0, "门 counts courses or subjects."),
    (4, "我们照了一___照片。", "张|只|台|门", 0, "照片 takes 张."),

    # ---------------- band 5 · Lessons 20-23
    (5, "我买了两___衣服。", "件|双|条|台", 0, "件 counts clothes for the upper body."),
    (5, "这___筷子很漂亮。", "双|件|条|台", 0, "Things that come in pairs take 双."),
    (5, "学校门口那___马路很长。", "条|件|双|台", 0, "条 counts long, thin things: roads, rivers, trousers."),
    (5, "我哥哥八十___。", "公斤|件|双|条", 0, "公斤 is the unit for body weight."),
    (5, "这件衣服你穿什么___？", "号|条|双|件", 0, "号 gives the size: 大号, 中号, 小号."),
    (5, "我今年二十___，我妹妹十___。", "岁|号|公斤|件", 0, "岁 counts age."),

    # ---------------- band 6 · Lessons 24-26
    (6, "我很喜欢这___歌。", "首|场|门|件", 0, "首 counts songs and poems."),
    (6, "昨天下了一___大雨。", "场|首|门|件", 0, "场 counts rain, snow and matches."),
    (6, "我吃了一___面条。", "碗|首|场|门", 0, "碗 counts what is served in a bowl."),
    (6, "请给我一___茶。", "杯|碗|首|场", 0, "杯 counts drinks in a cup."),
    (6, "他买了两___啤酒。", "瓶|杯|碗|首", 0, "瓶 counts bottled drinks."),
    (6, "这___菜有点儿辣。", "道|首|场|门", 0, "道 counts dishes of food."),
    (6, "我们学校有六个年___。", "级|层|种|首", 0, "级 names the year of a school: 一年级."),
    (6, "春天的时候，这___公园里有很多花。", "个|条|首|场", 0, "个 is the general measure word before a noun like 公园."),
    (6, "我买了三___新衣服。", "件|场|首|道", 0, "件 counts clothes."),

    # ---------------- band 7 · Lessons 27-28
    (7, "明天学校有一___篮球比赛。", "场|座|台|家", 0, "场 counts a match."),
    (7, "城里有三___山。", "座|台|家|辆", 0, "座 counts mountains, bridges and buildings."),
    (7, "这___课很有意思。", "门|座|台|家", 0, "门 counts subjects and courses."),
    (7, "城里有一___很大的商店。", "家|座|台|辆", 0, "家 counts shops, companies and families."),
    (7, "我们买了两___照相机。", "台|家|座|辆", 0, "台 counts machines and cameras."),
    (7, "门口停了三___公共汽车。", "辆|台|座|家", 0, "Vehicles take 辆."),
]
