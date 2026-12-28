# -*- coding: utf-8 -*-
"""Grammar Lab content: teaching notes + drill banks for every grammar lesson.

Each point has:
  id, title, chinese, book, scope, structure, summary, explanation, why,
  tips[], mistakes[(wrong, right, why)], examples[(zh, en)],
  d  = default three distractors (pipe separated)
  s[] = drill sentences: (chunked sentence, english[, distractors])
        The chunk carrying the grammar point is marked with a leading *.
Every sentence is turned into six kinds of drill by build() at the bottom.
"""
import random

P_A = [
    {
        "id": "shi",
        "title": "Statements with 是",
        "chinese": "“是”字句",
        "book": "Book One",
        "scope": "Lessons 1–4",
        "structure": "Subject + 是 + noun  ·  Subject + 不是 + noun",
        "summary": "Link a subject to a noun, a name, a job or a nationality.",
        "explanation": "是 works like the English verb “to be”: it stands between the subject and the noun that identifies it. It never changes form — 我是, 他是, 我们是 all use the same 是. To say “is not”, put 不 in front of it: 不是. To ask a yes–no question, add 吗 at the end instead of moving anything. Adjectives do not use 是 at all: 我很好, not 我是好. The pattern also covers names (我叫…), jobs (他是大夫) and countries (我是中国人).",
        "why": "是 must stand between the subject and the noun it identifies. 有, 在 and 和 cannot link two nouns in this way.",
        "tips": [
            "是 never changes for person or number: 我是 / 他是 / 我们是.",
            "Adjectives take 很, never 是: 我很好.",
            "Country + 人 = a person from that country: 中国 → 中国人.",
            "Whose: 谁的, e.g. 这是谁的书？",
        ],
        "mistakes": [
            ("我是好。", "我很好。", "With an adjective, use 很, never 是."),
            ("他是我学生吗？", "他是我的学生吗？", "A possessive needs 的: 我的学生."),
            ("这不是我书。", "这不是我的书。", "Owner + 的 + noun: 我的书."),
            ("你是哪国人吗？", "你是哪国人？", "Question words like 哪 never mix with 吗."),
        ],
        "examples": [
            ("我是中国人。", "I am Chinese."),
            ("他是我们的汉语老师。", "He is our Chinese teacher."),
            ("这不是我的书。", "This is not my book."),
            ("你是学生吗？", "Are you a student?"),
            ("那是我妈妈的词典。", "That is my mother's dictionary."),
        ],
        "d": "有|在|和",
        "s": [
            ("我|*是|学生。", "I am a student."),
            ("他|*是|我的|汉语|老师。", "He is my Chinese teacher."),
            ("这|*是|我|妈妈|的|词典。", "This is my mother's dictionary."),
            ("你|*是|哪国|人？", "Which country are you from?"),
            ("她|*是|大夫。", "She is a doctor."),
            ("那|*是|我|哥哥|的|自行车。", "That is my elder brother's bicycle."),
            ("你|*是|法国人|吗？", "Are you French?"),
            ("这|*是|他的|本子。", "This is his notebook."),
            ("我|*是|这个班|的|学生。", "I am a student in this class."),
            ("我|*是|留学生，他|是|老师。", "I am an international student; he is a teacher."),
            ("那|*是|哪国|的|地图？", "Which country's map is that?"),
            ("她|*是|我|妹妹。", "She is my younger sister."),
            ("他们|*是|我们|学校|的|学生。", "They are students at our school."),
            ("这|*是|我|的|汉语|词典。", "This is my Chinese dictionary."),
            ("那|位|*是|我们|的|汉语|老师。", "That person is our Chinese teacher."),
            ("我|*是|中国人，我|朋友|是|日本人。", "I am Chinese and my friend is Japanese."),
            ("这|*是|一个|很|好|的|学校。", "This is a very good school."),
            ("这|*是|谁|的|照片？", "Whose photo is this?"),
            ("我们|*是|同屋。", "We are roommates."),
            ("那|*是|我|爸爸|的|照片。", "That is a photo of my father."),
        ],
    },
    {
        "id": "neg",
        "title": "Saying no with 不 and 没有",
        "chinese": "否定句：不、没有",
        "book": "Book One",
        "scope": "Lessons 1–5",
        "structure": "不 + verb / adjective  ·  没有 + noun  ·  没 + verb (past)",
        "summary": "Negate habits, adjectives and possession with the right word.",
        "explanation": "不 negates what you do regularly, what you want, and what something is: 我不喝茶, 他不忙, 我不是老师. It also goes before a modal verb: 我不会开车, 我不能去. 没有 negates possession (我没有哥哥) and completed actions in the past (我没去). The form 不有 does not exist — possession is always negated with 没有. In the past 没有 may shorten to 没 before a verb, and the sentence then has no 了.",
        "why": "不 negates habits, adjectives, 是 and modal verbs; 没有 (or 没) negates possession and completed past actions.",
        "tips": [
            "不有 is never correct — say 没有.",
            "Negative past: 我没去 (no 了).",
            "不 goes before the modal verb: 不会开车, 不能去.",
            "Adjectives take 不 directly: 不忙, 不贵, 不好.",
        ],
        "mistakes": [
            ("我不有哥哥。", "我没有哥哥。", "Possession is negated with 没有."),
            ("我昨天没去了。", "我昨天没去。", "没有 / 没 sentences drop 了."),
            ("他不很忙。", "他不忙。", "不 replaces 很, it never stands in front of it."),
            ("我不喝茶了。", "我不喝茶。", "A habit takes 不 on its own — no 了."),
        ],
        "examples": [
            ("我不喝茶。", "I don't drink tea."),
            ("他没有哥哥。", "He doesn't have an elder brother."),
            ("这个字我不认识。", "I don't know this character."),
            ("昨天我没去公园。", "I didn't go to the park yesterday."),
            ("我不会开车。", "I cannot drive."),
        ],
        "d": "没|都|很",
        "s": [
            ("我|*不|喝茶。", "I don't drink tea.", "没|都|很"),
            ("他|*不是|老师。", "He is not a teacher.", "不|没有|不的"),
            ("我|*没有|哥哥。", "I don't have an elder brother.", "不|不有|不是"),
            ("她|*不|喜欢|喝|咖啡。", "She doesn't like drinking coffee.", "没|很|都"),
            ("我|今天|*不|上课。", "I have no class today.", "没|都|很"),
            ("这个|字|我|*不|认识。", "I don't know this character.", "没|都|很"),
            ("我们|学校|*没有|图书馆。", "Our school doesn't have a library.", "不|没|不是"),
            ("他|*没|买|那本|书。", "He didn't buy that book.", "不|没有|都"),
            ("我|昨天|*没|去|公园。", "I didn't go to the park yesterday.", "不|没有|都"),
            ("他|*没|吃|早饭。", "He didn't have breakfast.", "不|没有|都"),
            ("你|*不|忙|吗？", "Aren't you busy?", "没|都|很"),
            ("这个|菜|*不|太|辣。", "This dish isn't very spicy.", "没|都|很"),
            ("我|*不|会|开车。", "I can't drive.", "没|都|很"),
            ("他|*没有|来|上课。", "He didn't come to class.", "不|没|不是"),
            ("昨天|我|*没有|做|作业。", "Yesterday I didn't do my homework.", "不|没|不是"),
            ("我|*不|知道|他|的|电话。", "I don't know his phone number.", "没|都|很"),
            ("他|*不|是|我们|班|的|学生。", "He is not a student in our class.", "没|别|都"),
            ("这本书|*不|贵。", "This book is not expensive.", "没|都|很"),
            ("我|*不|想|喝|酒。", "I don't want to drink alcohol.", "没|都|很"),
            ("他|*没有|钱|买|汽车。", "He doesn't have the money to buy a car.", "不|不有|不是"),
        ],
    },
    {
        "id": "q",
        "title": "Questions with 吗, 呢 and question words",
        "chinese": "疑问句",
        "book": "Book One",
        "scope": "Lessons 1–9",
        "structure": "Statement + 吗？ · Statement + 呢？ · Question word where the answer goes",
        "summary": "Ask yes–no questions, send a question back, and ask for details.",
        "explanation": "The easiest yes–no question adds 吗 to the end of a statement: 你是学生吗？ The word order does not change and nothing is dropped — 吗 is simply added. 呢 sends the same question back to the other person: 我很好，你呢？ For details, put a question word (什么, 谁, 哪儿, 哪, 怎么, 几, 多少) exactly where the answer would stand: 你叫什么名字？ → 我叫……; 你去哪儿？ → 我去学校. A sentence already holding a question word never takes 吗.",
        "why": "吗 closes a yes–no question, question words sit in the answer's position, and 呢 asks “and you / and that one?”.",
        "tips": [
            "Never mix 吗 with a question word: 你去哪儿吗 ✗.",
            "几 needs a measure word: 几个人, 几点, 几本书.",
            "多少 asks for a larger or unknown number.",
            "Noun + 呢 = “and that one?”: 你呢？ 这本书呢？",
        ],
        "mistakes": [
            ("你去哪儿吗？", "你去哪儿？", "A question word already makes the question — no 吗."),
            ("你叫谁名字？", "你叫什么名字？", "叫什么名字 asks for a name; 谁 asks for a person."),
            ("这有多少书？", "这里有多少本书？", "多少 needs a measure word before the noun."),
            ("你是学生什么？", "你是什么人？", "The question word replaces the thing you ask about."),
        ],
        "examples": [
            ("你是学生吗？", "Are you a student?"),
            ("我很好，你呢？", "I'm fine, and you?"),
            ("这个字怎么写？", "How do you write this character?"),
            ("谁是你们的汉语老师？", "Who is your Chinese teacher?"),
            ("你们班有多少个学生？", "How many students are in your class?"),
        ],
        "d": "呢|吧|了",
        "s": [
            ("你|是|学生|*吗？", "Are you a student?", "呢|吧|了"),
            ("他|是|老师|*吗？", "Is he a teacher?", "呢|吧|了"),
            ("你|叫|*什么|名字？", "What is your name?", "谁|哪|几"),
            ("*谁|是|你们|的|汉语|老师？", "Who is your Chinese teacher?", "什么|哪|怎么"),
            ("你|去|*哪儿？", "Where are you going?", "什么|谁|几"),
            ("你|*怎么|去|学校？", "How do you go to school?", "什么|谁|哪"),
            ("你们班|有|*多少|个|学生？", "How many students are in your class?", "什么|谁|哪"),
            ("你|每天|*几|点|起床？", "What time do you get up every day?", "什么|谁|哪"),
            ("这|是|*什么|书？", "What book is this?", "谁|哪|怎么"),
            ("你|今天|*怎么样？", "How are you today?", "怎么|什么|哪"),
            ("我|很|好，你|*呢？", "I'm fine, and you?", "吗|吧|了"),
            ("你|*哪|天|有|课？", "Which days do you have class?", "什么|谁|几"),
            ("她|是|*哪|国|人？", "Which country is she from?", "什么|谁|几"),
            ("你|喜欢|吃|*什么|菜？", "What food do you like to eat?", "谁|哪|几"),
            ("你|的|电话|号|是|*多少？", "What is your phone number?", "什么|怎么|谁"),
            ("这|是|*谁|的|本子？", "Whose notebook is this?", "什么|哪|怎么"),
            ("你们|班|有|*几|个|学生？", "How many students does your class have?", "什么|谁|哪"),
            ("你|明天|去|公园|*吗？", "Are you going to the park tomorrow?", "呢|吧|了"),
            ("这|个|字|*怎么|写？", "How do you write this character?", "什么|谁|哪"),
            ("你|*哪|国|人？", "Which country are you from?", "什么|谁|几"),
        ],
    },
    {
        "id": "de",
        "title": "Possession and linking with 的",
        "chinese": "“的”字短语",
        "book": "Book One",
        "scope": "Lessons 2–8",
        "structure": "Owner + 的 + noun  ·  Description + 的 + noun",
        "summary": "Show who owns something, and attach a description to a noun.",
        "explanation": "的 marks the owner and stands between the owner and the thing owned: 我的书, 我妈妈的词典, 我们学校的图书馆. The owner can be a pronoun, a name, a person or a place — 的 never changes. When the thing is already clear, the noun can be left out: 这本书是我哥哥的. 的 also links a description to a noun: 很好的学校, 很便宜的东西. Keep it apart from 得 (which follows a verb: 跑得很快) and 地 (which precedes a verb: 高兴地说).",
        "why": "的 links owner + noun, or description + noun. 得 follows a verb and 地 comes before one, so neither can stand in this slot.",
        "tips": [
            "Owner first, then 的, then the thing: 我 的 书.",
            "Repeat 的 with each owner: 我和他的书.",
            "The noun may be dropped: 这本书是我的.",
            "得 after a verb, 地 before a verb — 的 only before a noun.",
        ],
        "mistakes": [
            ("这是我得词典。", "这是我的词典。", "得 belongs after a verb (跑得很快), never before a noun."),
            ("这是我妈妈词典。", "这是我妈妈的词典。", "Owner + 的 + thing: 我妈妈的词典."),
            ("他谁的本子？", "这是谁的本子？", "Ask 谁的 + noun with 这是 / 那是."),
            ("我妈妈很好的人。", "我妈妈是很好的人。", "Describing a person needs 是 … 的 or a 的-phrase after the noun."),
        ],
        "examples": [
            ("这是我的本子。", "This is my notebook."),
            ("他的自行车很好。", "His bicycle is very good."),
            ("我们学校的图书馆不大。", "Our school's library is not big."),
            ("这本书是我哥哥的。", "This book is my elder brother's."),
            ("这是谁的照片？", "Whose photo is this?"),
        ],
        "d": "得|地|了",
        "s": [
            ("这|是|我|*的|书。", "This is my book."),
            ("他|*的|自行车|很|好。", "His bicycle is very good."),
            ("我|*的|汉语|老师|是|中国人。", "My Chinese teacher is Chinese."),
            ("这|本|词典|是|我|哥哥|*的。", "This dictionary is my elder brother's."),
            ("你|*的|生日|是|几月|几号？", "When is your birthday?"),
            ("那|是|谁|*的|本子？", "Whose notebook is that?"),
            ("我们|班|*的|学生|都|很|好。", "The students in our class are all very good."),
            ("我|喜欢|这个|城市|*的|天气。", "I like the weather in this city."),
            ("他|*的|名字|叫|什么？", "What is his name?"),
            ("这|是|我们|学校|*的|图书馆。", "This is our school's library."),
            ("我|*的|房间|不|大。", "My room is not big."),
            ("老师|*的|问题|很|难。", "The teacher's question is very difficult."),
            ("你|*的|手机|在|哪儿？", "Where is your phone?"),
            ("这些|是|我|*的|书。", "These are my books."),
            ("他|*的|妹妹|是|学生。", "His younger sister is a student."),
            ("这|个|商店|*的|东西|很|便宜。", "The things in this shop are cheap."),
            ("我|朋友|*的|孩子|今年|五岁。", "My friend's child is five this year."),
            ("你|*的|照片|在|墙|上。", "Your photo is on the wall."),
            ("我|爸爸|*的|工作|很|忙。", "My father's work is very busy."),
            ("这|些|书|都|是|我|*的。", "All these books are mine."),
        ],
    },
]

