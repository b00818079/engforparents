"""Lesson content: videos, words, exercises. Each item may carry `say` (English text to voice)."""


def ch(q, options, answer, say=None, ru=None, emoji=None, why=None):
    return dict(q=q, options=options, answer=answer, say=say, ru=ru, emoji=emoji, why=why)


def bd(ru, en, extra=None):
    return dict(ru=ru, answer=en, say=en, extra=extra or [])


def ls(say, options, ru=None):
    return dict(say=say, options=options, answer=say, ru=ru)


W0 = [("🍵", "tea", "ти", "чай"), ("☕", "coffee", "кОфи", "кофе"), ("💧", "water", "уОтэ", "вода"), ("🥛", "milk", "милк", "молоко"),
      ("🍞", "bread", "брэд", "хлеб"), ("🍎", "an apple", "эн Эпл", "яблоко"), ("🥚", "an egg", "эн эг", "яйцо"), ("🍽️", "a plate", "э плэйт", "тарелка"),
      ("☕", "a cup", "э кап", "чашка"), ("📖", "a book", "э бук", "книга"), ("📱", "a phone", "э фоун", "телефон"), ("🚪", "the door", "зэ дор", "дверь"),
      ("🥤", "drink", "дринк", "пить"), ("🍴", "eat", "ит", "есть (кушать)"), ("❤️", "like", "лайк", "любить, нравиться"), ("🎵", "music", "мьЮзик", "музыка"),
      ("👨", "a man / men", "мэн / мэн", "мужчина / мужчины"), ("👩", "a woman / women", "вУмэн / вИмин", "женщина / женщины"), ("🧒", "a child / children", "чайлд / чИлдрэн", "ребёнок / дети"),
      ("1️⃣", "one", "уан", "один"), ("2️⃣", "two", "ту", "два"), ("3️⃣", "three", "сри", "три"), ("4️⃣", "four", "фо", "четыре"), ("5️⃣", "five", "файв", "пять")]

W1 = [("🙋", "I", "ай", "я"), ("👉", "you", "ю", "ты, вы"), ("👨", "he", "хи", "он"), ("👩", "she", "ши", "она"), ("🐱", "it", "ит", "оно, это"),
      ("👫", "we", "уи", "мы"), ("👨‍👩‍👧", "they", "зэй", "они"), ("👩", "mother", "мАзэ", "мама"), ("👨", "father", "фАзэ", "папа"), ("👦", "son", "сан", "сын"),
      ("👧", "daughter", "дОтэ", "дочь"), ("🤵", "husband", "хАзбэнд", "муж"), ("👰", "wife", "вайф", "жена"), ("🤗", "friend", "фрэнд", "друг, подруга"),
      ("👩‍🏫", "teacher", "тИчэ", "учитель"), ("👨‍⚕️", "doctor", "дОктэ", "врач"), ("😊", "happy", "хЭппи", "счастливый"), ("😴", "tired", "тАйэд", "уставший"),
      ("😋", "hungry", "хАнгри", "голодный"), ("🏠", "at home", "эт хОум", "дома"), ("🏢", "at work", "эт уЁк", "на работе"), ("🥶", "cold", "кОулд", "холодно, холодный"),
      ("🔑", "key", "ки", "ключ"), ("🛏️", "room", "рум", "комната, номер"), ("🌅", "view", "вью", "вид"), ("🇷🇺", "from Russia", "фром рАша", "из России")]


def words(lst):
    return [dict(emoji=e, en=en, tr=tr, ru=ru) for e, en, tr, ru in lst]


def word_quiz(lst, n=None):
    items = []
    pool = [en for _, en, _, _ in lst]
    for i, (e, en, tr, ru) in enumerate(lst[:n] if n else lst):
        others = [p for p in pool if p != en]
        opts = [en] + [others[(i * 3 + k * 5) % len(others)] for k in range(2)]
        opts = sorted(set(opts), key=lambda s: (sum(map(ord, s)) + i) % 7)
        items.append(ch(ru, opts, en, say=en, emoji=e))
    return items


