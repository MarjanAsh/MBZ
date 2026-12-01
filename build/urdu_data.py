"""Urdu Alif Bay data shared by the workbook and the worksheet book."""

# (letter, name, Urdu word, Roman word, English meaning, emoji) — words that START with the letter
URDU = [
    ("ا", "Alif", "انگور", "Angoor", "grapes", "🍇"), ("آ", "Alif Madd", "آم", "Aam", "mango", "🥭"), ("ب", "Bay", "بکری", "Bakri", "goat", "🐐"), ("پ", "Pay", "پتنگ", "Patang", "kite", "🪁"),
    ("ت", "Tay", "تتلی", "Titli", "butterfly", "🦋"), ("ٹ", "Ttay", "ٹماٹر", "Tamatar", "tomato", "🍅"), ("ث", "Say", "ثمر", "Samar", "fruit", "🍑"),
    ("ج", "Jeem", "جہاز", "Jahaz", "aeroplane", "✈️"), ("چ", "Chay", "چاند", "Chaand", "moon", "🌙"), ("ح", "Bari Hay", "حلوہ", "Halwa", "sweet dish", "🍮"),
    ("خ", "Khay", "خرگوش", "Khargosh", "rabbit", "🐇"), ("د", "Daal", "درخت", "Darakht", "tree", "🌳"), ("ڈ", "Ddaal", "ڈھول", "Dhol", "drum", "🥁"),
    ("ذ", "Zaal", "ذکر", "Zikr", "remembering Allah", "📿"), ("ر", "Ray", "ریل گاڑی", "Rail gaari", "train", "🚂"), ("ز", "Zay", "زرافہ", "Zarafa", "giraffe", "🦒"),
    ("ژ", "Zhay", "ژالہ", "Zhaala", "hail", "🌨️"), ("س", "Seen", "سیب", "Saib", "apple", "🍎"), ("ش", "Sheen", "شیر", "Sher", "lion", "🦁"),
    ("ص", "Suaad", "صابن", "Saabun", "soap", "🧼"), ("ض", "Zuaad", "ضرب", "Zarb", "multiply", "✖️"), ("ط", "Toay", "طوطا", "Tota", "parrot", "🦜"),
    ("ظ", "Zoay", "ظہر", "Zuhr", "noon prayer", "☀️"), ("ع", "Ain", "عینک", "Ainak", "glasses", "👓"), ("غ", "Ghain", "غبارہ", "Ghubbara", "balloon", "🎈"),
    ("ف", "Fay", "فاختہ", "Faakhta", "dove", "🕊️"), ("ق", "Qaaf", "قلم", "Qalam", "pen", "🖊️"), ("ک", "Kaaf", "کیلا", "Kela", "banana", "🍌"),
    ("گ", "Gaaf", "گائے", "Gaaye", "cow", "🐄"), ("ل", "Laam", "لیموں", "Leemun", "lemon", "🍋"), ("م", "Meem", "مچھلی", "Machhli", "fish", "🐟"),
    ("ن", "Noon", "ناک", "Naak", "nose", "👃"), ("و", "Wao", "وقت", "Waqt", "time", "⏰"), ("ہ", "Choti Hay", "ہاتھی", "Haathi", "elephant", "🐘"),
    ("ی", "Choti Yay", "یخ", "Yakh", "ice", "🧊"),
]

# letters that never start a word — taught inside words
SPECIAL = [
    ("ڑ", "Rray", "پہاڑ", "Pahaar", "mountain", "⛰️"), ("ں", "Noon Ghunna", "ماں", "Maan", "mother", "👩"),
    ("ھ", "Do-chashmi Hay", "بھالو", "Bhaalu", "bear", "🐻"), ("ء", "Hamza", "چائے", "Chaaye", "tea", "☕"), ("ے", "Bari Yay", "پتے", "Pattay", "leaves", "🍃"),
]

# full chart order (40 letters)
ORDER = "ا آ ب پ ت ٹ ث ج چ ح خ د ڈ ذ ر ڑ ز ژ س ش ص ض ط ظ ع غ ف ق ک گ ل م ن ں و ہ ھ ء ی ے".split()
ALL = {r[0]: r for r in URDU + SPECIAL}

# similar-looking letters (for "find the letter" games)
SIMILAR = {"ا": "آ ل", "آ": "ا ل", "ب": "پ ت ث", "پ": "ب ت ث", "ت": "ٹ ث ب", "ٹ": "ت ث", "ث": "ت ب", "ج": "چ ح خ", "چ": "ج خ", "ح": "ج خ", "خ": "ح ج",
           "د": "ڈ ذ ر", "ڈ": "د ذ", "ذ": "د ڈ", "ر": "ز ڑ و", "ز": "ر ژ", "ژ": "ز ر", "س": "ش", "ش": "س", "ص": "ض", "ض": "ص", "ط": "ظ", "ظ": "ط",
           "ع": "غ", "غ": "ع", "ف": "ق", "ق": "ف", "ک": "گ ل", "گ": "ک", "ل": "ا ک", "م": "ہ", "ن": "ب ت", "و": "ر ز", "ہ": "م", "ی": "ے ن"}
