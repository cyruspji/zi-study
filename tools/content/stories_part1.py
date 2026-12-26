"""Graded reading stories.

Each story: title, english, band, lines [(chinese, english)], items [(question, "opt|opt|opt|opt", answer, why)].
Bands with later lessons get longer stories and more questions.
"""

STORIES = [
    {
        "title": "我的家",
        "english": "My family",
        "band": 0,
        "lines": [
            ("我叫王明，我是中国人。", "My name is Wang Ming. I am Chinese."),
            ("我家有四口人：爸爸、妈妈、姐姐和我。", "There are four people in my family: Dad, Mum, my elder sister and me."),
            ("我爸爸是大夫，他在医院工作。", "My dad is a doctor; he works at a hospital."),
            ("我妈妈是老师，她在学校教汉语。", "My mum is a teacher; she teaches Chinese at a school."),
            ("我姐姐是大学生，她在法国学习法语。", "My elder sister is a university student; she studies French in France."),
            ("我们都很喜欢学习，我爸爸也学习英语。", "We all like studying, and my dad is learning English too."),
        ],
        "items": [
            ("王明家有几口人？", "三口人|四口人|五口人|两口人", 1, "爸爸、妈妈、姐姐和王明，一共四口人。"),
            ("王明的爸爸做什么工作？", "他是老师。|他是学生。|他是大夫。|他在法国学习。", 2, "我爸爸是大夫 — he is a doctor."),
            ("王明的姐姐在哪儿学习？", "在中国|在日本|在法国|在医院", 2, "她在法国学习法语 — she is in France."),
            ("王明和他姐姐都是学生吗？", "是，他们都是学生。|不是，他姐姐是大夫。|不是，王明是老师。|不是，他姐姐是老师。", 0, "姐姐是大学生，王明也是学生。"),
        ],
    },
    {
        "title": "我的汉语老师",
        "english": "My Chinese teacher",
        "band": 0,
        "lines": [
            ("我的汉语老师叫李老师。", "My Chinese teacher is called Ms Li."),
            ("她是中国人，她家在北京。", "She is Chinese, and her family is in Beijing."),
            ("李老师有很多汉语书，也有很多词典。", "Ms Li has a lot of Chinese books and a lot of dictionaries."),
            ("她教我们汉语，也教我们写汉字。", "She teaches us Chinese and also teaches us to write characters."),
            ("我们班有二十个学生，他们都是我的好朋友。", "There are twenty students in our class, and they are all good friends of mine."),
            ("今天是她生日，我们送她一张照片和一支笔。", "Today is her birthday; we are giving her a photo and a pen."),
        ],
        "items": [
            ("李老师是哪国人？", "美国人|法国人|中国人|日本人", 2, "她是中国人。"),
            ("李老师教学生什么？", "法语和英语|汉语和写汉字|数学|看病", 1, "她教我们汉语，也教我们写汉字。"),
            ("李老师的家在哪儿？", "在北京|在上海|在法国|在学校", 0, "她家在北京。"),
            ("学生们送李老师什么？", "两本词典|一张照片和一支笔|三本书|一个本子", 1, "我们送她一张照片和一支笔。"),
        ],
    },
    {
        "title": "我的同学张东",
        "english": "My classmate Zhang Dong",
        "band": 0,
        "lines": [
            ("我有一个男同学，他叫张东。", "I have a male classmate; his name is Zhang Dong."),
            ("张东是加拿大人，他家在加拿大的一个城市。", "Zhang Dong is Canadian; his family is in a city in Canada."),
            ("他在我们学校学习汉语，他也有很多中国朋友。", "He studies Chinese at our school, and he also has many Chinese friends."),
            ("我们每天上午一起上课，下午一起做作业。", "We go to class together every morning and do our homework together in the afternoon."),
            ("他有一个妹妹，她也是我们学校的学生。", "He has a younger sister; she is a student at our school too."),
            ("周末我们一起去公园玩儿，我们都很高兴。", "At the weekend we go to the park together; we are all very happy."),
        ],
        "items": [
            ("张东是哪国人？", "中国人|加拿大人|法国人|日本人", 1, "张东是加拿大人。"),
            ("张东和他的中国朋友什么时候一起做作业？", "上午|晚上|下午|中午", 2, "每天下午一起做作业。"),
            ("张东的妹妹在哪儿学习？", "在加拿大|在他们学校|在中国|在公园", 1, "她也是我们学校的学生。"),
            ("张东和“我”周末去什么地方？", "去学校|去超市|去公园|去词典店", 2, "周末我们一起去公园玩儿。"),
        ],
    },
    {
        "title": "我的宿舍",
        "english": "My dormitory",
        "band": 1,
        "lines": [
            ("我在学校的宿舍住。", "I live in the school dormitory."),
            ("我的宿舍在五楼，房间不大，但是很干净。", "My room is on the fifth floor. It isn't big, but it's very clean."),
            ("房间里有两张床、一张桌子和一个书架。", "In the room there are two beds, a desk and a bookshelf."),
            ("我每天早上六点半起床，上午我有四节课。", "I get up at half past six every morning, and I have four classes in the morning."),
            ("下午我在宿舍学习汉语，有时候去图书馆。", "In the afternoon I study Chinese in my room, and sometimes I go to the library."),
            ("晚上十点我睡觉，我每天都很高兴。", "At ten at night I go to sleep. I am happy every day."),
        ],
        "items": [
            ("“我”的宿舍在几楼？", "三楼|四楼|五楼|六楼", 2, "我的宿舍在五楼。"),
            ("房间里有什么？", "两张床、一张桌子和一个书架|三张桌子和两张床|一个电话和两张床|两张桌子和一个书架", 0, "房间里有两张床、一张桌子和一个书架。"),
            ("“我”每天几点起床？", "五点|六点半|七点|八点", 1, "每天早上六点半起床。"),
            ("下午“我”有时候去什么地方？", "去公园|去书店|去图书馆|去银行", 2, "有时候去图书馆。"),
        ],
    },
    {
        "title": "我的一天",
        "english": "My day",
        "band": 1,
        "lines": [
            ("今天是星期一，我早上六点起床。", "Today is Monday. I get up at six in the morning."),
            ("七点我在宿舍吃早饭，然后去教室。", "At seven I have breakfast in my room, then I go to the classroom."),
            ("上午八点到十二点我有汉语课和英语课。", "From eight to twelve I have Chinese and English classes."),
            ("中午我和同学去食堂吃饭，食堂的饭很便宜。", "At noon I eat with my classmates in the canteen; the food there is cheap."),
            ("下午我在图书馆看书，四点到五点我复习汉字。", "In the afternoon I read in the library; from four to five I revise characters."),
            ("晚上我在房间听录音，十点睡觉。", "In the evening I listen to recordings in my room and go to sleep at ten."),
            ("我每天的课很多，但是我喜欢学习汉语。", "I have a lot of classes every day, but I like studying Chinese."),
        ],
        "items": [
            ("“我”几点吃早饭？", "六点|七点|八点|十点", 1, "七点吃早饭。"),
            ("上午“我”有什么课？", "汉语课和法语课|英语课和法语课|汉语课和英语课|只有汉语课", 2, "上午八点到十二点我有汉语课和英语课。"),
            ("下午四点到五点“我”做什么？", "去食堂吃饭|复习汉字|听录音|去公园", 1, "四点到五点我复习汉字。"),
            ("“我”觉得食堂的饭怎么样？", "很贵|很好吃但是很贵|很便宜|不好吃", 2, "食堂的饭很便宜。"),
        ],
    },
    {
        "title": "去超市买东西",
        "english": "Shopping at the supermarket",
        "band": 2,
        "lines": [
            ("今天下午我和同学小王去超市买东西。", "This afternoon my classmate Xiao Wang and I went to the supermarket."),
            ("超市在学校旁边，走路只要十分钟。", "The supermarket is next to the school — only ten minutes on foot."),
            ("我们先买了两斤苹果和三斤香蕉。", "First we bought two jin of apples and three jin of bananas."),
            ("小王要买一点儿面包和两瓶啤酒，我要买一包茶。", "Xiao Wang wanted a little bread and two bottles of beer; I wanted a packet of tea."),
            ("超市的东西不太贵，我们一共花了三十八块。", "Things in the supermarket are not very expensive; we spent thirty-eight yuan altogether."),
            ("回家的路上，小王说这个超市的水果很新鲜。", "On the way home Xiao Wang said the fruit in this supermarket is very fresh."),
            ("我说下次我们再去买一点儿苹果，他高兴地说好。", "I said we should come back for some more apples, and he happily agreed."),
        ],
        "items": [
            ("超市在哪儿？", "在学校旁边|在学校里面|在学校东边很远的地方|在小王家里", 0, "超市在学校旁边。"),
            ("他们走路去超市要多少时间？", "五分钟|十分钟|二十分钟|半个小时", 1, "走路只要十分钟。"),
            ("小王要买什么？", "两斤苹果和三斤香蕉|一点儿面包和两瓶啤酒|一包茶和两瓶啤酒|两瓶啤酒和一包茶", 1, "小王要买一点儿面包和两瓶啤酒。"),
            ("他们一共花了多少钱？", "二十八块|三十块|三十八块|八十八块", 2, "我们一共花了三十八块。"),
            ("小王觉得超市的水果怎么样？", "很贵|很新鲜|不太新鲜|不太好吃", 1, "小王说这个超市的水果很新鲜。"),
        ],
    },
    {
        "title": "在饭馆吃饭",
        "english": "Eating at a restaurant",
        "band": 2,
        "lines": [
            ("昨天是我朋友的生日，我们七个人去饭馆吃饭。", "Yesterday was my friend's birthday; the seven of us went to a restaurant."),
            ("那个饭馆不大，但是人很多，我们在外边等了十分钟。", "The restaurant wasn't big but there were a lot of people; we waited outside for ten minutes."),
            ("我们点了一个鱼、两个菜和很多饺子。", "We ordered one fish, two vegetable dishes and a lot of dumplings."),
            ("我朋友很喜欢吃饺子，他说这里的饺子比他家的好吃。", "My friend loves dumplings and said the ones here taste better than those at home."),
            ("我还点了一瓶茶，因为我不喝啤酒。", "I also ordered a bottle of tea because I don't drink beer."),
            ("吃饭的时候我们都说：祝你生日快乐！", "While we ate we all said: happy birthday to you!"),
            ("最后我买了一小块蛋糕，饭馆的人说这个不要钱。", "At the end I bought a small piece of cake; the people at the restaurant said it was free."),
        ],
        "items": [
            ("他们为什么去饭馆？", "因为饭馆很便宜|因为昨天是朋友的生日|因为他们都不吃饭|因为饭馆在他们家", 1, "昨天是我朋友的生日。"),
            ("他们在饭馆外边等了多长时间？", "五分钟|十分钟|二十分钟|七分钟", 1, "我们在外边等了十分钟。"),
            ("他们点了什么？", "一个鱼、两个菜和很多饺子|两个鱼和很多菜|只有饺子|一个鱼和两瓶啤酒", 0, "我们点了一个鱼、两个菜和很多饺子。"),
            ("“我”为什么点茶？", "因为茶比啤酒便宜|因为“我”不喝啤酒|因为饭馆没有啤酒|因为朋友不喝茶", 1, "因为我不喝啤酒。"),
            ("饭馆的人怎么收蛋糕的钱？", "要了十块钱|要了八块钱|不要钱|要了三十八块", 2, "饭馆的人说这个不要钱。"),
        ],
    },
]