L0 = dict(
    id=0, title="Урок 0", subtitle="Фундамент: порядок слов, a/an/the, много",
    videos=[dict(id="l0-grammar", kind="grammar", title="Грамматика с Иваном и Эммой", src="videos/l0-grammar.mp4?v=3", poster="videos/l0-grammar.jpg"),
            dict(id="l0-words", kind="words", title="Слова: на кухне", src="videos/l0-words.mp4?v=3", poster="videos/l0-words.jpg"),
            dict(id="l0-story", kind="story", title="Мультик: Кафе в аэропорту", src="videos/l0-story.mp4?v=3", poster="videos/l0-story.jpg")],
    words=words(W0),
    exercises=[
        dict(id="l0-order", type="build", title="Порядок слов", topic="Порядок слов", hint="Кто → делает → что",
             items=[bd("Я люблю кофе.", "I like coffee"), bd("Мы любим музыку.", "We love music"), bd("Я пью чай.", "I drink tea"),
                    bd("Я ем хлеб.", "I eat bread"), bd("Мой муж пьёт кофе.", "My husband drinks coffee"), bd("Мы пьём воду.", "We drink water"),
                    bd("Я люблю яблоки.", "I like apples")]),
        dict(id="l0-a-an", type="choose", title="a или an?", topic="Артикли a / an", hint="an перед гласной: an apple",
             items=[ch("___ apple 🍎", ["a", "an"], "an", say="an apple", ru="яблоко"), ch("___ cup ☕", ["a", "an"], "a", say="a cup", ru="чашка"),
                    ch("___ book 📖", ["a", "an"], "a", say="a book", ru="книга"), ch("___ egg 🥚", ["a", "an"], "an", say="an egg", ru="яйцо"),
                    ch("___ orange 🍊", ["a", "an"], "an", say="an orange", ru="апельсин"), ch("___ phone 📱", ["a", "an"], "a", say="a phone", ru="телефон"),
                    ch("___ plate 🍽️", ["a", "an"], "a", say="a plate", ru="тарелка"), ch("___ apple pie 🥧", ["a", "an"], "an", say="an apple pie", ru="яблочный пирог")]),
        dict(id="l0-the", type="choose", title="a, an или the?", topic="Артикли the", hint="the = тот самый, понятно какой",
             items=[ch("Open ___ door, please. 🚪", ["a", "an", "the"], "the", say="Open the door, please.", ru="Откройте дверь, пожалуйста."),
                    ch("This is ___ apple.", ["a", "an", "the"], "an", say="This is an apple.", ru="Это яблоко."),
                    ch("Close ___ window, please. 🪟", ["a", "an", "the"], "the", say="Close the window, please.", ru="Закройте окно, пожалуйста."),
                    ch("I have ___ book.", ["a", "an", "the"], "a", say="I have a book.", ru="У меня есть книга."),
                    ch("___ coffee, please! ☕", ["A", "An", "The"], "A", say="A coffee, please!", ru="Кофе, пожалуйста!")]),
        dict(id="l0-plural", type="choose", title="Один и много", topic="Множественное число", hint="Обычно + s; исключения: men, women, children",
             items=[ch("one cup → two ___", ["cups", "cup", "a cups"], "cups", say="two cups"), ch("one apple → five ___", ["apples", "apple", "an apples"], "apples", say="five apples"),
                    ch("one book → three ___", ["book", "books", "bookes"], "books", say="three books"), ch("a man → two ___", ["mans", "men", "mens"], "men", say="two men"),
                    ch("a woman → two ___", ["women", "womans", "woman"], "women", say="two women"), ch("a child → two ___", ["childs", "children", "child"], "children", say="two children"),
                    ch("one egg → four ___", ["eggs", "egg", "an eggs"], "eggs", say="four eggs")]),
        dict(id="l0-words", type="choose", title="Слова урока", topic="Слова урока 0", hint="Выберите слово по-английски", items=word_quiz(W0, 12)),
        dict(id="l0-listen", type="listen", title="Послушай и выбери", topic="Аудирование", hint="Нажмите 🔊 и выберите, что прозвучало",
             items=[ls("I like coffee.", ["I like coffee.", "I like tea.", "We like coffee."]), ls("Two cups.", ["Two cups.", "A cup.", "Three cups."]),
                    ls("Open the door.", ["Open the door.", "Open a book.", "Close the door."]), ls("An apple.", ["An apple.", "An egg.", "A plate."]),
                    ls("I drink water.", ["I drink water.", "I drink milk.", "I eat bread."]), ls("Five apples.", ["Five apples.", "Four eggs.", "Five eggs."])]),
        dict(id="l0-story", type="build", title="Фразы из мультика", topic="Фразы из мультика", hint="Как в кафе в аэропорту",
             items=[bd("Кофе, пожалуйста.", "A coffee, please"), bd("Чай и два яйца.", "A tea and two eggs"), bd("Я люблю яблочный пирог!", "I love apple pie"),
                    bd("Большое спасибо!", "Thank you very much")]),
    ])

