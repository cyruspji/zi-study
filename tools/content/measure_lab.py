# -*- coding: utf-8 -*-
"""Measure & Collocation Lab: measure words plus the verb phrases they need.

Each topic has teaching notes, a table, examples, common mistakes and 20+ base
sentences. build() at the bottom turns every sentence into six kinds of drill:
multiple choice, typed blank, error hunting, sentence building, true/false and
picking the correct sentence.
"""
import random

TOPICS = [
    # ======================================================================
    # Measure words
    # ======================================================================
    {
        "id": "mw-people",
        "group": "measure",
        "title": "Counting people: 个, 位, 口",
        "fa": "شمردن افراد: 个، 位، 口",
        "chinese": "人的量词：个、位、口",
        "scope": "Lessons 1–28",
        "rule": "Number + 个 / 位 / 口 + person",
        "summary": "Count people with 个, be polite with 位, and count a family with 口.",
        "explanation": "个 is the default measure word for people: 一个学生, 两个姐姐, 三十个人. 位 does the same job politely and is used for teachers, doctors, guests and customers: 一位老师, 三位医生, 那位先生. It is not used for close family in everyday speech. 口 counts the members of a household in the set phrase 几口人: 我家有四口人, 他家有三口人. Animals take none of these — they are counted with 只: 一只猫, 两只鸟.",
        "tips": [
            "个 works for almost any person: 一个人, 两个同学, 三十个学生.",
            "位 is the polite choice for teachers, doctors, guests and customers.",
            "Use 口 only for the number of people in a family: 四口人, 五口人.",
            "位 never stands before 人 on its own: 一位人 ✗, 一个人 ✓.",
        ],
        "tableTitle": "Which measure word for which person?",
        "table": [
            ("个", "default for people — 一个学生, 两个人, 三十个人"),
            ("位", "polite for people — 一位老师, 三位医生, 那位先生"),
            ("口", "members of a family — 我家有四口人, 他家有三口人"),
        ],
        "examples": [
            ("我们班有二十个学生。", "There are twenty students in our class."),
            ("他是位新老师。", "He is a new teacher."),
            ("我家有四口人。", "There are four people in my family."),
            ("那位大夫很有名。", "That doctor is very famous."),
            ("图书馆门口有两个人在等你。", "Two people are waiting for you at the library entrance."),
        ],
        "mistakes": [
            ("一位人", "一个人", "位 cannot stand before 人 on its own; use 个."),
            ("两口学生", "两个学生", "口 counts family members, not students."),
            ("三只医生", "三位医生", "只 is for animals; doctors take 位 or 个."),
            ("这是位人。", "这是个人。", "Use 个 before 人."),
        ],
        "why": "People take 个; 位 is the polite form; 口 counts the members of a family.",
        "wordwhy": {
            "个": "个 is the everyday measure word for people: 一个人, 二十个学生.",
            "位": "位 is the polite measure word for people: 一位老师, 三位医生, 那位先生.",
            "口": "口 counts the people in a family in the set phrase 几口人: 四口人.",
        },
        "rows": [
            ("我们班|有|二十|*个*|学生。", "There are twenty students in our class.", "口|只|本"),
            ("他|是|一|*位*|新|老师。", "He is a new teacher.", "口|只|本"),
            ("我|家|有|四|*口*|人。", "There are four people in my family.", "位|只|本"),
            ("学校|门口|有|三|*个*|人。", "There are three people at the school gate.", "位|口|只"),
            ("那|*位*|先生|是|谁？", "Who is that gentleman?", "口|只|本"),
            ("我|有|两|*个*|姐姐。", "I have two elder sisters.", "口|只|本"),
            ("他|家|有|一|*个*|孩子。", "They have one child in their family.", "位|口|只"),
            ("教室|里|有|十五|*个*|学生。", "There are fifteen students in the classroom.", "口|只|本"),
            ("我们|医院|有|三|*位*|医生。", "Our hospital has three doctors.", "口|只|本"),
            ("那儿|有|一|*个*|男|同学。", "There is a boy classmate over there.", "口|只|本"),
            ("她|家|有|五|*口*|人。", "There are five people in her family.", "位|只|本"),
            ("操场|上|有|三十|*个*|学生。", "There are thirty students on the sports field.", "口|只|本"),
            ("这|*位*|大夫|很|有名。", "This doctor is very famous.", "口|只|本"),
            ("我|有|一|*个*|哥哥。", "I have an elder brother.", "位|口|只"),
            ("幼儿园|里|有|三十|*个*|孩子。", "There are thirty children in the kindergarten.", "位|口|只"),
            ("我们|班|有|两|*位*|留学生。", "Our class has two international students.", "口|只|本"),
            ("这|*个*|人|是|我|爸爸|的|同事。", "This person is my father's colleague.", "位|口|只"),
            ("医院|里|有|很|多|*个*|病人。", "There are many patients in the hospital.", "口|只|本"),
            ("他|家|只|有|三|*口*|人。", "There are only three people in his family.", "位|只|本"),
            ("图书馆|门口|有|两|*个*|人|在|等|你。", "There are two people waiting for you at the library entrance.", "位|口|只"),
        ],
    },
    {
        "id": "mw-things",
        "group": "measure",
        "title": "Books, paper and pens: 本, 张, 支, 封",
        "fa": "کتاب، کاغذ و وسایل تخت: 本، 张، 支، 封",
        "chinese": "书本纸张的量词：本、张、支、封",
        "scope": "Lessons 1–28",
        "rule": "Number + 本 / 张 / 支 / 封 + object",
        "summary": "Four measure words for books, paper, pens and letters.",
        "explanation": "本 counts books and anything bound like a book: 一本书, 两本词典, 三本本子. 张 counts flat things — paper, maps, photos, tickets, tables and beds: 一张纸, 两张地图, 三张票. 支 counts long thin objects such as pens and pencils: 一支笔, 两支铅笔. 封 counts letters: 一封信, 两封信. When a special measure word exists, 个 sounds wrong with these nouns in an exam.",
        "tips": [
            "本 for bound things: 书, 词典, 本子.",
            "张 for flat things: 纸, 地图, 照片, 票, 桌子, 床.",
            "支 for pens and pencils: 一支笔.",
            "封 only for letters: 一封信.",
        ],
        "tableTitle": "Which measure word for which object?",
        "table": [
            ("本", "books, dictionaries, notebooks — 两本词典, 三本书, 一本本子"),
            ("张", "flat things — 一张纸, 两张地图, 三张票, 一张照片"),
            ("支", "pens and pencils — 一支笔, 两支铅笔"),
            ("封", "letters — 一封信, 两封信"),
        ],
        "examples": [
            ("我买了两本汉语词典。", "I bought two Chinese dictionaries."),
            ("桌子上有三本书。", "There are three books on the table."),
            ("这张地图是我爸爸的。", "This map is my father's."),
            ("我有一支很贵的笔。", "I have a very expensive pen."),
            ("我昨天写了两封信。", "I wrote two letters yesterday."),
        ],
        "mistakes": [
            ("我买了两张词典。", "我买了两本词典。", "词典 is a book and takes 本."),
            ("桌子上有三本纸。", "桌子上有三张纸。", "Paper is flat and takes 张."),
            ("我有一本很贵的笔。", "我有一支很贵的笔。", "Pens take 支."),
            ("我写了两张信。", "我写了两封信。", "Letters take 封."),
        ],
        "why": "Books take 本, flat things 张, pens 支 and letters 封.",
        "wordwhy": {
            "本": "本 counts books, dictionaries and notebooks: 一本书, 两本词典.",
            "张": "张 counts flat things: 纸, 地图, 照片, 票.",
            "支": "支 counts pens, pencils and other long thin objects: 一支笔.",
            "封": "封 counts letters: 一封信, 两封信.",
        },
        "rows": [
            ("我|买|了|两|*本*|汉语|词典。", "I bought two Chinese dictionaries.", "张|支|封"),
            ("桌子|上|有|三|*本*|书。", "There are three books on the table.", "张|支|封"),
            ("这|*张*|地图|是|我|爸爸|的。", "This map is my father's.", "本|支|封"),
            ("我|有|一|*支*|很|贵|的|笔。", "I have a very expensive pen.", "本|张|封"),
            ("这|*张*|照片|是|在|中国|照|的。", "This photo was taken in China.", "本|支|封"),
            ("我|妹妹|昨天|买|了|三|*本*|本子。", "My little sister bought three notebooks yesterday.", "张|支|封"),
            ("我|昨天|写|了|两|*封*|信。", "I wrote two letters yesterday.", "本|张|支"),
            ("我|买|了|一|*张*|电影票。", "I bought a film ticket.", "本|支|封"),
            ("请|给|我|一|*张*|纸。", "Please give me a sheet of paper.", "本|支|封"),
            ("墙|上|有|一|*张*|地图。", "There is a map on the wall.", "本|支|封"),
            ("那|*支*|笔|是|新|的。", "That pen is new.", "本|张|封"),
            ("我|送|给|他|两|*支*|铅笔。", "I gave him two pencils.", "本|张|封"),
            ("桌子|上|有|两|*本*|汉语|书。", "There are two Chinese books on the table.", "张|支|封"),
            ("我|在|书店|买|了|一|*本*|词典。", "I bought a dictionary at the bookshop.", "张|支|封"),
            ("这|*张*|票|是|明天|的。", "This ticket is for tomorrow.", "本|支|封"),
            ("我|有|三|*张*|中国|地图。", "I have three maps of China.", "本|支|封"),
            ("他|给|我|写|了|一|*封*|信。", "He wrote me a letter.", "本|张|支"),
            ("我|买|了|一|*本*|汉语|词典|和|两|本|本子。", "I bought a Chinese dictionary and two notebooks.", "张|支|封"),
            ("请|给|我|两|*张*|纸。", "Please give me two sheets of paper.", "本|支|封"),
            ("这|*支*|笔|很|好|用。", "This pen is very good to write with.", "本|张|封"),
        ],
    },
    {
        "id": "mw-objects",
        "group": "measure",
        "title": "Machines, vehicles and places: 台, 辆, 部, 座, 家, 层",
        "fa": "ماشین‌ها، وسایل نقلیه و ساختمان‌ها: 台، 辆، 部، 座، 家، 层",
        "chinese": "机器、车辆和建筑的量词：台、辆、部、座、家、层",
        "scope": "Lessons 1–28",
        "rule": "Number + 台 / 辆 / 部 / 座 / 家 / 层 + thing",
        "summary": "Count machines, vehicles, films, buildings, shops and floors.",
        "explanation": "台 counts machines and appliances with a working part: 一台电脑, 两台电视, 一台照相机, 一台洗衣机. 辆 counts wheeled vehicles: 一辆汽车, 两辆自行车, 三辆出租车, 两辆公共汽车. 部 counts films and phones: 一部电影, 一部手机. 座 counts mountains, bridges and large buildings: 一座山, 一座桥, 一座体育馆. 家 counts shops, restaurants, banks and companies: 一家超市, 两家饭馆, 一家公司. 层 counts the floors of a building: 二层, 三层, 这层楼.",
        "tips": [
            "台 for machines: 电脑, 电视, 照相机, 洗衣机.",
            "辆 for vehicles with wheels: 汽车, 自行车, 出租车, 公共汽车.",
            "部 for films and phones: 一部电影, 一部手机.",
            "座 for mountains and big buildings, 家 for shops and businesses, 层 for floors.",
        ],
        "tableTitle": "Which measure word for which thing?",
        "table": [
            ("台", "machines and appliances — 一台电脑, 两台电视, 一台照相机"),
            ("辆", "vehicles — 一辆汽车, 两辆自行车, 三辆出租车"),
            ("部", "films and phones — 一部电影, 一部手机"),
            ("座", "mountains, bridges, buildings — 一座山, 一座桥, 一座楼"),
            ("家", "shops and businesses — 一家超市, 两家饭馆, 一家公司"),
            ("层", "floors of a building — 二层, 三层, 这层楼"),
        ],
        "examples": [
            ("爸爸买了一台新电脑。", "Dad bought a new computer."),
            ("学校门口有三辆出租车。", "There are three taxis at the school gate."),
            ("我昨天晚上看了一部电影。", "I watched a film last night."),
            ("城里有三座山。", "There are three mountains in the city."),
            ("我家附近有一家超市。", "There is a supermarket near my home."),
            ("我们的教室在三层。", "Our classroom is on the third floor."),
        ],
        "mistakes": [
            ("爸爸买了一辆电脑。", "爸爸买了一台电脑。", "Machines take 台; 辆 is for vehicles."),
            ("门口停了三台公共汽车。", "门口停了三辆公共汽车。", "Vehicles take 辆."),
            ("我看了一台电影。", "我看了一部电影。", "Films take 部."),
            ("城里有三台山。", "城里有三座山。", "Mountains and bridges take 座."),
        ],
        "why": "Machines take 台, vehicles 辆, films and phones 部, mountains and buildings 座, businesses 家, floors 层.",
        "wordwhy": {
            "台": "台 counts machines and appliances: 电脑, 电视, 照相机, 洗衣机.",
            "辆": "辆 counts wheeled vehicles: 汽车, 自行车, 出租车, 公共汽车.",
            "部": "部 counts films and phones: 一部电影, 一部手机.",
            "座": "座 counts mountains, bridges and large buildings: 一座山, 一座桥.",
            "家": "家 counts shops, restaurants and companies: 一家超市, 这家饭馆.",
            "层": "层 counts the floors of a building: 二层, 三层, 这层楼.",
        },
        "rows": [
            ("爸爸|买|了|一|*台*|新|电脑。", "Dad bought a new computer.", "辆|部|座"),
            ("我|家|有|两|*台*|电视。", "My family has two televisions.", "辆|部|座"),
            ("学校|门口|有|三|*辆*|出租车。", "There are three taxis at the school gate.", "台|部|座"),
            ("这|*辆*|自行车|是|新|的。", "This bicycle is new.", "台|部|座"),
            ("我|昨天|晚上|看|了|一|*部*|电影。", "I watched a film last night.", "台|辆|座"),
            ("这|*部*|电影|很|好看。", "This film is very good.", "台|辆|座"),
            ("城|里|有|三|*座*|山。", "There are three mountains in the city.", "台|辆|部"),
            ("我|家|附近|有|一|*家*|超市。", "There is a supermarket near my home.", "台|辆|部"),
            ("这|*家*|店|的|东西|很|便宜。", "The things in this shop are very cheap.", "台|辆|部"),
            ("我们|的|教室|在|三|*层*|吗？", "Is our classroom on the third floor?", "台|辆|部"),
            ("这|*层*|楼|有|四|个|教室。", "This floor has four classrooms.", "台|辆|部"),
            ("学校|附近|有|一|*座*|桥。", "There is a bridge near the school.", "台|辆|部"),
            ("我们|学校|有|两|*座*|楼。", "Our school has two buildings.", "台|辆|部"),
            ("爸爸|公司|有|一|*台*|照相机。", "Dad's company has a camera.", "辆|部|座"),
            ("我|想|买|一|*台*|洗衣机。", "I want to buy a washing machine.", "辆|部|座"),
            ("门口|停|着|两|*辆*|公共汽车。", "Two buses are parked at the gate.", "台|部|座"),
            ("我|家|有|一|*辆*|汽车。", "My family has a car.", "座|层|家"),
            ("这|*家*|饭馆|很|有名。", "This restaurant is very famous.", "台|辆|部"),
            ("学校|里|有|一|*座*|体育馆。", "There is a gymnasium in the school.", "台|辆|部"),
            ("他|买|了|一|*部*|新|手机。", "He bought a new mobile phone.", "座|辆|层"),
        ],
    },
    {
        "id": "mw-clothes",
        "group": "measure",
        "title": "Clothes and pairs: 件, 条, 双",
        "fa": "لباس و چیزهای جفتی: 件، 条، 双",
        "chinese": "衣服和成双物品的量词：件、条、双",
        "scope": "Lessons 1–28",
        "rule": "Number + 件 / 条 / 双 + clothes or paired things",
        "summary": "Count tops with 件, long thin things with 条 and pairs with 双.",
        "explanation": "件 counts clothes that cover the upper body and outerwear: 一件衣服, 一件衬衫, 一件毛衣. 条 counts long, narrow pieces of cloth and other long things: 一条裤子, 一条裙子, 一条围巾, 一条马路. 双 counts things that come in pairs: 一双鞋, 一双袜子, 一双手套, 一双筷子. One 双 is one pair, so 两双鞋 means four shoes.",
        "tips": [
            "件 for tops and coats: 衣服, 衬衫, 毛衣.",
            "条 for long things: 裤子, 裙子, 围巾, 马路.",
            "双 for things in pairs: 鞋, 袜子, 手套, 筷子.",
            "两双鞋 = two pairs = four shoes.",
        ],
        "tableTitle": "Which measure word for which item?",
        "table": [
            ("件", "tops and outerwear — 一件衣服, 一件衬衫, 一件毛衣"),
            ("条", "long, narrow things — 一条裤子, 一条裙子, 一条马路"),
            ("双", "pairs — 一双鞋, 一双袜子, 一双手套, 一双筷子"),
        ],
        "examples": [
            ("我买了两件衣服。", "I bought two pieces of clothing."),
            ("这条裤子太长了。", "This pair of trousers is too long."),
            ("这双鞋太小了。", "This pair of shoes is too small."),
            ("姐姐买了一条裙子。", "My elder sister bought a skirt."),
            ("这双筷子很漂亮。", "This pair of chopsticks is very pretty."),
        ],
        "mistakes": [
            ("我买了两条衣服。", "我买了两件衣服。", "Clothes for the upper body take 件."),
            ("这双裤子太长了。", "这条裤子太长了。", "Trousers take 条."),
            ("这条件衣服很漂亮。", "这件衣服很漂亮。", "衣服 takes 件."),
            ("我要买一鞋。", "我要买一双鞋。", "Shoes come in pairs and take 双."),
        ],
        "why": "Tops take 件, long things 条 and pairs 双.",
        "wordwhy": {
            "件": "件 counts clothes for the upper body: 一件衣服, 一件衬衫, 一件毛衣.",
            "条": "条 counts long, narrow things: 一条裤子, 一条裙子, 一条马路.",
            "双": "双 counts things that come in pairs: 一双鞋, 一双袜子, 一双筷子.",
        },
        "rows": [
            ("我|买|了|两|*件*|衣服。", "I bought two pieces of clothing.", "条|双|张"),
            ("这|*件*|衬衫|很|漂亮。", "This shirt is very pretty.", "条|双|张"),
            ("这|*条*|裤子|太|长|了。", "This pair of trousers is too long.", "双|张|本"),
            ("姐姐|买|了|一|*条*|裙子。", "My elder sister bought a skirt.", "双|张|本"),
            ("这|*双*|鞋|太|小|了。", "This pair of shoes is too small.", "件|条|张"),
            ("我|要|买|一|*双*|袜子。", "I want to buy a pair of socks.", "件|条|张"),
            ("这|*双*|筷子|很|漂亮。", "This pair of chopsticks is very pretty.", "件|条|张"),
            ("这|*双*|手套|是|妈妈|给|我|的。", "This pair of gloves is from my mother.", "件|条|张"),
            ("这|*条*|马路|很|长。", "This road is very long.", "件|双|张"),
            ("我|买|了|三|*件*|衣服。", "I bought three pieces of clothing.", "条|双|张"),
            ("这|*件*|毛衣|是|我|妈妈|买|的。", "My mother bought this sweater.", "条|双|张"),
            ("那|*条*|裤子|是|新|的。", "Those trousers are new.", "件|双|张"),
            ("这|*双*|鞋|是|我|姐姐|的。", "This pair of shoes is my elder sister's.", "件|条|张"),
            ("我|昨天|买|了|一|*条*|围巾。", "I bought a scarf yesterday.", "件|双|张"),
            ("这|*件*|衬衫|多少|钱？", "How much is this shirt?", "条|双|张"),
            ("妈妈|给|我|买|了|两|*双*|袜子。", "My mother bought me two pairs of socks.", "件|条|张"),
            ("这|*条*|裙子|很|好看。", "This skirt is very pretty.", "双|张|本"),
            ("这|*件*|衣服|有点儿|大。", "This piece of clothing is a little big.", "条|双|张"),
            ("我|有|两|*双*|运动鞋。", "I have two pairs of sports shoes.", "件|条|张"),
            ("这|*条*|裤子|你|穿|什么|号？", "What size trousers do you wear in these?", "件|双|张"),
        ],
    },
    {
        "id": "mw-food",
        "group": "measure",
        "title": "Food, drink and containers: 斤, 杯, 瓶, 碗, 个, 种",
        "fa": "غذا، نوشیدنی و ظرف‌ها: 斤، 杯، 瓶، 碗، 个، 种",
        "chinese": "食物和饮料的量词：斤、杯、瓶、碗、个、种",
        "scope": "Lessons 1–28",
        "rule": "Number + 斤 / 杯 / 瓶 / 碗 / 个 / 种 + food or drink",
        "summary": "Weigh food with 斤, serve drinks with 杯 or 瓶, and count kinds with 种.",
        "explanation": "斤 is a weight — half a kilogram — and counts fruit, meat and vegetables sold by weight: 五斤苹果, 三斤肉, 两斤香蕉. 杯 counts drinks served in a cup or glass: 一杯茶, 两杯咖啡, 两杯水. 瓶 counts bottled drinks: 两瓶啤酒, 两瓶牛奶. 碗 counts what is served in a bowl: 一碗面条, 一碗汤, 一碗米饭. 个 is the general measure word for pieces of food: 一个苹果, 三个面包, 一个鸡蛋. 种 counts kinds: 两种茶, 两种面包. The same food can take different measure words with a different meaning: 一斤苹果 is apples by weight, 一个苹果 is one apple.",
        "tips": [
            "斤 for food sold by weight: 五斤苹果, 三斤肉.",
            "杯 for drinks in a cup or glass: 一杯茶, 两杯咖啡.",
            "瓶 for bottled drinks: 两瓶啤酒, 两瓶牛奶.",
            "碗 for food in a bowl, 个 for one piece, 种 for a kind.",
        ],
        "tableTitle": "Which measure word for which food or drink?",
        "table": [
            ("斤", "food sold by weight — 五斤苹果, 三斤肉, 两斤香蕉"),
            ("杯", "drinks in a cup or glass — 一杯茶, 两杯咖啡, 两杯水"),
            ("瓶", "bottled drinks — 两瓶啤酒, 两瓶牛奶"),
            ("碗", "food served in a bowl — 一碗面条, 一碗汤"),
            ("个", "a single piece — 一个苹果, 三个面包, 一个鸡蛋"),
            ("种", "a kind or type — 两种茶, 两种面包, 这种苹果"),
        ],
        "examples": [
            ("我妈妈买了五斤苹果。", "My mother bought five jin of apples."),
            ("请给我一杯茶。", "Please give me a cup of tea."),
            ("他买了两瓶啤酒。", "He bought two bottles of beer."),
            ("我吃了一碗面条。", "I ate a bowl of noodles."),
            ("我买了两个面包。", "I bought two loaves of bread."),
            ("商店里有两种茶。", "The shop has two kinds of tea."),
        ],
        "mistakes": [
            ("我吃了两杯面条。", "我吃两碗面条。", "Noodles served in a bowl take 碗."),
            ("他买了三瓶苹果。", "他买了三斤苹果。", "Fruit sold by weight takes 斤; 瓶 is for bottles."),
            ("我喝了两碗咖啡。", "我喝了两杯咖啡。", "Coffee by the cup takes 杯."),
            ("我买了两杯面包。", "我买了两个面包。", "Bread by the piece takes 个."),
        ],
        "why": "Food by weight takes 斤, drinks by cup or bottle 杯/瓶, food in a bowl 碗, one piece 个 and kinds 种.",
        "wordwhy": {
            "斤": "斤 is a weight (half a kilogram) for fruit, meat and vegetables: 五斤苹果.",
            "杯": "杯 counts drinks served in a cup or glass: 一杯茶, 两杯咖啡.",
            "瓶": "瓶 counts bottled drinks: 两瓶啤酒, 两瓶牛奶.",
            "碗": "碗 counts food served in a bowl: 一碗面条, 一碗汤.",
            "个": "个 is the general measure word for one piece of food: 一个苹果, 三个面包.",
            "种": "种 counts kinds or types: 两种茶, 这种苹果.",
        },
        "rows": [
            ("我|妈妈|买|了|五|*斤*|苹果。", "My mother bought five jin of apples.", "杯|瓶|碗"),
            ("我|买|了|两|*斤*|香蕉。", "I bought two jin of bananas.", "杯|瓶|碗"),
            ("商店|里|有|两|*种*|茶。", "The shop has two kinds of tea.", "个|张|条"),
            ("这|*个*|苹果|很|大。", "This apple is very big.", "斤|杯|瓶"),
            ("我|买|了|三|*个*|面包。", "I bought three loaves of bread.", "杯|瓶|碗"),
            ("请|给|我|一|*杯*|茶。", "Please give me a cup of tea.", "斤|个|双"),
            ("我|喝|了|两|*杯*|咖啡。", "I drank two cups of coffee.", "斤|个|双"),
            ("他|买|了|两|*瓶*|啤酒。", "He bought two bottles of beer.", "碗|个|双"),
            ("我|吃|了|一|*碗*|面条。", "I ate a bowl of noodles.", "杯|瓶|双"),
            ("妈妈|做|了|一|*碗*|汤。", "My mother made a bowl of soup.", "杯|瓶|双"),
            ("这|*种*|茶|是|从|中国|来|的。", "This kind of tea comes from China.", "双|张|条"),
            ("我|买|了|两|*种*|面包。", "I bought two kinds of bread.", "双|张|条"),
            ("这|*个*|面包|多少|钱？", "How much is this loaf of bread?", "双|张|条"),
            ("我|要|一|*个*|鸡蛋。", "I want one egg.", "双|张|条"),
            ("妈妈|买|了|三|*斤*|肉。", "My mother bought three jin of meat.", "杯|双|张"),
            ("我|在|超市|买|了|两|*瓶*|牛奶。", "I bought two bottles of milk at the supermarket.", "杯|碗|双"),
            ("这|*碗*|面条|太|多|了。", "This bowl of noodles is too much.", "瓶|杯|双"),
            ("我|喝|了|两|*杯*|水。", "I drank two glasses of water.", "斤|双|张"),
            ("这|*种*|苹果|很|甜。", "This kind of apple is very sweet.", "双|张|条"),
            ("请|给|我|一|*杯*|咖啡。", "Please give me a cup of coffee.", "斤|双|张"),
        ],
    },
    {
        "id": "mw-events",
        "group": "measure",
        "title": "Events, lessons and songs: 场, 门, 首, 节, 次, 遍, 道",
        "fa": "رویدادها، درس‌ها، آهنگ‌ها و دفعات: 场، 门، 首، 节، 次، 遍، 道",
        "chinese": "比赛、课程、歌曲和次数的量词：场、门、首、节、次、遍、道",
        "scope": "Lessons 1–28",
        "rule": "Number + 场 / 门 / 首 / 节 / 次 / 遍 / 道 + event or thing",
        "summary": "Count matches, courses, songs, lessons, times and dishes.",
        "explanation": "场 counts events that unfold over time: 一场足球比赛, 两场电影, 一场雨. 门 counts courses and subjects: 三门课, 这门课. 首 counts songs and poems: 一首歌, 两首诗. 节 counts class periods: 一节课, 今天有三节课. 次 counts how many times something happens: 去过三次, 打了两次电话. 遍 counts doing something from beginning to end: 看了两遍, 听了两遍. 道 counts dishes of food and questions: 一道菜, 三道题. 级 names a school year inside 年级: 三年级.",
        "tips": [
            "场 for matches, films and rain: 一场比赛, 两场电影, 一场雨.",
            "门 for courses, 首 for songs, 节 for class periods.",
            "次 for how many times, 遍 for doing something all the way through.",
            "道 for dishes and questions; 级 appears in 年级 (school year).",
        ],
        "tableTitle": "Which measure word for which event?",
        "table": [
            ("场", "matches, films, rain — 一场足球比赛, 两场电影, 一场雨"),
            ("门", "courses and subjects — 三门课, 这门课"),
            ("首", "songs and poems — 一首歌, 两首诗"),
            ("节", "class periods — 一节课, 今天有三节课"),
            ("次", "how many times — 去过三次, 打了两次电话"),
            ("遍", "from beginning to end — 看了两遍, 听了两遍"),
            ("道", "dishes and questions — 一道菜, 三道题"),
            ("级", "school year — 三年级, 六年级"),
        ],
        "examples": [
            ("昨天下午有一场足球比赛。", "There was a football match yesterday afternoon."),
            ("这个学期我有三门课。", "I have three courses this term."),
            ("我很喜欢这首歌。", "I like this song very much."),
            ("我们今天有三节课。", "We have three class periods today."),
            ("我去过中国三次。", "I have been to China three times."),
            ("这本书我看过两遍。", "I have read this book twice from cover to cover."),
            ("这家饭馆的这道菜很好吃。", "This dish at this restaurant is delicious."),
        ],
        "mistakes": [
            ("昨天下午有一首足球比赛。", "昨天下午有一场足球比赛。", "Matches take 场."),
            ("我很喜欢这场歌。", "我很喜欢这首歌。", "Songs take 首."),
            ("我们学校开了三场汉语课。", "我们学校开了三门汉语课。", "Courses take 门."),
            ("这家饭馆的这手菜很辣。", "这家饭馆的这道菜很辣。", "Dishes take 道."),
        ],
        "why": "场 counts events, 门 courses, 首 songs, 节 class periods, 次 occurrences, 遍 complete times, 道 dishes.",
        "wordwhy": {
            "场": "场 counts events such as matches, films and rain: 一场比赛, 两场电影.",
            "门": "门 counts courses and subjects: 三门课, 这门课.",
            "首": "首 counts songs and poems: 一首歌, 两首诗.",
            "节": "节 counts class periods: 一节课, 今天有三节课.",
            "次": "次 counts how many times something happens: 去过三次, 两次电话.",
            "遍": "遍 counts doing something from beginning to end: 看了两遍, 听了两遍.",
            "道": "道 counts dishes of food and questions: 一道菜, 三道题.",
        },
        "rows": [
            ("昨天|下午|有|一|*场*|足球|比赛。", "There was a football match yesterday afternoon.", "门|首|道"),
            ("这个|学期|我|有|三|*门*|课。", "I have three courses this term.", "场|首|道"),
            ("我|很|喜欢|这|*首*|歌。", "I like this song very much.", "场|门|道"),
            ("我们|今天|有|三|*节*|课。", "We have three class periods today.", "场|首|道"),
            ("这|*门*|课|很|有意思。", "This course is very interesting.", "场|首|道"),
            ("我|昨天|看|了|两|*场*|电影。", "I watched two films yesterday.", "门|首|道"),
            ("这|*场*|雨|下|得|很|大。", "It rained heavily in this spell of rain.", "门|首|道"),
            ("我|去|过|中国|三|*次*|了。", "I have been to China three times.", "场|首|门"),
            ("这|本|书|我|看|过|两|*遍*|了。", "I have read this book twice from cover to cover.", "场|首|门"),
            ("这|*道*|菜|很|辣。", "This dish is very spicy.", "场|首|门"),
            ("我们|班|今天|有|四|*节*|课。", "Our class has four class periods today.", "场|首|道"),
            ("他|唱|了|一|*首*|中国|歌。", "He sang a Chinese song.", "场|门|道"),
            ("明天|下午|有|一|*场*|篮球|比赛。", "There is a basketball match tomorrow afternoon.", "门|首|道"),
            ("这个|月|我|看|了|三|*场*|电影。", "I watched three films this month.", "门|首|道"),
            ("这|*首*|歌|是|谁|唱|的？", "Who sang this song?", "场|门|道"),
            ("我|选|了|两|*门*|课。", "I chose two courses.", "场|首|道"),
            ("这|*节*|课|我们|学习|语法。", "In this class we study grammar.", "场|首|道"),
            ("这|家|饭馆|的|这|*道*|菜|很|好吃。", "This dish at this restaurant is delicious.", "场|首|门"),
            ("我|今天|有|三|*节*|汉语|课。", "I have three Chinese classes today.", "场|首|道"),
            ("这|首|歌|我|听|过|三|*遍*|了。", "I listened to this song three times from beginning to end.", "场|门|道"),
        ],
    },
    {
        "id": "mw-size",
        "group": "measure",
        "title": "Height, length, weight and price: 米, 公斤, 岁, 块, 毛, 号, 度",
        "fa": "قد، طول، وزن، سن، قیمت و اندازه: 米، 公斤، 岁، 块، 毛، 号، 度",
        "chinese": "身高、长度、重量和价钱的表达：米、公斤、岁、块、毛、号、度",
        "scope": "Lessons 1–28",
        "rule": "Number + 米 / 公斤 / 岁 / 块 / 毛 / 号 / 度",
        "summary": "Say how tall, how long, how heavy, how old and how much, including 1.80米 = 一米八.",
        "explanation": "米 is the metre. Heights and lengths are often written with digits and read the short way: 1.80米 is 一米八, 1.75米 is 一米七五, 1.5米 is 一米五. Put 米 first and then the digits: 两米长, 五百米远. Never repeat 米 after the short form: 一米八米 ✗. 公斤 is the kilogram for body weight and goods: 七十公斤. 岁 counts age: 二十岁. 块 is the spoken yuan and 毛 is a tenth of a yuan: 十五块钱, 八毛钱; 分 is a hundredth of a yuan. 号 gives a clothing size: 大号, 中号, 小号, 什么号. 度 counts degrees of temperature: 三十度, 零下五度.",
        "tips": [
            "1.80米 = 一米八; 1.75米 = 一米七五; 1.5米 = 一米五.",
            "Length and distance take 米: 两米长, 五百米远.",
            "Weight takes 公斤, age takes 岁.",
            "Money: 块 (yuan), 毛 (a tenth), 分 (a hundredth). Clothing size: 号. Temperature: 度.",
        ],
        "tableTitle": "How to say the number and its unit",
        "table": [
            ("米", "length and height — 一米八 (1.80米), 一米七五 (1.75米), 两米长, 五百米远"),
            ("公斤", "weight — 七十公斤, 二十公斤重"),
            ("岁", "age — 二十岁, 五十岁"),
            ("块", "spoken yuan — 十五块钱, 一千块"),
            ("毛", "a tenth of a yuan — 八毛钱"),
            ("号", "clothing size — 大号, 中号, 小号, 什么号"),
            ("度", "temperature — 三十度, 零下五度"),
        ],
        "examples": [
            ("我哥哥身高一米八。", "My elder brother is 1.80 m tall."),
            ("她身高一米七五。", "She is 1.75 m tall."),
            ("这张床两米长。", "This bed is two metres long."),
            ("我今年二十岁了。", "I am twenty years old now."),
            ("我哥哥重七十公斤。", "My elder brother weighs seventy kilograms."),
            ("这件衣服是什么号的？", "What size is this piece of clothing?"),
            ("今天气温三十度左右。", "The temperature today is around thirty degrees."),
        ],
        "mistakes": [
            ("我哥哥身高一米八米。", "我哥哥身高一米八。", "Do not repeat 米 after the short form 一米八."),
            ("这张床两公斤长。", "这张床两米长。", "Length takes 米; 公斤 is weight."),
            ("我今年二十块。", "我今年二十岁。", "Age takes 岁."),
            ("这件衣服是大米号的。", "这件衣服是大号的。", "Clothing sizes use 大号, 中号, 小号."),
            ("今天气温三十米。", "今天气温三十度。", "Temperature takes 度."),
        ],
        "why": "米 measures length and height, 公斤 weight, 岁 age, 块/毛 money, 号 clothing size and 度 temperature.",
        "wordwhy": {
            "一米八": "1.80米 is said 一米八 (yī mǐ bā) in everyday speech: 米 first, then the digits.",
            "一米七五": "1.75米 is 一米七五: say 米, then each digit after the point.",
            "一米五": "1.5米 is 一米五: 一米 plus the digit 五, not 五十.",
            "米": "米 is the metre for length, height and distance: 两米长, 五百米远.",
            "公斤": "公斤 is the kilogram for weight: 七十公斤, 二十公斤重.",
            "岁": "岁 counts age: 二十岁, 五十岁.",
            "块": "块 is the spoken yuan in prices: 十五块钱, 一千块.",
            "毛": "毛 is a tenth of a yuan: 八毛钱.",
            "号": "号 names a clothing size: 大号, 中号, 小号, 什么号.",
            "度": "度 counts degrees of temperature: 三十度, 零下五度.",
        },
        "rows": [
            ("我|哥哥|身高|*一米八*|左右。", "My elder brother is about 1.80 m tall.", "一八米|八一米|米一八"),
            ("她|身高|*一米七五*|左右。", "She is about 1.75 m tall.", "一七五米|七五一米|米七五"),
            ("这|张|床|两|*米*|长。", "This bed is two metres long.", "公斤|岁|号"),
            ("这|条|河|一千|*米*|长。", "This river is a thousand metres long.", "公斤|岁|号"),
            ("我|今年|二十|*岁*|了。", "I am twenty years old now.", "米|公斤|块"),
            ("我|爸爸|今年|五十|*岁*|了。", "My father is fifty years old this year.", "米|公斤|号"),
            ("我|哥哥|重|七十|*公斤*|左右。", "My elder brother weighs about seventy kilograms.", "米|岁|号"),
            ("这个|孩子|有|二十|*公斤*|重。", "This child weighs twenty kilograms.", "米|岁|号"),
            ("这|本|书|十五|*块*|钱。", "This book is fifteen yuan.", "岁|米|号"),
            ("这|支|笔|八|*毛*|钱。", "This pen is eight mao.", "岁|米|号"),
            ("我|口袋|里|有|十|*块*|钱。", "I have ten yuan in my pocket.", "岁|米|号"),
            ("这|件|衣服|是|什么|*号*|的？", "What size is this piece of clothing?", "米|公斤|岁"),
            ("这|件|衣服|是|大|*号*|的。", "This piece of clothing is large.", "米|公斤|岁"),
            ("今天|气温|三十|*度*|左右。", "The temperature today is around thirty degrees.", "米|公斤|岁"),
            ("昨天|的|气温|是|零下|五|*度*|吗？", "Was the temperature yesterday minus five degrees?", "米|公斤|岁"),
            ("我|妹妹|今年|十|*岁*|了。", "My little sister is ten years old this year.", "米|公斤|号"),
            ("这个|月|我|花|了|一|千|*块*|钱。", "I spent a thousand yuan this month.", "米|公斤|岁"),
            ("这|张|桌子|*一米五*|长。", "This table is 1.5 metres long.", "一五米|五米一|米一五"),
            ("邮局|离|这儿|有|五百|*米*|远。", "The post office is five hundred metres from here.", "公斤|岁|号"),
            ("这|件|衣服|只|要|八|*块*|钱。", "This piece of clothing costs only eight yuan.", "岁|米|号"),
        ],
    },
    # ======================================================================
    # Prerequisite collocations
    # ======================================================================
    {
        "id": "co-daily",
        "group": "collocation",
        "title": "Everyday actions: 打电话, 看电视, 看书 …",
        "fa": "کارهای روزمره: 打电话، 看电视، 看书 …",
        "chinese": "常用动宾搭配：打电话、看电视、看书、听音乐",
        "scope": "Lessons 1–28",
        "rule": "Verb + object — learn the pair as one unit",
        "summary": "The everyday verb–object pairs that everything else is built on.",
        "explanation": "Chinese verbs pair with fixed objects, and the pair cannot be swapped for a synonym: 打电话 (not 做电话), 看电视 (not 听电视), 看电影, 看书, 听音乐, 唱歌, 做饭, 洗衣服, 写作业, 写汉字, 说汉语, 上课, 考试, 起床, 睡觉, 吃饭, 喝茶, 买东西, 照相, 玩儿. Learn each phrase as one unit. To say who you do it with, where or for whom, small words come before the verb: 给妈妈打电话, 在家看书, 跟朋友玩儿.",
        "tips": [
            "打电话 = phone someone; 给妈妈打电话 = phone mum.",
            "看电视, 看电影, 看书 all use 看.",
            "听音乐 uses 听; 唱歌 uses 唱.",
            "上课, 起床, 睡觉, 吃饭 are fixed pairs too.",
        ],
        "tableTitle": "Verb–object pairs to memorise",
        "table": [
            ("打电话", "to make a phone call — 我给妈妈打电话。"),
            ("看电视", "to watch television — 我晚上在家看电视。"),
            ("看电影", "to watch a film — 周末我去看电影。"),
            ("看书", "to read a book — 我在图书馆看书。"),
            ("听音乐", "to listen to music — 她很喜欢听音乐。"),
            ("唱歌", "to sing — 我们一起唱歌吧。"),
            ("做饭", "to cook — 妈妈在家做饭。"),
            ("洗衣服", "to wash clothes — 姐姐在洗衣服。"),
            ("写作业", "to do written homework — 我晚上写作业。"),
            ("说汉语", "to speak Chinese — 他说汉语说得很流利。"),
            ("上课", "to have class — 我们八点上课。"),
            ("起床", "to get out of bed — 我六点起床。"),
            ("睡觉", "to sleep — 我十点睡觉。"),
            ("买东西", "to go shopping — 我们去商店买东西。"),
            ("照相", "to take a photo — 我用照相机照相。"),
        ],
        "examples": [
            ("我每天晚上给妈妈打电话。", "I phone my mother every evening."),
            ("我们晚上在家看电视。", "We watch television at home in the evening."),
            ("我晚上常在家看书。", "I often read at home in the evening."),
            ("她很喜欢听音乐。", "She likes listening to music very much."),
            ("妈妈每天在家给我们做饭。", "My mother cooks for us at home every day."),
            ("我们八点在教室上课。", "We have class in the classroom at eight."),
        ],
        "mistakes": [
            ("我给妈妈做电话。", "我给妈妈打电话。", "To phone someone is 打电话."),
            ("我晚上在家听电视。", "我晚上在家看电视。", "You watch television with 看."),
            ("她很喜欢看音乐。", "她很喜欢听音乐。", "Music is listened to with 听."),
            ("我们八点在教室吃课。", "我们八点在教室上课。", "To have a class is 上课."),
            ("我每天早上六点睡床。", "我每天早上六点起床。", "Getting out of bed is 起床."),
        ],
        "why": "Each verb keeps its own object: 打电话, 看电视, 看书, 听音乐. Swap the verb and the phrase breaks.",
        "rows": [
            ("我|每天|晚上|给|妈妈|*打*|电话。", "I phone my mother every evening.", "做|吃|洗"),
            ("我们|一起|*看*|电视|吧。", "Let's watch television together.", "听|做|洗"),
            ("我|晚上|常|在|家|*看*|书。", "I often read at home in the evening.", "听|做|洗"),
            ("周末|我|想|去|电影院|*看*|电影。", "At the weekend I want to go to the cinema to watch a film.", "听|做|洗"),
            ("她|很|喜欢|*听*|音乐。", "She likes listening to music very much.", "看|做|洗"),
            ("我们|一边|*唱*|歌，|一边|跳舞。", "We sing while we dance.", "做|吃|洗"),
            ("妈妈|每天|在|家|给|我们|*做*|饭。", "My mother cooks for us at home every day.", "吃|看|洗"),
            ("姐姐|在|卫生间|*洗*|衣服。", "My elder sister is washing clothes in the bathroom.", "做|吃|买"),
            ("我|每天|晚上|在|家|*写*|作业。", "I do my written homework at home every evening.", "吃|喝|洗"),
            ("他|每天|练习|*写*|汉字。", "He practises writing Chinese characters every day.", "听|吃|洗"),
            ("她|汉语|*说*|得|很|流利。", "She speaks Chinese very fluently.", "吃|喝|睡"),
            ("我们|每天|八点|在|教室|*上*|课。", "We have class in the classroom at eight every day.", "吃|洗|睡"),
            ("我们|明天|要|*考*|汉语。", "We are taking a Chinese exam tomorrow.", "吃|喝|睡"),
            ("我|每天|早上|六点|*起*|床。", "I get out of bed at six every morning.", "睡|吃|洗"),
            ("我|每天|晚上|十点|*睡*|觉。", "I go to sleep at ten every evening.", "起|吃|洗"),
            ("我们|中午|一起|去|食堂|*吃*|饭。", "At noon we go to the dining hall together to eat.", "看|洗|听"),
            ("我|每天|早上|*喝*|茶。", "I drink tea every morning.", "吃|看|洗"),
            ("周末|我|常|跟|妈妈|去|商店|*买*|东西。", "At weekends I often go shopping with my mother.", "做|吃|洗"),
            ("我|喜欢|用|照相机|*照*|相。", "I like taking photos with a camera.", "看|吃|洗"),
            ("周末|我|常|跟|朋友|在|公园|*玩儿*|一会儿。", "At weekends I often play in the park with friends for a while.", "上课|考试|看病"),
        ],
    },
    {
        "id": "co-sports",
        "group": "collocation",
        "title": "Sports with hands and feet: 打篮球, 踢足球 …",
        "fa": "ورزش‌ها با دست و پا: 打篮球، 踢足球 …",
        "chinese": "体育活动：打篮球、踢足球、打乒乓球、跑步",
        "scope": "Lessons 1–28",
        "rule": "打 + ball games  ·  踢 + football / shuttlecock  ·  跑 步, 游 泳, 爬 山, 滑 冰",
        "summary": "Choose 打 or 踢 for each sport, and the fixed verbs for the rest.",
        "explanation": "Sports played with the hands or a paddle take 打: 打篮球, 打乒乓球, 打羽毛球, 打网球, 打排球, 打太极拳. Sports played with the feet or by kicking take 踢: 踢足球, 踢毽子. Other activities are fixed pairs: 跑步, 游泳, 爬山, 滑冰, 骑自行车, 做操. A match is counted with 场 (一场篮球比赛); an activity done once is counted with 次 (去两次). To say how well someone plays, repeat the verb before 得: 他打篮球打得很好.",
        "tips": [
            "打 for hand sports: 篮球, 乒乓球, 羽毛球, 网球, 排球, 太极拳.",
            "踢 for foot sports: 足球, 毽子.",
            "跑步, 游泳, 爬山, 滑冰, 骑自行车 are fixed phrases.",
            "一场比赛 (a match), 去两次 (go twice).",
        ],
        "tableTitle": "Sport and its verb",
        "table": [
            ("打篮球", "to play basketball — 我哥哥每天下午打篮球。"),
            ("打乒乓球", "to play table tennis — 我们班很多人会打乒乓球。"),
            ("打羽毛球", "to play badminton — 她每周末去打羽毛球。"),
            ("打网球", "to play tennis — 我们常在一起打网球。"),
            ("打排球", "to play volleyball — 下课以后我们去打排球。"),
            ("打太极拳", "to practise tai chi — 我爸爸会打太极拳。"),
            ("踢足球", "to play football — 我弟弟很喜欢踢足球。"),
            ("踢毽子", "to kick a shuttlecock — 我妹妹不会踢毽子。"),
            ("跑步", "to run — 我每天早上在操场跑步。"),
            ("游泳", "to swim — 夏天我常去游泳馆游泳。"),
            ("爬山", "to climb a mountain — 周末我们一起去爬山。"),
            ("滑冰", "to skate — 冬天我喜欢去公园滑冰。"),
            ("骑自行车", "to ride a bicycle — 我姐姐骑自行车去上班。"),
        ],
        "examples": [
            ("我哥哥每天下午在操场打篮球。", "My elder brother plays basketball on the sports field every afternoon."),
            ("我弟弟很喜欢踢足球。", "My little brother likes playing football very much."),
            ("我爸爸会打太极拳。", "My father can practise tai chi."),
            ("我每天早上在操场跑步。", "I run on the sports field every morning."),
            ("夏天我常去游泳馆游泳。", "In summer I often go swimming at the pool."),
            ("我们明天下午有一场篮球比赛。", "We have a basketball match tomorrow afternoon."),
        ],
        "mistakes": [
            ("我哥哥每天踢篮球。", "我哥哥每天打篮球。", "Basketball is played with the hands, so 打."),
            ("我喜欢打足球。", "我喜欢踢足球。", "Football is played with the feet, so 踢."),
            ("我们去公园跑山。", "我们去公园爬山。", "Climbing a mountain is 爬山."),
            ("她会打毽子。", "她会踢毽子。", "A shuttlecock is kicked, so 踢."),
            ("他打篮球踢得很好。", "他打篮球打得很好。", "Repeat the verb 打 before 得."),
        ],
        "why": "Ball games played with the hands take 打; football and shuttlecock take 踢; the other activities are fixed phrases.",
        "rows": [
            ("我|哥哥|每天|下午|在|操场|*打*|篮球。", "My elder brother plays basketball on the sports field every afternoon.", "踢|跑|做"),
            ("我|弟弟|很|喜欢|*踢*|足球。", "My little brother likes playing football very much.", "打|跑|做"),
            ("我们|班|上|有|很|多|人|会|*打*|乒乓球。", "Many people in our class can play table tennis.", "踢|跑|做"),
            ("她|每个|周末|都|去|体育馆|*打*|羽毛球。", "She goes to the gym to play badminton every weekend.", "踢|跑|做"),
            ("我|爸爸|会|*打*|太极拳。", "My father can practise tai chi.", "踢|跑|做"),
            ("我们|两|个|常|在|一起|*打*|网球。", "The two of us often play tennis together.", "踢|跑|做"),
            ("下课|以后|我们|去|操场|*打*|排球。", "After class we go to the sports field to play volleyball.", "踢|跑|做"),
            ("我|妹妹|不|会|*踢*|毽子。", "My little sister cannot kick a shuttlecock.", "打|跑|做"),
            ("我|每天|早上|在|操场|*跑*|步。", "I run on the sports field every morning.", "踢|打|做"),
            ("夏天|我|常|去|游泳馆|*游*|泳。", "In summer I often go swimming at the pool.", "跑|踢|做"),
            ("周末|我们|一起|去|*爬*|山。", "At the weekend we climb a mountain together.", "坐|做|吃"),
            ("冬天|我|喜欢|去|公园|*滑*|冰。", "In winter I like to go skating in the park.", "跑|踢|做"),
            ("我|姐姐|每天|*骑*|自行车|去|上班。", "My elder sister rides a bicycle to work every day.", "开|看|做"),
            ("爷爷|每天|早上|在|公园|*打*|太极拳。", "Grandpa practises tai chi in the park every morning.", "踢|跑|做"),
            ("他|打|篮球|*打*|得|很|好。", "He plays basketball very well.", "踢|跑|做"),
            ("她|踢|足球|*踢*|得|很|好。", "She plays football very well.", "打|跑|做"),
            ("我|不|会|*游*|泳。", "I cannot swim.", "跑|踢|做"),
            ("我们|每天|下午|都|去|操场|*打*|篮球。", "We go to the sports field to play basketball every afternoon.", "踢|跑|做"),
            ("你|想|不|想|跟|我|一起|去|*打*|乒乓球？", "Would you like to go and play table tennis with me?", "踢|跑|做"),
            ("我|的|爱好|是|*踢*|足球。", "My hobby is playing football.", "打|跑|做"),
        ],
    },
    {
        "id": "co-go",
        "group": "collocation",
        "title": "Going to a place: 去, 到, 来 + place",
        "fa": "رفتن به جایی: 去 / 到 / 来 + جا",
        "chinese": "去、到、来 + 地方：去学校、去公园、到家",
        "scope": "Lessons 1–28",
        "rule": "去 / 到 / 来 + place (+ action)",
        "summary": "Say where you go, how you get there and what you do when you arrive.",
        "explanation": "去 means to go to a place: 去学校, 去公园, 去图书馆, 去超市, 去银行, 去北京. 来 means to come towards the speaker: 来我家玩儿. 到 means to arrive or reach: 到家, 到站, 到机场. The place comes straight after the verb, never before it: 我去学校, not 我学校去. Many 去 sentences add the action done there: 去食堂吃饭, 去图书馆看书, 去银行换钱, 去邮局寄信, 去医院看病, 去操场跑步. To say how you go, put the vehicle or 走路 before 去: 坐地铁去, 坐公共汽车去, 走路去, 骑自行车去. 跟……一起去 means go together with someone.",
        "tips": [
            "去 + place: 去学校, 去公园, 去北京.",
            "到 + place means arrive: 到家, 到站, 到机场.",
            "来 means come towards the speaker: 来我家玩儿.",
            "去 + place + action: 去食堂吃饭, 去图书馆看书.",
            "How you go comes before 去: 坐地铁去, 走路去.",
        ],
        "tableTitle": "Places and what you do there",
        "table": [
            ("去学校", "go to school — 我每天七点去学校上课。"),
            ("去食堂", "go to the dining hall — 中午我去食堂吃午饭。"),
            ("去图书馆", "go to the library — 下午我去图书馆看书。"),
            ("去商店", "go to the shop — 周末我去商店买东西。"),
            ("去银行", "go to the bank — 我要去银行换钱。"),
            ("去邮局", "go to the post office — 他去邮局寄信。"),
            ("去医院", "go to the hospital — 我要去医院看病。"),
            ("去操场", "go to the sports field — 我们去操场跑步。"),
            ("去教室", "go to the classroom — 我去教室上课。"),
            ("去机场", "go to the airport — 他去机场接朋友。"),
            ("到家", "arrive home — 我每天晚上十点到家。"),
            ("到站", "arrive at the station — 火车几点到站？"),
        ],
        "examples": [
            ("我每天七点去学校上课。", "I go to school at seven every day to have class."),
            ("中午我和同学去食堂吃午饭。", "At noon I go to the dining hall with classmates to have lunch."),
            ("下午我去图书馆看书。", "In the afternoon I go to the library to read."),
            ("周末我去商店买东西。", "At the weekend I go to the shop to buy things."),
            ("姐姐坐地铁去上班。", "My elder sister goes to work by underground."),
            ("我每天晚上十点到家。", "I arrive home at ten every evening."),
            ("明天我来你家玩儿。", "I'll come to your home to visit tomorrow."),
        ],
        "mistakes": [
            ("我学校去上课。", "我去学校上课。", "The place follows 去, not the subject."),
            ("我地铁坐去上班。", "我坐地铁去上班。", "坐 + vehicle goes before 去."),
            ("我们去公园走路。", "我们走路去公园。", "The way you go comes before 去."),
            ("我每天七点去课学校上。", "我每天七点去学校上课。", "The action follows the place: 去学校上课."),
        ],
        "why": "Use 去 to go to a place, 来 to come towards the speaker and 到 to arrive; the place follows the verb directly.",
        "rows": [
            ("我|每天|早上|七点|*去*|学校|上课。", "I go to school at seven every morning to have class.", "做|吃|洗"),
            ("中午|我|和|同学|去|食堂|*吃*|午饭。", "At noon I go to the dining hall with classmates to have lunch.", "看|洗|听"),
            ("下午|我|去|图书馆|*看*|书。", "In the afternoon I go to the library to read.", "做|吃|洗"),
            ("周末|我|去|商店|*买*|东西。", "At the weekend I go to the shop to buy things.", "做|吃|洗"),
            ("我|要|去|银行|*换*|钱。", "I am going to the bank to change money.", "做|吃|洗"),
            ("他|去|邮局|*寄*|信。", "He goes to the post office to post a letter.", "做|吃|洗"),
            ("我|感冒|了，|要|去|医院|*看*|病。", "I have a cold and need to go to the hospital to see a doctor.", "做|吃|洗"),
            ("我们|去|操场|*跑*|步。", "We go to the sports field to run.", "做|吃|洗"),
            ("我|去|教室|*上*|课。", "I go to the classroom to have class.", "做|吃|洗"),
            ("晚上|我|去|宿舍|*睡*|觉。", "In the evening I go to the dormitory to sleep.", "做|吃|洗"),
            ("周末|我们|*去*|公园|玩儿。", "At the weekend we go to the park to play.", "做|吃|洗"),
            ("他|去|机场|*接*|朋友。", "He goes to the airport to meet a friend.", "做|吃|洗"),
            ("姐姐|坐|地铁|*去*|上班。", "My elder sister goes to work by underground.", "做|吃|洗"),
            ("我|走路|*去*|学校。", "I walk to school.", "做|吃|洗"),
            ("明天|我|想|*去*|北京|旅行。", "Tomorrow I want to go to Beijing to travel.", "做|吃|洗"),
            ("你|周末|想|*去*|哪儿？", "Where do you want to go at the weekend?", "做|吃|洗"),
            ("我们|一起|*去*|吃饭|吧。", "Let's go and eat together.", "做|洗|睡"),
            ("我|每天|晚上|十点|*到*|家。", "I arrive home at ten every evening.", "做|吃|洗"),
            ("火车|几点|*到*|站？", "What time does the train arrive at the station?", "做|吃|洗"),
            ("飞机|已经|*到*|机场|了。", "The plane has already arrived at the airport.", "做|吃|洗"),
            ("我|明天|*来*|你|家|玩儿。", "I'll come to your home to visit tomorrow.", "做|吃|洗"),
        ],
    },
    {
        "id": "co-talk",
        "group": "collocation",
        "title": "Talking with people: 跟…说话, 给…打电话",
        "fa": "صحبت و ارتباط با دیگران: 跟 … 说话، 给 … 打电话",
        "chinese": "与人交流：跟/和…说话、给…打电话、对…说",
        "scope": "Lessons 1–28",
        "rule": "跟 / 和 + person + 说话 / 聊天儿 / 见面  ·  给 + person + 打电话 / 写信 / 买 …",
        "summary": "Use 跟/和 for the person you become active with, and 给 for the person you do something for.",
        "explanation": "To do something together with someone, or to talk with someone, use 跟 or 和 before the person: 跟朋友聊天儿, 跟妈妈说话, 跟老师见面, 跟同学一起去图书馆. 跟 and 和 are interchangeable here. To do something for someone, or to phone them, use 给: 给妈妈打电话, 给朋友写信, 给妹妹买礼物, 给你发短信. 对 + person + 说 marks who you speak to: 对老师说谢谢. Other useful pairs: 问老师问题, 告诉妈妈一件事, 跟……借书. The person always stands after 跟/给/对 and before the verb: 我给妈妈打电话.",
        "tips": [
            "跟 / 和 + person + 说话, 聊天儿, 见面, 一起……",
            "给 + person + 打电话, 写信, 买礼物, 发短信.",
            "对 + person + 说: 对老师说谢谢.",
            "问 someone a question; 告诉 someone a piece of news.",
            "The person comes right after 跟/给/对, never at the end.",
        ],
        "tableTitle": "Who does what with whom",
        "table": [
            ("跟朋友聊天儿", "chat with a friend — 我昨天跟朋友聊天儿了。"),
            ("跟妈妈说话", "talk with mum — 她常跟妈妈说话。"),
            ("跟老师见面", "meet the teacher — 我昨天跟老师见面了。"),
            ("跟同学一起去", "go together with classmates — 我跟同学一起去图书馆。"),
            ("给妈妈打电话", "phone mum — 我晚上给妈妈打电话。"),
            ("给朋友写信", "write a letter to a friend — 他给朋友写了一封信。"),
            ("给妹妹买礼物", "buy a gift for little sister — 我给妹妹买了礼物。"),
            ("给你发短信", "send you a text message — 我给你发了一个短信。"),
            ("对老师说谢谢", "say thank you to the teacher — 我对老师说了一声谢谢。"),
            ("问老师问题", "ask the teacher a question — 我想问老师一个问题。"),
            ("告诉妈妈一件事", "tell mum something — 我告诉妈妈我明天去北京。"),
        ],
        "examples": [
            ("我昨天跟朋友聊天儿了。", "I chatted with a friend yesterday."),
            ("我晚上给妈妈打电话。", "I phone my mother in the evening."),
            ("我给妹妹买了一个礼物。", "I bought a gift for my little sister."),
            ("我想问你一个问题。", "I want to ask you a question."),
            ("我告诉妈妈我明天去北京。", "I told my mother I am going to Beijing tomorrow."),
            ("我对老师说了一声谢谢。", "I said thank you to the teacher."),
        ],
        "mistakes": [
            ("我给朋友聊天儿。", "我跟朋友聊天儿。", "To chat with someone takes 跟/和, not 给."),
            ("我给老师说话。", "我跟老师说话。", "说话 needs 跟/和 before the person."),
            ("我朋友跟爸爸买了礼物。", "我给爸爸买了礼物。", "To do something for someone, use 给."),
            ("我告诉老师一个问题。", "我问老师一个问题。", "You ask a question with 问; 告诉 gives information."),
            ("我打电话妈妈。", "我给妈妈打电话。", "给 + person + 打电话."),
        ],
        "why": "跟/和 links you to the person you act with; 给 links you to the person you do something for; 对 marks the person you speak to.",
        "rows": [
            ("我|昨天|*跟*|朋友|聊天儿|了。", "I chatted with a friend yesterday.", "给|把|被"),
            ("她|常|*跟*|妈妈|说话。", "She often talks with her mother.", "给|把|被"),
            ("我|想|*跟*|你|一起|去|公园。", "I want to go to the park with you.", "给|把|被"),
            ("明天|我|*跟*|同学|一起|去|图书馆。", "Tomorrow I'll go to the library with classmates.", "给|把|被"),
            ("我|昨天|在|学校|*跟*|老师|见面|了。", "I met the teacher at school yesterday.", "给|把|被"),
            ("老师|让|我们|*跟*|同屋|练习|口语。", "The teacher asked us to practise spoken Chinese with our roommates.", "给|把|被"),
            ("我|晚上|*给*|妈妈|打|电话。", "I phone my mother in the evening.", "把|被|从"),
            ("他|*给*|朋友|写|了|一|封|信。", "He wrote a letter to a friend.", "把|被|从"),
            ("我|*给*|妹妹|买|了|一|个|礼物。", "I bought a gift for my little sister.", "把|被|从"),
            ("我|*给*|你|发|了|一|个|短信。", "I sent you a text message.", "把|被|从"),
            ("我|有|一个|问题|想|*问*|老师。", "I have a question and want to ask the teacher.", "做|吃|洗"),
            ("我|*告诉*|妈妈|我|明天|去|北京。", "I told my mother I am going to Beijing tomorrow.", "说|讲|谈"),
            ("我|*对*|老师|说|了|一|声|谢谢。", "I said thank you to the teacher.", "把|被|从"),
            ("我|*跟*|朋友|一起|吃|饭。", "I eat with a friend.", "给|把|被"),
            ("他|*跟*|我|借|了|一|本|书。", "He borrowed a book from me.", "把|被|对"),
            ("我|昨天|给|你|*打*|了|三|个|电话。", "I phoned you three times yesterday.", "做|吃|洗"),
            ("我|想|*跟*|你|谈|一|件|事。", "I want to talk to you about something.", "给|把|被"),
            ("我们|*跟*|老师|说|了|这个|问题。", "We told the teacher about this problem.", "给|把|被"),
            ("他|*跟*|我|说|他|明天|不|来|了。", "He told me he is not coming tomorrow.", "给|把|被"),
            ("我|*给*|你|介绍|一下|我|的|朋友。", "Let me introduce my friend to you.", "把|被|从"),
        ],
    },
]

