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
    videos=[dict(id="l0-grammar", kind="grammar", title="Грамматика с Иваном и Эммой", src="videos/l0-grammar.mp4", poster="videos/l0-grammar.jpg"),
            dict(id="l0-words", kind="words", title="Слова: на кухне", src="videos/l0-words.mp4", poster="videos/l0-words.jpg"),
            dict(id="l0-story", kind="story", title="Мультик: Кафе в аэропорту", src="videos/l0-story.mp4", poster="videos/l0-story.jpg")],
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
    videos=[dict(id="l1-grammar", kind="grammar", title="Грамматика: am, is, are", src="videos/l1-grammar.mp4", poster="videos/l1-grammar.jpg"),
            dict(id="l1-words", kind="words", title="Слова: семья и люди", src="videos/l1-words.mp4", poster="videos/l1-words.jpg"),
            dict(id="l1-story", kind="story", title="Мультик: Отель", src="videos/l1-story.mp4", poster="videos/l1-story.jpg")],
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

LESSONS = [L0, L1]