V = "am is are".split()
L1 = dict(
    id=1, title="Урок 1", subtitle="Глагол to be: am, is, are",
    videos=[dict(id="l1-grammar", kind="grammar", title="Грамматика: am, is, are", src="videos/l1-grammar.mp4?v=3", poster="videos/l1-grammar.jpg"),
            dict(id="l1-words", kind="words", title="Слова: семья и люди", src="videos/l1-words.mp4?v=3", poster="videos/l1-words.jpg"),
            dict(id="l1-story", kind="story", title="Мультик: Отель", src="videos/l1-story.mp4?v=3", poster="videos/l1-story.jpg")],
    words=words(W1),
    exercises=[
        dict(id="l1-pron", type="choose", title="Кто? Местоимения", topic="Местоимения", hint="I, you, he, she, it, we, they",
             items=[ch("я", ["I", "he", "we"], "I", say="I"), ch("он", ["she", "he", "it"], "he", say="he"), ch("она", ["she", "he", "they"], "she", say="she"),
              ch("мы", ["they", "you", "we"], "we", say="we"), ch("они", ["we", "they", "he"], "they", say="they"), ch("ты, вы", ["I", "you", "it"], "you", say="you"),
              ch("оно (кошка, погода)", ["it", "he", "she"], "it", say="it")]),
        dict(id="l1-be", type="choose", title="am, is или are?", topic="am / is / are", hint="I → am · он, она, оно → is · ты, мы, они → are",
             items=[ch(f"{w} ___ {r}.", V, a, say=f"{w} {a} {r}.", ru=ru) for w, a, r, ru in [
                 ("I", "am", "a teacher", "Я учитель."), ("She", "is", "a doctor", "Она врач."), ("We", "are", "happy", "Мы счастливы."),
                 ("He", "is", "tired", "Он устал."), ("They", "are", "at home", "Они дома."), ("You", "are", "my friend", "Ты мой друг."),
                 ("It", "is", "cold", "Холодно."), ("I", "am", "hungry", "Я голоден."), ("My mother", "is", "at work", "Мама на работе."),
                 ("Tatiana and Valery", "are", "from Russia", "Татьяна и Валерий из России."), ("My son", "is", "at home", "Мой сын дома."), ("The room", "is", "big", "Номер большой.")]]),
        dict(id="l1-build", type="build", title="Собери фразу", topic="Предложения с to be", hint="Кто + am/is/are + что/где",
             items=[bd("Я дома.", "I am at home"), bd("Она учитель.", "She is a teacher"), bd("Мы устали.", "We are tired"),
                    bd("Он не дома.", "He is not at home"), bd("Они счастливы.", "They are happy"), bd("Ты дома?", "Are you at home"),
                    bd("Холодно.", "It is cold"), bd("Я не устала.", "I am not tired")]),
        dict(id="l1-negq", type="choose", title="«Нет» и вопрос", topic="Отрицание и вопрос", hint="not после am/is/are; в вопросе связка впереди",
             items=[ch("Сделайте «нет»: He is tired.", ["He is not tired.", "He not is tired.", "He tired not."], "He is not tired.", say="He is not tired."),
                    ch("Сделайте вопрос: You are hungry.", ["Are you hungry?", "You are hungry?", "Hungry you are?"], "Are you hungry?", say="Are you hungry?"),
                    ch("Сделайте «нет»: I am a doctor.", ["I am not a doctor.", "I not am a doctor.", "I amn't a doctor."], "I am not a doctor.", say="I am not a doctor."),
                    ch("Сделайте вопрос: She is at home.", ["Is she at home?", "She is at home?", "Does she at home?"], "Is she at home?", say="Is she at home?"),
                    ch("Сделайте «нет»: We are busy.", ["We aren't busy.", "We isn't busy.", "We not busy."], "We aren't busy.", say="We aren't busy."),
                    ch("Ответьте «да»: Are you tired?", ["Yes, I am.", "Yes, I is.", "Yes, you am."], "Yes, I am.", say="Yes, I am."),
                    ch("Ответьте «нет»: Is he at home?", ["No, he isn't.", "No, he aren't.", "No, he not."], "No, he isn't.", say="No, he isn't."),
                    ch("Как дела?", ["How are you?", "How is you?", "How you are?"], "How are you?", say="How are you?")]),
        dict(id="l1-words", type="choose", title="Слова урока", topic="Слова урока 1", hint="Выберите слово по-английски", items=word_quiz(W1[7:], 14)),
        dict(id="l1-listen", type="listen", title="Послушай и выбери", topic="Аудирование", hint="Нажмите 🔊 и выберите, что прозвучало",
             items=[ls("I am at home.", ["I am at home.", "I am at work.", "We are at home."]), ls("She is a teacher.", ["She is a teacher.", "He is a teacher.", "She is a doctor."]),
                    ls("We are tired.", ["We are tired.", "We are happy.", "They are tired."]), ls("Are you hungry?", ["Are you hungry?", "You are hungry.", "Are you happy?"]),
                    ls("He is not at home.", ["He is not at home.", "He is at home.", "She is not at home."]), ls("This is my wife.", ["This is my wife.", "This is my son.", "This is my friend."])]),
        dict(id="l1-story", type="build", title="Фразы из мультика", topic="Фразы из мультика", hint="Как в отеле",
             items=[bd("Это моя жена.", "This is my wife"), bd("Мы из России.", "We are from Russia"), bd("Мы очень устали.", "We are very tired"),
                    bd("Номер большой?", "Is it a big room"), bd("Я голоден!", "I am hungry")]),
    ])