P_B = [
    {
        "id": "mw",
        "title": "Measure words",
        "chinese": "量词",
        "book": "Book One",
        "scope": "Lessons 2–10",
        "structure": "Number + measure word + noun  ·  这 / 那 + measure word + noun",
        "summary": "Count nouns with the measure word that belongs to them.",
        "explanation": "Every time you count or point at a noun in Chinese, a measure word steps in between the number and the noun: 三本书, 两个学生, 五件衣服. 个 is the default and works with people and most objects. The others are chosen by shape or by what the thing is: 本 for books, 张 for flat things (maps, tickets, tables), 支 for pens and long thin objects, 件 for clothes and matters, 辆 for vehicles, 口 for the people in a family, 把 for chairs and things with a handle, 封 for letters, 门 for courses, 首 for songs, 层 for floors, 斤 for weight. 这 and 那 also take a measure word: 这个人, 那本书.",
        "why": "The measure word has to match the noun. A number or 这/那 can never stand directly in front of the noun.",
        "tips": [
            "个 is the safe default; learn 本 / 张 / 支 / 件 / 辆 by heart.",
            "有 + number + measure word + noun: 我们班有二十个学生.",
            "几 and 多少 also need a measure word: 几个学生, 多少本书.",
            "Two is 两 before a measure word: 两个人, never 二人.",
        ],
        "mistakes": [
            ("我有三书。", "我有三本书。", "A number cannot stand directly before a noun."),
            ("我买了两件书。", "我买了两本书。", "Books take 本; 件 is for clothes."),
            ("我们班有二十个学生们。", "我们班有二十个学生。", "After a measure word the noun stays singular."),
            ("两个车", "两辆车", "Vehicles take 辆."),
        ],
        "examples": [
            ("我买了三本书。", "I bought three books."),
            ("这张地图是他的。", "This map is his."),
            ("我有两支笔。", "I have two pens."),
            ("我买了一件衣服。", "I bought a piece of clothing."),
            ("我家有四口人。", "There are four people in my family."),
        ],
        "d": "个|本|张",
        "s": [
            ("我|有|两|*本|汉语|书。", "I have two Chinese books.", "个|张|支"),
            ("这|是|一|*张|地图。", "This is a map.", "本|个|支"),
            ("他|有|三|*支|笔。", "He has three pens.", "本|张|个"),
            ("我|家|有|四|*口|人。", "There are four people in my family.", "只|本|张"),
            ("那|是|一|*辆|自行车。", "That is a bicycle.", "个|本|张"),
            ("我|买|了|一|*件|衣服。", "I bought a piece of clothing.", "个|张|本"),
            ("我们|班|有|二十|*个|学生。", "Our class has twenty students.", "口|只|本"),
            ("桌子|上|有|一|*本|词典。", "There is a dictionary on the table.", "个|张|支"),
            ("我|买|了|两|*斤|苹果。", "I bought two jin of apples.", "个|本|张"),
            ("我|给|他|写|了|一|*封|信。", "I wrote him a letter.", "本|张|个"),
            ("我|这个|学期|有|三|*门|课。", "I have three courses this term.", "个|本|节"),
            ("这|*首|歌|我|会|唱。", "I can sing this song.", "本|张|个"),
            ("我|家|有|两|*把|椅子。", "There are two chairs in my home.", "个|张|件"),
            ("我|要|一|*个|包子。", "I want one steamed bun.", "本|张|件"),
            ("桌子|上|有|三|*本|书。", "There are three books on the table.", "个|张|支"),
            ("学校|里|有|两|*个|食堂。", "There are two dining halls in the school.", "本|张|件"),
            ("我|买|了|一|*张|车票。", "I bought a bus ticket.", "本|个|支"),
            ("我|家|有|五|*口|人。", "There are five people in my family.", "只|本|张"),
            ("我|弟弟|今年|十|*岁。", "My younger brother is ten this year.", "个|口|本"),
            ("这|个|班|有|三|*个|女|学生。", "There are three female students in this class.", "只|本|张"),
        ],
    },
    {
        "id": "adj",
        "title": "Degree: 太……了 and 有点儿",
        "chinese": "程度副词",
        "book": "Book One",
        "scope": "Lessons 5–11",
        "structure": "太 + adjective + 了  ·  有点儿 + adjective  ·  很 / 非常 / 比较 / 最 + adjective",
        "summary": "Say how hot, expensive or cold something is.",
        "explanation": "Chinese adjectives are predicates on their own — no 是 is needed: 今天很热. The degree word stands before the adjective: 很 (very), 非常 (extremely), 比较 (rather), 最 (most). 太 goes before the adjective and pulls 了 to the end of the sentence: 这个太贵了. That 了 is part of the pattern and cannot be dropped. 有点儿 (a little, slightly) also comes before the adjective and usually carries a complaint: 今天有点儿冷. Do not mix it up with 一点儿, which comes after the adjective: 便宜一点儿.",
        "why": "太……了 is a frame — 太 in front of the adjective and 了 at the end of the sentence. 有点儿 stands before the adjective, 一点儿 after it.",
        "tips": [
            "No 是 with adjectives: 我很好, not 我是好.",
            "太贵了 needs 了 at the end — 这个太贵 ✗.",
            "有点儿冷 (before) but 便宜一点儿 (after).",
            "最 / 非常 / 比较 also stand before the adjective.",
        ],
        "mistakes": [
            ("这个太贵。", "这个太贵了。", "The 太 pattern always finishes with 了."),
            ("今天一点儿冷。", "今天有点儿冷。", "有点儿 = a little, and it goes before the adjective."),
            ("我是很高兴。", "我很高兴。", "No 是 before an adjective."),
            ("今天很太冷。", "今天太冷了。", "很 and 太 do not stack — pick one degree word."),
        ],
        "examples": [
            ("今天很热。", "It is very hot today."),
            ("这个太贵了。", "This is too expensive."),
            ("今天有点儿冷。", "It is a little cold today."),
            ("这个字比较容易。", "This character is rather easy."),
            ("这件衣服最贵。", "This piece of clothing is the most expensive."),
        ],
        "d": "吗|的|呢",
        "s": [
            ("这个|太|贵|*了。", "This is too expensive.", "吗|的|呢"),
            ("今天|太|热|*了。", "It is too hot today.", "吗|的|呢"),
            ("这|件|衣服|太|大|*了。", "This piece of clothing is too big.", "吗|的|呢"),
            ("那个|饭店|太|远|*了。", "That restaurant is too far away.", "吗|的|呢"),
            ("我们|班|的|教室|太|小|*了。", "Our classroom is too small.", "吗|的|呢"),
            ("今天|的|作业|太|多|*了。", "There is too much homework today.", "吗|的|呢"),
            ("这个|包子|太|小|*了。", "This steamed bun is too small.", "吗|的|呢"),
            ("他|太|忙|*了。", "He is too busy.", "吗|的|呢"),
            ("昨天|太|热|*了。", "Yesterday was too hot.", "吗|的|呢"),
            ("这|件|衣服|太|贵|*了，我|不|买。", "This piece of clothing is too expensive, so I won't buy it.", "吗|的|呢"),
            ("今天|*有点儿|冷。", "It is a little cold today.", "一点儿|很多|很少"),
            ("这个|菜|*有点儿|辣。", "This dish is a little spicy.", "一点儿|很多|很少"),
            ("这|件|衣服|*有点儿|贵。", "This piece of clothing is a little expensive.", "一点儿|很多|很少"),
            ("我|今天|*有点儿|忙。", "I am a little busy today.", "一点儿|很多|很少"),
            ("他|今天|*有点儿|不|高兴。", "He is a little unhappy today.", "一点儿|很多|很少"),
            ("这个|字|*有点儿|难。", "This character is a little difficult.", "一点儿|很多|很少"),
            ("今天|我|*有点儿|累。", "I am a little tired today.", "一点儿|很多|很少"),
            ("这个|房间|*有点儿|小。", "This room is a little small.", "一点儿|很多|很少"),
            ("这个|句子|*有点儿|长。", "This sentence is a little long.", "一点儿|很多|很少"),
            ("明天|*有点儿|冷。", "Tomorrow will be a little cold.", "一点儿|很多|很少"),
        ],
    },
    {
        "id": "tp",
        "title": "Time and place before the verb",
        "chinese": "时间与地点",
        "book": "Book One",
        "scope": "Lessons 5–8",
        "structure": "Subject + time + 在 + place + verb + object",
        "summary": "Put when and where in front of the action.",
        "explanation": "A Chinese sentence moves from the widest background to the action: who, when, where, then what happens. Time words (今天, 明天, 现在, 每天, 星期六, 上午) come right after the subject and never at the end of the sentence. A place where something happens is introduced by 在 and stands before the verb: 我在学校学习汉语. 在 on its own also makes a simple sentence: 我在学校, 他在家. A destination, by contrast, follows a verb such as 去 or 到.",
        "why": "Time and place come before the verb. 在 + place can never follow the verb it describes.",
        "tips": [
            "Word order: 谁 + 什么时候 + 在哪儿 + 做什么.",
            "Time words: 今天, 明天, 现在, 每天, 星期天, 上午.",
            "在 + place + action: 我在图书馆看书.",
            "去 / 到 + place goes after the verb; 在 + place goes before it.",
        ],
        "mistakes": [
            ("我学习汉语在学校。", "我在学校学习汉语。", "在 + place comes before the verb."),
            ("我去公园每天。", "我每天去公园。", "Time words stand after the subject, before the verb."),
            ("我吃饭在家。", "我在家吃饭。", "在家 comes before 吃饭."),
            ("我在学校学习汉语每天。", "我每天在学校学习汉语。", "Time words follow the subject and come before 在 + place."),
        ],
        "examples": [
            ("我今天在学校学习汉语。", "I study Chinese at school today."),
            ("现在两点半。", "It is half past two now."),
            ("他在宿舍看书。", "He is reading in the dorm."),
            ("我每天七点起床。", "I get up at seven every day."),
            ("我们星期六去公园。", "We are going to the park on Saturday."),
        ],
        "d": "的|了|和",
        "s": [
            ("我|今天|*在|学校|学习|汉语。", "I study Chinese at school today."),
            ("他|*在|宿舍|看|书。", "He is reading in the dorm."),
            ("我们|*在|食堂|吃|午饭。", "We eat lunch in the dining hall."),
            ("我|*在|图书馆|看|书。", "I read in the library."),
            ("她|*在|家|做|作业。", "She is doing homework at home."),
            ("你|*在|哪儿|学习|汉语？", "Where do you study Chinese?"),
            ("我|每天|*在|教室|上课。", "I have class in the classroom every day."),
            ("他|昨天|*在|公园|跑步。", "He ran in the park yesterday."),
            ("我们|*在|学校|门口|见面。", "We meet at the school gate."),
            ("我|*在|邮局|寄|信。", "I post letters at the post office."),
            ("他|*在|银行|工作。", "He works at the bank."),
            ("我|*在|这儿|等|你。", "I am waiting for you here."),
            ("你|现在|*在|哪儿？", "Where are you now?"),
            ("我|*在|旁边|的|书店|买|书。", "I buy books at the bookshop next door."),
            ("他们|*在|操场|踢|足球。", "They are playing football on the playground."),
            ("她|*在|公司|工作。", "She works at a company."),
            ("我们|*在|这儿|坐|一会儿。", "Let's sit here for a while."),
            ("我|周末|*在|家|休息。", "I rest at home at the weekend."),
            ("他|*在|车站|等|我。", "He is waiting for me at the station."),
            ("你|*在|哪个|食堂|吃|饭？", "At which dining hall do you eat?"),
        ],
    },
    {
        "id": "mod",
        "title": "Ability and permission: 会, 能, 可以, 要, 想",
        "chinese": "能愿动词",
        "book": "Book Two",
        "scope": "Lessons 10–17",
        "structure": "Subject + 会 / 能 / 可以 / 要 / 想 + verb",
        "summary": "Say what you can do, what you may do, and what you want.",
        "explanation": "会 is a learned skill: 我会游泳, 他会说汉语. 能 is the ability or possibility at a given moment: 我明天不能来. 可以 asks for or gives permission: 我可以坐这儿吗？ 想 and 要 both mean “want”; 要 is a little firmer, closer to “will”. All five stand directly before the main verb. 不 goes before the modal (不会, 不能, 不可以, 不想), and a short answer repeats the modal alone: 你会游泳吗？ — 会.",
        "why": "The modal verb stands directly in front of the main verb, and 不 goes before the modal, not before the main verb.",
        "tips": [
            "不 + modal + verb: 不会说, 不能去.",
            "会 = learned skill; 能 = can do it right now.",
            "可以 + verb + 吗 asks for permission.",
            "Answer with the modal alone: 会 / 能 / 可以.",
        ],
        "mistakes": [
            ("我说会汉语。", "我会说汉语。", "The modal comes before the main verb."),
            ("我不去能。", "我不能去。", "不 goes before the modal, and the modal before the verb."),
            ("他会游泳吗？ — 他会游泳。", "他会游泳吗？ — 会。", "A short answer repeats only the modal."),
            ("我可以坐这儿吗？ — 你可以坐。", "我可以坐这儿吗？ — 可以。", "Reply with the modal on its own."),
        ],
        "examples": [
            ("我会说汉语。", "I can speak Chinese."),
            ("明天你能来吗？", "Can you come tomorrow?"),
            ("我可以坐这儿吗？", "May I sit here?"),
            ("我想喝一杯茶。", "I want to drink a cup of tea."),
            ("他不会开车。", "He cannot drive."),
        ],
        "d": "会|能|想",
        "s": [
            ("我|*会|说|汉语。", "I know how to speak Chinese.", "能|想|要"),
            ("他|*会|游泳。", "He knows how to swim.", "能|想|要"),
            ("我|不|*会|开车。", "I don't know how to drive.", "能|想|要"),
            ("你|*能|来|吗？", "Can you come (do you have time)?", "会|想|要"),
            ("我|明天|不|*能|来。", "I can't come tomorrow.", "会|想|要"),
            ("我|*可以|坐|这儿|吗？", "May I sit here?", "会|能|要"),
            ("你|*可以|在|这儿|等|我。", "You may wait for me here.", "会|能|要"),
            ("我|*想|喝|一点儿|茶。", "I'd like to drink a little tea.", "会|能|可以"),
            ("你|*想|去|哪儿？", "Where do you want to go?", "会|能|可以"),
            ("我|*要|买|一|件|衣服。", "I want to buy a piece of clothing.", "会|能|可以"),
            ("他|*会|做|中国|菜。", "He knows how to cook Chinese food.", "能|想|要"),
            ("我|今天|*不能|去|上课。", "I can't go to class today.", "会|想|要"),
            ("这|个|字|你|*会|写|吗？", "Do you know how to write this character?", "能|想|要"),
            ("我|*可以|帮|你|吗？", "May I help you?", "会|能|要"),
            ("他|*想|去|中国|学习|汉语。", "He wants to go to China to study Chinese.", "会|能|可以"),
            ("我们|*可以|一起|去|公园。", "We can go to the park together.", "会|想|要"),
            ("我|不|*能|喝|酒。", "I can't drink alcohol.", "会|想|要"),
            ("你|*会|打|太极拳|吗？", "Do you know how to do taiji?", "能|想|要"),
            ("我|*想|买|一|本|汉语|词典。", "I want to buy a Chinese dictionary.", "会|能|可以"),
            ("他|*会|说|英语|和|法语。", "He can speak English and French.", "能|想|要"),
        ],
    },
    {
        "id": "zai",
        "title": "Actions in progress with 在 / 正在",
        "chinese": "正在进行的动作",
        "book": "Book One",
        "scope": "Lessons 8–16",
        "structure": "Subject + 在 / 正在 + verb + object  ·  正在 … 呢",
        "summary": "Say what is happening right now.",
        "explanation": "在 directly before a verb says the action is going on now: 他在打电话. 正在 is the fuller, more emphatic form and often pairs with 呢 at the end: 我正在看书呢. The same character 在 also introduces a place — position tells you which job it is doing: right before the verb it marks the progressive, before a place it marks location (我在家看电视). Do not add 了 to a sentence that already uses 在 for an action in progress.",
        "why": "在 right before a verb marks an action going on now; before a place it marks the location. 了 does not belong in this pattern.",
        "tips": [
            "Subject + 在 + verb: 我在做作业.",
            "Full frame: 正在 + verb + 呢.",
            "在 + place + verb is location, not progressive.",
            "No 了 with 在: 我在做作业了 ✗.",
        ],
        "mistakes": [
            ("我在做作业了。", "我在做作业。", "在 already marks the ongoing action; 了 does not belong here."),
            ("他打电话在。", "他在打电话。", "在 comes right before the verb."),
            ("我是在看书。", "我在看书。", "“In the middle of doing” is 在 + verb, not 是."),
            ("明天我在看书。", "明天我打算看书。", "在 + verb describes now; for the future use 要 or 打算."),
        ],
        "examples": [
            ("他在打电话。", "He is making a phone call."),
            ("我在做作业。", "I am doing my homework."),
            ("妈妈正在做饭呢。", "Mum is cooking right now."),
            ("我们正在上课。", "We are in class right now."),
            ("她在房间里看书。", "She is reading in her room."),
        ],
        "d": "的|了|和",
        "s": [
            ("他|*在|打电话。", "He is making a phone call."),
            ("我|*在|做|作业。", "I am doing my homework."),
            ("妈妈|*正在|做饭|呢。", "Mum is cooking right now."),
            ("我们|*在|上课。", "We are in class right now."),
            ("她|*在|看|电视。", "She is watching TV."),
            ("他们|*在|操场|踢|足球。", "They are playing football on the playground."),
            ("你|*在|做|什么？", "What are you doing?"),
            ("我|*在|给|妈妈|写|信。", "I am writing a letter to my mother."),
            ("他|*正在|复习|课文|呢。", "He is revising the text right now."),
            ("同学们|*在|休息。", "The classmates are resting."),
            ("我|*在|等|公共汽车。", "I am waiting for the bus."),
            ("她|*在|房间|里|唱歌。", "She is singing in her room."),
            ("他们|*在|打|篮球。", "They are playing basketball."),
            ("我|*在|听|老师|说。", "I am listening to the teacher."),
            ("你|*在|看|什么|书？", "What book are you reading?"),
            ("他|*在|洗|澡。", "He is taking a shower."),
            ("我们|*在|食堂|吃|晚饭。", "We are eating dinner in the dining hall."),
            ("她|*在|超市|买|东西。", "She is shopping in the supermarket."),
            ("我|*在|写|汉字。", "I am writing Chinese characters."),
            ("老师|*在|讲|语法。", "The teacher is explaining grammar."),
        ],
    },
]