# --------------------------------------------------------------------- builder
try:                                    # pypinyin is only needed to rebuild the data
    from pypinyin import Style, pinyin
except ImportError:                     # pragma: no cover
    Style = pinyin = None

CHAR_FIX = {"得": "de", "的": "de", "了": "le", "着": "zhe",
            "吗": "ma", "呢": "ne", "吧": "ba", "啊": "a",
            "只": "zhī"}


def _chunk_py(chunk):
    """One syllable per character, keeping particles and 儿化 correct."""
    if pinyin is None:
        return []
    out = []
    for ch, item in zip(chunk, pinyin(chunk, style=Style.TONE)):
        s = CHAR_FIX.get(ch) or item[0]
        if not s or not s[0].isalpha():
            continue
        if s in ("ér", "er", "r") and out:
            out[-1] = out[-1] + "r"
        else:
            out.append(s)
    return out


def _py(chunks):
    out = []
    for c in chunks:
        out.extend(_chunk_py(c))
    return " ".join(out)


def _shuffle(rnd, seq):
    r = list(seq)
    rnd.shuffle(r)
    return r


def build():
    """Turn every topic into a teaching card plus at least 100 mixed drills."""
    topics = []
    seen_answers = {}
    for ti, p in enumerate(TOPICS):
        rnd = random.Random(7300 + ti * 173)
        rows = []
        for row in p["rows"]:
            raw, en = row[0], row[1]
            ds = [x for x in row[2].split("|") if x]
            raw_chunks = raw.split("|")
            marks = [k for k, c in enumerate(raw_chunks) if c.startswith("*")]
            assert len(marks) == 1, raw
            fi = marks[0]
            chunks = [c.strip("*") for c in raw_chunks]
            focus = chunks[fi]
            assert len(ds) == 3 and len(set(ds)) == 3, raw
            assert focus not in ds, raw
            assert all(ds), raw
            assert "".join(chunks).endswith(("。", "？", "！")), raw
            assert len(chunks) >= 3, raw
            assert fi < len(chunks) - 1, "focus must not carry final punctuation: " + raw
            if p["group"] == "measure":
                assert focus in p["wordwhy"], "%s missing why for %s" % (p["id"], focus)
            rows.append({"chunks": chunks, "en": en, "d": ds, "fi": fi,
                         "focus": focus, "answer": "".join(chunks)})
        for r in rows:
            assert r["answer"] not in seen_answers, "duplicate sentence: " + r["answer"]
            seen_answers[r["answer"]] = 1
        correct_set = {r["answer"] for r in rows}

        def why_for(r):
            if p["group"] == "measure":
                return p["wordwhy"].get(r["focus"], p["why"])
            return p["why"]

        def wrong_sentence(r, di=0):
            return "".join(c if k != r["fi"] else r["d"][di] for k, c in enumerate(r["chunks"]))

        for r in rows:
            bad = wrong_sentence(r, 0)
            assert bad not in correct_set, "distractor makes another correct sentence: " + bad

        prompt = ("Choose the measure word that fits the blank." if p["group"] == "measure"
                  else "Choose the word that fits the blank.")
        items = []
        n = len(rows)
        for i, r in enumerate(rows):
            chunks, fi, focus, ds, en = r["chunks"], r["fi"], r["focus"], r["d"], r["en"]
            why = why_for(r)
            zh = "".join(c if k != fi else "___" for k, c in enumerate(chunks))
            opts = _shuffle(rnd, [focus] + ds)
            items.append({"kind": "mc", "q": prompt,
                          "zh": zh, "options": opts, "answer": opts.index(focus),
                          "why": why, "en": en, "focus": focus})
            items.append({"kind": "fill", "zh": zh, "answer": focus, "accept": [_py([focus])],
                          "en": en, "why": why})
            wrong_tok = ds[0]
            toks = [c if k != fi else wrong_tok for k, c in enumerate(chunks)]
            fixes = _shuffle(rnd, [focus, ds[1], ds[2]])
            items.append({"kind": "fix", "mode": "word", "tokens": toks, "wrong": fi,
                          "fixes": fixes, "answer": fixes.index(focus),
                          "why": why, "en": en})
            items.append({"kind": "build", "words": chunks, "answer": r["answer"],
                          "pinyin": _py(chunks), "en": en,
                          "focus": "Target: " + focus, "why": why})
            if i % 2 == 0:
                items.append({"kind": "tf", "zh": r["answer"], "ok": True, "fix": "",
                              "why": why, "en": en})
            else:
                bad = wrong_sentence(r, 0)
                items.append({"kind": "tf", "zh": bad, "ok": False, "fix": r["answer"],
                              "why": why, "en": en})

        picks = 0
        attempts = 0
        while picks < 6 and attempts < n * 3:
            k = attempts % n
            attempts += 1
            good = rows[k]
            bads = []
            for off in (1, 2, 4):
                r2 = rows[(k + off) % n]
                bads.append(wrong_sentence(r2, 0))
            opts = _shuffle(rnd, [good["answer"]] + bads)
            if len(set(opts)) != 4:
                continue
            if any(o in correct_set for o in opts[0:] if o != good["answer"]):
                continue
            items.append({"kind": "pick", "q": "Which sentence is written correctly?",
                          "options": opts, "answer": opts.index(good["answer"]),
                          "why": why_for(good), "en": good["en"]})
            picks += 1

        counts = {}
        for it in items:
            counts[it["kind"]] = counts.get(it["kind"], 0) + 1
        assert len(items) >= 100, "%s has only %d drills" % (p["id"], len(items))
        for kind in ("mc", "fill", "fix", "build", "tf", "pick"):
            assert counts.get(kind), "%s has no %s drills" % (p["id"], kind)
        topics.append({
            "id": p["id"], "group": p["group"], "title": p["title"],
            "fa": p["fa"], "chinese": p["chinese"], "scope": p["scope"],
            "rule": p["rule"], "summary": p["summary"],
            "explanation": p["explanation"], "why": p["why"],
            "tips": list(p["tips"]),
            "tableTitle": p["tableTitle"],
            "table": [{"head": h, "body": b} for h, b in p["table"]],
            "mistakes": [{"wrong": w, "right": r2, "why": y} for w, r2, y in p["mistakes"]],
            "examples": [{"zh": z, "pinyin": _py([z]), "en": e} for z, e in p["examples"]],
            "counts": counts, "items": items,
        })
    return topics