W2 = [("🙋", "my", "май", "мой, моя"), ("👉", "your", "ё", "твой, ваш"), ("👨", "his", "хиз", "его"), ("👩", "her", "хё", "её"), ("👫", "our", "Ауэ", "наш"),
      ("👨‍👩‍👧", "their", "зэа", "их"), ("📛", "name", "нэйм", "имя"), ("📋", "menu", "мЕнью", "меню"), ("🍳", "breakfast", "брЭкфэст", "завтрак"),
      ("🍲", "soup", "суп", "суп"), ("🥗", "salad", "сЭлэд", "салат"), ("🐟", "fish", "фиш", "рыба"), ("🥩", "steak", "стэйк", "стейк"), ("🥔", "potatoes", "пэтЭйтоуз", "картошка"),
      ("🍷", "wine", "вайн", "вино"), ("🥂", "champagne", "шэмпЭйн", "шампанское"), ("🍺", "beer", "бИэ", "пиво"), ("🍰", "cake", "кейк", "торт"),
      ("🧾", "the bill", "зэ бил", "счёт"), ("📸", "photo", "фОутоу", "фото"), ("😋", "delicious", "дилИшэс", "очень вкусно"), ("🌴", "on holiday", "он хОлидэй", "в отпуске")]

L2 = dict(
    id=2, title="Урок 2", subtitle="Чей? my, your, his, her, our, their",
    videos=[dict(id="l2-grammar", kind="grammar", title="Грамматика: мой, твой, его, её", src="videos/l2-grammar.mp4?v=3", poster="videos/l2-grammar.jpg"),
            dict(id="l2-words", kind="words", title="Слова: еда и ресторан", src="videos/l2-words.mp4?v=3", poster="videos/l2-words.jpg"),
            dict(id="l2-story", kind="story", title="Мультик: Завтрак в ресторане", src="videos/l2-story.mp4?v=3", poster="videos/l2-story.jpg")],
    words=words(W2),
    exercises=[
        dict(id="l2-pairs", type="choose", title="Кто → чей", topic="Притяжательные: пары", hint="I → my · you → your · he → his · she → her · we → our · they → their",
             items=[ch("I → ___", ["my", "me", "your"], "my", say="I, my"), ch("you → ___", ["your", "you", "our"], "your", say="you, your"),
                    ch("he → ___", ["her", "his", "he"], "his", say="he, his"), ch("she → ___", ["his", "she", "her"], "her", say="she, her"),
                    ch("we → ___", ["our", "we", "their"], "our", say="we, our"), ch("they → ___", ["they", "their", "our"], "their", say="they, their")]),
        dict(id="l2-fill", type="choose", title="Вставьте слово", topic="Притяжательные в предложении", hint="В английском нет слова «свой»: my, his, her…",
             items=[ch("___ name is Tatiana.", ["My", "I", "Me"], "My", say="My name is Tatiana.", ru="Меня зовут Татьяна."),
                    ch("What is ___ name?", ["you", "your", "yours"], "your", say="What is your name?", ru="Как вас зовут?"),
                    ch("This is Valery. ___ wife is Tatiana.", ["Her", "His", "He"], "His", say="His wife is Tatiana.", ru="Это Валерий. Его жена Татьяна."),
                    ch("This is Tatiana. ___ son is Yaroslav.", ["His", "Her", "She"], "Her", say="Her son is Yaroslav.", ru="Это Татьяна. Её сын Ярослав."),
                    ch("___ room is big.", ["Our", "We", "Us"], "Our", say="Our room is big.", ru="Наш номер большой."),
                    ch("I love ___ wife.", ["my", "his", "your"], "my", say="I love my wife.", ru="Я люблю свою жену."),
                    ch("They are at ___ hotel.", ["they", "their", "our"], "their", say="They are at their hotel.", ru="Они в своём отеле."),
                    ch("Tanya, ___ photo is beautiful!", ["you", "your", "my"], "your", say="Tanya, your photo is beautiful!", ru="Таня, твоё фото красивое!")]),
        dict(id="l2-s", type="choose", title="Жена Валерия: 's", topic="Притяжательное 's", hint="жена Валерия = Valery's wife",
             items=[ch("жена Валерия", ["Valery's wife", "wife Valery", "Valery wife's"], "Valery's wife", say="Valery's wife"),
                    ch("сын Татьяны", ["son Tatiana", "Tatiana's son", "Tatianas son"], "Tatiana's son", say="Tatiana's son"),
                    ch("имя моего сына", ["my son's name", "name my son", "my sons name's"], "my son's name", say="my son's name"),
                    ch("друг Эммы", ["Emma's friend", "friend's Emma", "Emma friend"], "Emma's friend", say="Emma's friend")]),
        dict(id="l2-build", type="build", title="Собери фразу", topic="Предложения с my, your…", hint="Кто/чей + am/is/are + что",
             items=[bd("Меня зовут Татьяна.", "My name is Tatiana"), bd("Как вас зовут?", "What is your name"), bd("Наш номер большой.", "Our room is big"),
                    bd("Я люблю свою жену.", "I love my wife"), bd("Её сын дома.", "Her son is at home"), bd("Его жена в отпуске.", "His wife is on holiday")]),
        dict(id="l2-words", type="choose", title="Слова: еда", topic="Слова урока 2", hint="Выберите слово по-английски", items=word_quiz(W2[7:], 15)),
        dict(id="l2-listen", type="listen", title="Послушай и выбери", topic="Аудирование", hint="Нажмите 🔊 и выберите, что прозвучало",
             items=[ls("What is your name?", ["What is your name?", "What is his name?", "What is her name?"]), ls("My steak is delicious!", ["My steak is delicious!", "My cake is delicious!", "Your steak is delicious!"]),
                    ls("The bill, please.", ["The bill, please.", "The menu, please.", "A beer, please."]), ls("Her son is at home.", ["Her son is at home.", "His son is at home.", "Her son is at work."]),
                    ls("A glass of champagne, please!", ["A glass of champagne, please!", "A glass of wine, please!", "A cup of coffee, please!"]), ls("We are on holiday!", ["We are on holiday!", "We are at home!", "We are at work!"])]),
        dict(id="l2-story", type="build", title="Фразы из мультика", topic="Фразы из мультика", hint="Как в ресторане",
             items=[bd("Бокал шампанского, пожалуйста!", "A glass of champagne, please"), bd("Мы в отпуске!", "We are on holiday"),
                    bd("Стоп! Сначала фото!", "Stop! Photo first"), bd("Мои яйца холодные!", "My eggs are cold"), bd("Счёт, пожалуйста!", "The bill, please")]),
    ])