P_C = [
    {
        "id": "le",
        "title": "了: completed actions and new situations",
        "chinese": "“了”的用法",
        "book": "Book Two",
        "scope": "Lessons 10–21",
        "structure": "Verb + 了 + object  ·  Sentence + 了 (new situation)",
        "summary": "Mark something that has happened, or a situation that has changed.",
        "explanation": "了 after a verb says the action was completed: 我吃了饭, 我买了一件衣服. When the object carries a number or a description (一件衣服, 三本书, 两个小时), 了 stays right after the verb. With a plain object it can also close the sentence: 我吃饭了. A second job of 了 is at the end of a sentence to announce a new situation: 下雨了 (it has started to rain), 我累了 (I have got tired), 太贵了 (that is too expensive). 了 never goes in front of the verb, and a negative sentence uses 没 without it: 我没买书.",
        "why": "了 follows the verb (or closes the sentence for a new situation). It never stands before the verb, and 没 sentences drop it.",
        "tips": [
            "Verb + 了 + number + noun: 买了一件衣服.",
            "Negative past: 没买书 — no 了.",
            "New situation: 下雨了, 他来了, 太贵了.",
            "Time words come first: 我昨天去了银行.",
        ],
        "mistakes": [
            ("我买了衣服昨天。", "我昨天买了一件衣服。", "Time words come before the verb."),
            ("我没买了那本书。", "我没买那本书。", "A negative past uses 没 without 了."),
            ("我明天买了书。", "我明天买书。", "了 marks what is done; for the future use 要 or 打算."),
            ("我吃了一个包子了。", "我吃了一个包子。", "One sentence needs only one 了 for a completed action."),
        ],
        "examples": [
            ("我吃了一个包子。", "I ate a steamed bun."),
            ("我买了一件衣服。", "I bought a piece of clothing."),
            ("昨天下雨了。", "It rained yesterday."),
            ("他已经来了。", "He has already come."),
            ("现在太晚了。", "It is too late now."),
        ],
        "d": "的|吗|呢",
        "s": [
            ("我|买|*了|一|件|衣服。", "I bought a piece of clothing.", "的|吗|呢"),
            ("我|吃|*了|两|个|包子。", "I ate two steamed buns.", "的|吗|呢"),
            ("他|昨天|去|*了|北京。", "He went to Beijing yesterday.", "的|吗|呢"),
            ("我|看|*了|一|个|电影。", "I watched a film.", "的|吗|呢"),
            ("她|买|*了|三|本|书。", "She bought three books.", "的|吗|呢"),
            ("昨天|下雨|*了。", "It rained yesterday.", "的|吗|呢"),
            ("我|喝|*了|一|杯|茶。", "I drank a cup of tea.", "的|吗|呢"),
            ("他|来|*了|吗？", "Has he come?", "的|吗|呢"),
            ("我们|上|*了|三|节|课。", "We had three classes.", "的|吗|呢"),
            ("今天|我|休息|*了|一个|上午。", "I rested for a whole morning today.", "的|吗|呢"),
            ("他|写|*了|一|封|信。", "He wrote a letter.", "的|吗|呢"),
            ("我|买|*了|两|斤|苹果。", "I bought two jin of apples.", "的|吗|呢"),
            ("妹妹|吃|*了|一个|包子。", "My little sister ate one steamed bun.", "的|吗|呢"),
            ("我|在|书店|买|*了|一|本|地图。", "I bought an atlas at the bookshop.", "的|吗|呢"),
            ("他|已经|到|*了。", "He has already arrived.", "的|吗|呢"),
            ("我们|看|*了|两|个|小时。", "We watched for two hours.", "的|吗|呢"),
            ("她|买|*了|一|把|椅子。", "She bought a chair.", "的|吗|呢"),
            ("我|昨天|看|*了|三|本|书。", "Yesterday I read three books.", "的|吗|呢"),
            ("他|吃|早饭|*了|吗？", "Has he had breakfast?", "的|呢|吧"),
            ("现在|太晚|*了，我|要|休息|了。", "It is too late now; I am going to rest.", "的|吗|呢"),
        ],
    },
    {
        "id": "seq",
        "title": "Ranges and order: 从……到……, 先……然后……",
        "chinese": "从……到……、先……然后……",
        "book": "Book Two",
        "scope": "Lessons 15–18",
        "structure": "从 + start + 到 + end  ·  先 + action，然后 + action",
        "summary": "Describe a span of time or place, and put actions in order.",
        "explanation": "从……到…… brackets a span with both ends: 从星期一到星期五我有课, 从我家到学校很近. The subject comes before the frame, never inside it: 我从早上等到晚上. 先……然后…… lists actions in order: 我先吃饭，然后回家. 先 marks the first action and 然后 always opens the next one; 然后 never comes first in the sentence. To close a list, use 最后 (finally): 最后我去了书店.",
        "why": "从……到…… brackets the two ends of a range, while 先 marks the first action and 然后 the action that follows it.",
        "tips": [
            "从……到…… wraps time or place: 从早上到晚上, 从这儿到那儿.",
            "Subject first, then 从……到……: 我从星期一到星期五有课.",
            "先 + action，然后 + action: 我先吃饭，然后回家.",
            "最后 = finally, at the end of the list.",
        ],
        "mistakes": [
            ("从早上我等到晚上。", "我从早上等到晚上。", "The subject comes before 从……到……"),
            ("到学校从我家很近。", "从我家到学校很近。", "从……到…… is a fixed frame — keep the order."),
            ("我每天先把作业然后做。", "我每天先做作业，然后休息。", "先 goes with the first action; 然后 introduces the next."),
            ("最后我先去书店。", "最后我去了书店。", "最后 closes the list; it does not open the first action."),
        ],
        "examples": [
            ("从星期一到星期五我有课。", "From Monday to Friday I have class."),
            ("我先吃饭，然后回家。", "I eat first, then go home."),
            ("从我家到学校很近。", "It is close from my home to school."),
            ("从早上到晚上我都很忙。", "I am busy from morning to night."),
            ("我先做作业，然后看电视。", "I do my homework first, then watch TV."),
        ],
        "d": "在|到|离",
        "s": [
            ("*从|星期一|到|星期五|我|有|课。", "I have class from Monday to Friday.", "在|到|离"),
            ("*从|这儿|到|那儿|很|远。", "It is far from here to there.", "在|到|离"),
            ("我|*从|早上|到|晚上|都|很|忙。", "I am busy from morning to night.", "在|到|离"),
            ("*从|我家|到|学校|很|近。", "It is close from my home to school.", "在|到|离"),
            ("*从|星期一到星期五|我|在|学校|上课。", "From Monday to Friday I have classes at school.", "在|到|离"),
            ("*从|早上|到|晚上|我|都|不|在家。", "From morning to night I am not at home.", "在|到|离"),
            ("*从|这儿|到|银行|不|远。", "It is not far from here to the bank.", "在|到|离"),
            ("*从|九点|到|十一点|我|在|图书馆。", "From nine to eleven I am in the library.", "在|到|离"),
            ("我|*先|吃|饭，|然后|回家。", "I eat first, then go home.", "然后|再|最"),
            ("他|*先|做|作业，|然后|看|电视。", "He does his homework first, then watches TV.", "然后|再|最"),
            ("我|*先|去|银行，|然后|去|超市。", "I go to the bank first, then to the supermarket.", "然后|再|最"),
            ("你|*先|休息|一下儿，|然后|我们|一起|去。", "You rest a bit first, then we go together.", "然后|再|最"),
            ("我们|*先|吃|早饭，|然后|去|公园。", "We have breakfast first, then go to the park.", "然后|再|最"),
            ("我|*先|复习，|然后|做|作业。", "I revise first, then do my homework.", "然后|再|最"),
            ("他|*先|去|商店，|然后|回家。", "He goes to the shop first, then home.", "然后|再|最"),
            ("他|先|写|信，|*然后|去|邮局。", "He writes the letter first, then goes to the post office.", "先|也|和"),
            ("我|先|做|作业，|*然后|吃|饭。", "I do my homework first, then eat.", "先|也|和"),
            ("她|先|买|东西，|*然后|回家|做|饭。", "She shops first, then goes home and cooks.", "先|也|和"),
            ("我们|先|上课，|*然后|去|食堂。", "We have class first, then go to the dining hall.", "先|也|和"),
            ("*最后|我|去|了|书店。", "Finally I went to the bookshop.", "先|然后|从"),
        ],
    },
    {
        "id": "bi",
        "title": "Comparisons with 比",
        "chinese": "“比”字句",
        "book": "Book Two",
        "scope": "Lessons 22–25",
        "structure": "A + 比 + B + adjective  ·  A 比 B + adjective + 一点儿 / 得多 / 多了",
        "summary": "Say that one person or thing is more (or less) than another.",
        "explanation": "比 compares two things, and the order is fixed: the thing being described comes first, then 比 + the other one, then the adjective — 我比你高. Never put 很, 非常 or 太 in front of the adjective after 比, because 比 already carries the comparison: 我比你很高 ✗. To soften or strengthen it, put the degree after the adjective: 冷一点儿 (a bit colder), 高得多 / 高多了 (much taller), 大两岁 (two years older). To say “not as … as”, use 没有: 我没有他高.",
        "why": "比 + the other thing stands before the adjective, and the adjective after 比 takes no 很 / 非常 / 太.",
        "tips": [
            "A 比 B + adjective: 我比你高.",
            "Degree goes after the adjective: 高一点儿, 高得多, 大两岁.",
            "Negative comparison: 我没有他高.",
            "No 很 with 比: 我比你很高 ✗.",
        ],
        "mistakes": [
            ("我比你很高。", "我比你高。", "比 already compares — drop 很."),
            ("比昨天今天冷。", "今天比昨天冷。", "The thing described comes first, then 比."),
            ("我比他不高。", "我没有他高。", "Negate a comparison with 没有, not 不比."),
            ("我的书比他的书很多。", "我的书比他的多得多。", "Put 得多 / 多了 after the adjective, not 很多 before it."),
        ],
        "examples": [
            ("今天比昨天冷。", "Today is colder than yesterday."),
            ("我比你高。", "I am taller than you."),
            ("这本书比那本便宜一点儿。", "This book is a little cheaper than that one."),
            ("他跑得比我快。", "He runs faster than me."),
            ("我没有他那么高。", "I am not as tall as him."),
        ],
        "d": "跟|和|没",
        "s": [
            ("今天|*比|昨天|冷。", "Today is colder than yesterday."),
            ("我|*比|你|高。", "I am taller than you."),
            ("这|本|书|*比|那本|便宜|一点儿。", "This book is a little cheaper than that one."),
            ("他|*比|我|大|两岁。", "He is two years older than me."),
            ("北京|*比|我们|这儿|冷。", "Beijing is colder than here."),
            ("今天|*比|昨天|热|得|多。", "Today is much hotter than yesterday."),
            ("这个|城市|*比|那个|城市|大。", "This city is bigger than that city."),
            ("他|*比|我|跑|得|快。", "He runs faster than me."),
            ("我|的|房间|*比|他|的|小。", "My room is smaller than his."),
            ("这|件|衣服|*比|那|件|贵|多|了。", "This piece of clothing is much more expensive than that one."),
            ("今天|*比|昨天|暖和。", "Today is warmer than yesterday."),
            ("我|*比|他|矮|一点儿。", "I am a little shorter than him."),
            ("你|*比|我|来|得|早。", "You came earlier than me."),
            ("他|的|英语|*比|我|好|得|多。", "His English is much better than mine."),
            ("南方|*比|北方|湿润。", "The south is more humid than the north."),
            ("这个|星期|*比|上|个|星期|忙。", "This week is busier than last week."),
            ("我|*比|弟弟|大|三岁。", "I am three years older than my younger brother."),
            ("这|个|饭馆|*比|那个|饭馆|好。", "This restaurant is better than that one."),
            ("今天|的|天气|*比|昨天|好。", "The weather today is better than yesterday."),
            ("她|*比|我|瘦|一点儿。", "She is a little thinner than me."),
        ],
    },
    {
        "id": "decomp",
        "title": "How an action is done: 得",
        "chinese": "“得”字补语",
        "book": "Book Two",
        "scope": "Lessons 24–28",
        "structure": "Verb + 得 + adjective  ·  Verb + object + verb + 得 + adjective",
        "summary": "Describe how well, how fast or how beautifully an action is done.",
        "explanation": "Put 得 after a verb and an adjective after 得 to describe the action: 他跑得很快 (he runs very fast). If the verb has an object, repeat the verb before 得: 她说汉语说得很好, 他唱歌唱得很好. The adjective after 得 normally keeps 很 or another degree word — 他跑得很快 is the natural form. Here 得 is read de, never dé. Keep it apart from 的 (possession, before a noun) and 地 (before a verb: 高兴地说).",
        "why": "得 follows the verb and introduces the evaluation. 的 links nouns and 地 precedes verbs, so neither can stand in this slot.",
        "tips": [
            "Verb + 得 + adjective: 跑得很快.",
            "With an object, repeat the verb: 说汉语说得很好.",
            "得 here is de, not dé.",
            "Negative: 跑得不快; question: 来得早吗？",
        ],
        "mistakes": [
            ("他跑的很快。", "他跑得很快。", "The complement after a verb takes 得, not 的."),
            ("他说汉语得很好。", "他说汉语说得很好。", "Repeat the verb before 得 when there is an object."),
            ("他跑得很。", "他跑得很快。", "After 得 you still need the adjective."),
            ("她唱歌得很好听。", "她唱歌唱得很好听。", "Repeat 唱 before 得."),
        ],
        "examples": [
            ("他跑得很快。", "He runs very fast."),
            ("她说汉语说得很好。", "She speaks Chinese very well."),
            ("你写得太慢了。", "You write too slowly."),
            ("他唱歌唱得很好听。", "He sings beautifully."),
            ("我昨天睡得很好。", "I slept very well yesterday."),
        ],
        "d": "的|地|了",
        "s": [
            ("他|跑|*得|很|快。", "He runs very fast."),
            ("她|说|汉语|说|*得|很|好。", "She speaks Chinese very well."),
            ("你|写|*得|太|慢|了。", "You write too slowly."),
            ("他|唱歌|唱|*得|很|好。", "He sings very well."),
            ("我|昨天|睡|*得|很|好。", "I slept very well yesterday."),
            ("她|跳舞|跳|*得|很|好。", "She dances very well."),
            ("你|汉字|写|*得|很|好|看。", "You write Chinese characters beautifully."),
            ("他|开|车|开|*得|不|快。", "He doesn't drive fast."),
            ("我们|昨天|玩|*得|很|高兴。", "We had a very good time yesterday."),
            ("她|做饭|做|*得|很|好|吃。", "She cooks delicious food."),
            ("他|说|英语|说|*得|很|流利。", "He speaks English fluently."),
            ("你|怎么|来|*得|这么|早？", "How come you came so early?"),
            ("他们|打|篮球|打|*得|很|好。", "They play basketball very well."),
            ("我|起|*得|不|早。", "I don't get up early."),
            ("他|跑|*得|比|我|快。", "He runs faster than me."),
            ("老师|讲|*得|很|清楚。", "The teacher explains very clearly."),
            ("她|唱|*得|很|好|听。", "She sings beautifully."),
            ("你|写|*得|太|多|了。", "You wrote too much."),
            ("他|今天|来|*得|很|晚。", "He came very late today."),
            ("我们|玩|*得|很|高兴。", "We had a great time."),
        ],
    },
]