W3 = [("👇", "this", "зис", "это (рядом)"), ("👉", "that", "зэт", "то (далеко)"), ("👇👇", "these", "зиз", "эти"), ("👉👉", "those", "зоуз", "те"),
      ("6️⃣", "six", "сикс", "шесть"), ("7️⃣", "seven", "сэвн", "семь"), ("8️⃣", "eight", "эйт", "восемь"), ("9️⃣", "nine", "найн", "девять"), ("🔟", "ten", "тэн", "десять"),
      ("1️⃣1️⃣", "eleven", "илЭвн", "одиннадцать"), ("1️⃣2️⃣", "twelve", "твэлв", "двенадцать"), ("1️⃣5️⃣", "fifteen", "фифтИн", "пятнадцать"), ("2️⃣0️⃣", "twenty", "твЭнти", "двадцать"),
      ("🏬", "shop", "шоп", "магазин"), ("👗", "dress", "дрэс", "платье"), ("👕", "T-shirt", "тИ-шёрт", "футболка"), ("👠", "shoes", "шуз", "туфли, обувь"), ("👜", "bag", "бэг", "сумка"),
      ("👒", "hat", "хэт", "шляпа"), ("🧥", "jacket", "джЭкит", "куртка"), ("🧣", "scarf", "скаф", "шарф"), ("💷", "pound", "паунд", "фунт"), ("💰", "money", "мАни", "деньги"),
      ("👍", "cheap", "чип", "дешёвый"), ("💎", "expensive", "икспЭнсив", "дорогой"), ("📏", "size", "сайз", "размер")]