# --------------------------------------------------------------------- builder
try:                                    # pypinyin is only needed to rebuild the data
    from pypinyin import Style, pinyin
except ImportError:                     # pragma: no cover
    Style = pinyin = None

CHAR_FIX = {"得": "de", "的": "de", "了": "le", "着": "zhe",
            "吗": "ma", "呢": "ne", "吧": "ba", "啊": "a"}
CHUNK_FIX = {"地": "de", "得": "de", "的": "de", "了": "le"}


def _chunk_py(chunk):
    """One syllable per character, with the particles and 儿化 kept correct."""
    if chunk in CHUNK_FIX:
        return [CHUNK_FIX[chunk]]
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
    """Turn every point into a teaching card plus at least 100 mixed drills."""
    points = []
    for pi, p in enumerate(P_A + P_B + P_C):
        rnd = random.Random(4200 + pi * 131)
        dflt = [x for x in p.get("d", "").split("|") if x]
        rows = []
        for row in p["s"]:
            raw, en = row[0], row[1]
            ds = row[2].split("|") if len(row) > 2 else list(dflt)
            raw_chunks = raw.split("|")
            marks = [k for k, c in enumerate(raw_chunks) if c.startswith("*")]
            assert len(marks) == 1, raw
            fi = marks[0]
            chunks = [c.lstrip("*") for c in raw_chunks]
            focus = chunks[fi]
            assert len(ds) == 3 and len(set(ds)) == 3, raw
            assert focus not in ds, raw
            assert all(ds), raw
            assert "".join(chunks).endswith(("。", "？", "！")), raw
            assert len(chunks) >= 3, raw
            rows.append({"chunks": chunks, "en": en, "d": ds, "fi": fi,
                         "focus": focus, "answer": "".join(chunks)})
        seen_correct = {}
        for r in rows:
            assert r["answer"] not in seen_correct, "duplicate sentence: " + r["answer"]
            seen_correct[r["answer"]] = 1

        items = []
        n = len(rows)
        for i, r in enumerate(rows):
            chunks, fi, focus, ds, en = r["chunks"], r["fi"], r["focus"], r["d"], r["en"]
            zh = "".join(c if k != fi else "___" for k, c in enumerate(chunks))
            opts = _shuffle(rnd, [focus] + ds)
            items.append({"kind": "mc", "q": "Choose the word that fits the blank.",
                          "zh": zh, "options": opts, "answer": opts.index(focus),
                          "why": p["why"], "en": en, "focus": focus})
            items.append({"kind": "fill", "zh": zh, "answer": focus, "accept": [_py([focus])],
                          "en": en, "why": p["why"]})
            wrong_tok = ds[0]
            toks = [c if k != fi else wrong_tok for k, c in enumerate(chunks)]
            fixes = _shuffle(rnd, [focus, ds[1], ds[2]])
            items.append({"kind": "fix", "mode": "word", "tokens": toks, "wrong": fi,
                          "fixes": fixes, "answer": fixes.index(focus),
                          "why": p["why"], "en": en})
            items.append({"kind": "build", "words": chunks, "answer": r["answer"],
                          "pinyin": _py(chunks), "en": en, "focus": p["title"],
                          "why": p["why"]})
            if i % 2 == 0:
                items.append({"kind": "tf", "zh": r["answer"], "ok": True, "fix": "",
                              "why": p["why"], "en": en})
            else:
                bad = "".join(c if k != fi else wrong_tok for k, c in enumerate(chunks))
                items.append({"kind": "tf", "zh": bad, "ok": False, "fix": r["answer"],
                              "why": p["why"], "en": en})

        picks = 0
        for k in range(min(6, n)):
            ci = (k * 3) % n
            good = rows[ci]
            bads = []
            for off in (1, 2, 4):
                r2 = rows[(ci + off) % n]
                bads.append("".join(c if j != r2["fi"] else r2["d"][0]
                                    for j, c in enumerate(r2["chunks"])))
            opts = _shuffle(rnd, [good["answer"]] + bads)
            if len(set(opts)) != 4:
                continue
            items.append({"kind": "pick", "q": "Which sentence is written correctly?",
                          "options": opts, "answer": opts.index(good["answer"]),
                          "why": p["why"], "en": good["en"]})
            picks += 1

        counts = {}
        for it in items:
            counts[it["kind"]] = counts.get(it["kind"], 0) + 1
        assert len(items) >= 100, "%s has only %d drills" % (p["id"], len(items))
        points.append({
            "id": p["id"], "title": p["title"], "chinese": p["chinese"],
            "book": p["book"], "scope": p["scope"], "structure": p["structure"],
            "summary": p["summary"], "explanation": p["explanation"], "why": p["why"],
            "tips": list(p["tips"]),
            "mistakes": [{"wrong": w, "right": r2, "why": y} for w, r2, y in p["mistakes"]],
            "examples": [{"zh": z, "pinyin": _py([z]), "en": e} for z, e in p["examples"]],
            "counts": counts, "items": items,
        })
    return points