L3 = dict(
    id=3, title="Урок 3", subtitle="Это и то: this, that, these, those. Числа и цены",
    videos=[dict(id="l3-grammar", kind="grammar", title="Грамматика: this, that, числа", src="videos/l3-grammar.mp4?v=1", poster="videos/l3-grammar.jpg"),
            dict(id="l3-words", kind="words", title="Слова: одежда и покупки", src="videos/l3-words.mp4?v=1", poster="videos/l3-words.jpg"),
            dict(id="l3-story", kind="story", title="Мультик: Магазин", src="videos/l3-story.mp4?v=1", poster="videos/l3-story.jpg")],
    words=words(W3),
    exercises=[
        dict(id="l3-dem", type="choose", title="this, that, these, those", topic="this / that / these / those", hint="рядом: this, these · далеко: that, those · много: these, those",
             items=[ch("___ is my bag. 👜 (рядом)", ["This", "These", "Those"], "This", say="This is my bag.", ru="Это моя сумка."),
                    ch("___ is a hotel. 🏨 (далеко)", ["This", "That", "Those"], "That", say="That is a hotel.", ru="Вон то отель."),
                    ch("___ are my shoes. 👠 (рядом)", ["This", "These", "That"], "These", say="These are my shoes.", ru="Это мои туфли."),
                    ch("___ are cheap. 👕👕 (далеко)", ["That", "These", "Those"], "Those", say="Those are cheap.", ru="Те дешёвые."),
                    ch("This dress ___ beautiful.", ["is", "are", "am"], "is", say="This dress is beautiful.", ru="Это платье красивое."),
                    ch("These shoes ___ new.", ["is", "are", "am"], "are", say="These shoes are new.", ru="Эти туфли новые."),
                    ch("Those bags ___ expensive.", ["is", "are", "am"], "are", say="Those bags are expensive.", ru="Те сумки дорогие."),
                    ch("That hat ___ terrible!", ["is", "are", "am"], "is", say="That hat is terrible!", ru="Та шляпа ужасная!")]),
        dict(id="l3-num", type="choose", title="Числа 6–20", topic="Числа", hint="13–19 кончаются на -teen, ударение в конце",
             items=[ch(n, opts, ans, say=ans) for n, opts, ans in [("7", ["seven", "six", "eleven"], "seven"), ("12", ["twenty", "twelve", "two"], "twelve"),
                    ("15", ["fifty", "fifteen", "five"], "fifteen"), ("9", ["nine", "nineteen", "ninety"], "nine"), ("20", ["twelve", "twenty", "two"], "twenty"),
                    ("13", ["thirty", "thirteen", "three"], "thirteen"), ("8", ["eight", "eighteen", "eighty"], "eight"), ("11", ["eleven", "seven", "one"], "eleven")]]),
        dict(id="l3-price", type="choose", title="Сколько стоит?", topic="Цены", hint="How much is it? · How much are they?",
             items=[ch("Сколько это стоит?", ["How much is it?", "How much it is?", "How many is it?"], "How much is it?", say="How much is it?"),
                    ch("Сколько они стоят?", ["How much are they?", "How much is they?", "How much they are?"], "How much are they?", say="How much are they?"),
                    ch("Это стоит десять фунтов.", ["It is ten pounds.", "It ten pounds.", "It are ten pounds."], "It is ten pounds.", say="It is ten pounds."),
                    ch("Это дёшево!", ["It is cheap!", "It is expensive!", "It is big!"], "It is cheap!", say="It is cheap!"),
                    ch("Это дорого!", ["It is cheap!", "It is expensive!", "It is small!"], "It is expensive!", say="It is expensive!")]),
        dict(id="l3-build", type="build", title="Собери фразу", topic="Предложения: магазин", hint="this/that + is · these/those + are",
             items=[bd("Это моя сумка.", "This is my bag"), bd("Эти туфли дешёвые.", "These shoes are cheap"), bd("Сколько это стоит?", "How much is it"),
                    bd("Это стоит двенадцать фунтов.", "It is twelve pounds"), bd("Та шляпа ужасная!", "That hat is terrible"), bd("Какой у вас размер?", "What is your size")]),
        dict(id="l3-words", type="choose", title="Слова: покупки", topic="Слова урока 3", hint="Выберите слово по-английски", items=word_quiz(W3[13:], 13)),
        dict(id="l3-listen", type="listen", title="Послушай и выбери", topic="Аудирование", hint="Нажмите 🔊 и выберите, что прозвучало",
             items=[ls("How much is this dress?", ["How much is this dress?", "How much is that bag?", "How much are these shoes?"]), ls("It is fifteen pounds.", ["It is fifteen pounds.", "It is fifty pounds.", "It is five pounds."]),
                    ls("These shoes are cheap.", ["These shoes are cheap.", "Those shoes are cheap.", "These shoes are expensive."]), ls("That hat is terrible!", ["That hat is terrible!", "This hat is beautiful!", "That bag is terrible!"]),
                    ls("Thirteen.", ["Thirteen.", "Thirty.", "Three."]), ls("What is your size?", ["What is your size?", "What is your name?", "What is the price?"])]),
        dict(id="l3-story", type="build", title="Фразы из мультика", topic="Фразы из мультика", hint="Как в магазине",
             items=[bd("Сколько стоит это платье?", "How much is this dress"), bd("Это стоит двадцать фунтов.", "It is twenty pounds"),
                    bd("Эта футболка очень маленькая.", "This T-shirt is very small"), bd("Эта шляпа ужасная!", "This hat is terrible"), bd("Наши сумки полные!", "Our bags are full")]),
    ])

W4 = [("🛣️", "street", "стрит", "улица"), ("🌳", "park", "парк", "парк"), ("🏦", "bank", "бэнк", "банк"), ("💊", "pharmacy", "фАрмэси", "аптека"), ("🏥", "hospital", "хОспитл", "больница"),
      ("🛒", "supermarket", "сУпэмакит", "супермаркет"), ("🚉", "station", "стЭйшн", "вокзал, станция"), ("🚌", "bus", "бас", "автобус"), ("🚕", "taxi", "тЭкси", "такси"),
      ("🏛️", "museum", "мьюзИэм", "музей"), ("🚻", "toilet", "тОйлит", "туалет"), ("🗺️", "map", "мэп", "карта"), ("📍", "near", "нИэ", "рядом, возле"),
      ("⬅️", "left", "лэфт", "налево"), ("➡️", "right", "райт", "направо"), ("⬆️", "straight", "стрэйт", "прямо"), ("❓", "where", "уЭа", "где"), ("🙋", "Excuse me!", "икскьЮз ми", "Извините!")]

L4 = dict(
    id=4, title="Урок 4", subtitle="There is / there are. Где? Дорога по городу",
    videos=[dict(id="l4-grammar", kind="grammar", title="Грамматика: there is, there are, where", src="videos/l4-grammar.mp4?v=1", poster="videos/l4-grammar.jpg"),
            dict(id="l4-words", kind="words", title="Слова: город", src="videos/l4-words.mp4?v=1", poster="videos/l4-words.jpg"),
            dict(id="l4-story", kind="story", title="Мультик: Где наш отель?", src="videos/l4-story.mp4?v=1", poster="videos/l4-story.jpg")],
    words=words(W4),
    exercises=[
        dict(id="l4-there", type="choose", title="There is или there are?", topic="There is / there are", hint="один: there is · много: there are",
             items=[ch("There ___ a bank near here.", ["is", "are"], "is", say="There is a bank near here.", ru="Рядом есть банк."),
                    ch("There ___ two parks.", ["is", "are"], "are", say="There are two parks.", ru="Есть два парка."),
                    ch("There ___ a pharmacy on this street.", ["is", "are"], "is", say="There is a pharmacy on this street.", ru="На этой улице есть аптека."),
                    ch("There ___ many museums in London.", ["is", "are"], "are", say="There are many museums in London.", ru="В Лондоне много музеев."),
                    ch("There ___ five bags in my hands!", ["is", "are"], "are", say="There are five bags in my hands!", ru="У меня в руках пять пакетов!"),
                    ch("There ___ a map on my phone.", ["is", "are"], "is", say="There is a map on my phone.", ru="У меня в телефоне есть карта.")]),
        dict(id="l4-q", type="choose", title="Вопросы и ответы", topic="Is there…? / Where…?", hint="Is there…? · Where is…? · Yes, there is.",
             items=[ch("Здесь рядом есть аптека?", ["Is there a pharmacy near here?", "There is a pharmacy near here?", "Are there a pharmacy near here?"], "Is there a pharmacy near here?", say="Is there a pharmacy near here?"),
                    ch("Ответьте «да»: Is there a bank?", ["Yes, there is.", "Yes, it is.", "Yes, there are."], "Yes, there is.", say="Yes, there is."),
                    ch("Ответьте «нет»: Is there a park?", ["No, there isn't.", "No, there aren't.", "No, it not."], "No, there isn't.", say="No, there isn't."),
                    ch("Где отель?", ["Where is the hotel?", "Where the hotel is?", "Where are the hotel?"], "Where is the hotel?", say="Where is the hotel?"),
                    ch("Извините, где туалет?", ["Excuse me, where is the toilet?", "Sorry me, where toilet?", "Excuse, where is toilet?"], "Excuse me, where is the toilet?", say="Excuse me, where is the toilet?")]),
        dict(id="l4-dir", type="choose", title="Налево, направо, прямо", topic="Дорога", hint="left · right · straight",
             items=[ch("⬅️ Поверните налево.", ["Turn left.", "Turn right.", "Go straight."], "Turn left.", say="Turn left."),
                    ch("➡️ Поверните направо.", ["Turn left.", "Turn right.", "Go straight."], "Turn right.", say="Turn right."),
                    ch("⬆️ Идите прямо.", ["Turn left.", "Turn right.", "Go straight."], "Go straight.", say="Go straight."),
                    ch("📍 Это возле банка.", ["It is near the bank.", "It is the bank.", "It near bank."], "It is near the bank.", say="It is near the bank.")]),
        dict(id="l4-build", type="build", title="Собери фразу", topic="Предложения: город", hint="There is/are … · Where is …?",
             items=[bd("Рядом есть банк.", "There is a bank near here"), bd("Есть два парка.", "There are two parks"), bd("Где наш отель?", "Where is our hotel"),
                    bd("Здесь рядом есть отель?", "Is there a hotel near here"), bd("Отель возле банка.", "The hotel is near the bank"), bd("Мой телефон сел.", "My phone is dead")]),
        dict(id="l4-words", type="choose", title="Слова: город", topic="Слова урока 4", hint="Выберите слово по-английски", items=word_quiz(W4, 14)),
        dict(id="l4-listen", type="listen", title="Послушай и выбери", topic="Аудирование", hint="Нажмите 🔊 и выберите, что прозвучало",
             items=[ls("Where is the station?", ["Where is the station?", "Where is the hotel?", "Where is the bank?"]), ls("Turn right.", ["Turn right.", "Turn left.", "Go straight."]),
                    ls("There is a park near here.", ["There is a park near here.", "There is a bank near here.", "There are two parks."]),
                    ls("Is there a pharmacy near here?", ["Is there a pharmacy near here?", "Is there a hospital near here?", "Is there a taxi near here?"]),
                    ls("Excuse me!", ["Excuse me!", "Thank you!", "Nice to meet you!"])]),
        dict(id="l4-story", type="build", title="Фразы из мультика", topic="Фразы из мультика", hint="Как в Лондоне",
             items=[bd("Где наш отель?", "Where is our hotel"), bd("Извините! Здесь рядом есть отель?", "Excuse me! Is there a hotel near here"),
                    bd("Да, есть. Поверните налево.", "Yes, there is. Turn left"), bd("У меня в руках пять пакетов!", "There are five bags in my hands")]),
    ])

LESSONS = [L0, L1, L2, L3, L4]
