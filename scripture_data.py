"""Shared scripture dataset used by doctrinal mastery games."""

VERSES = [
    {
        "reference": "Matthew 5:14–16",
        "source": "New Testament",
        "text": "Ye are the light of the world. A city that is set on an hill cannot be hid. Neither do men light a candle, and put it under a bushel, but on a candlestick; and it giveth light unto all that are in the house. Let your light so shine before men, that they may see your good works, and glorify your Father which is in heaven.",
        "blanks": ["light", "world", "city", "hill", "candle", "bushel", "shine", "works", "glorify", "heaven"],
    },
    {
        "reference": "Matthew 11:28–30",
        "source": "New Testament",
        "text": "Come unto me, all ye that labour and are heavy laden, and I will give you rest. Take my yoke upon you, and learn of me; for I am meek and lowly in heart: and ye shall find rest unto your souls. For my yoke is easy, and my burden is light.",
        "blanks": ["labour", "heavy", "laden", "rest", "yoke", "learn", "meek", "heart", "souls", "burden"],
    },
    {
        "reference": "Matthew 16:15–19",
        "source": "New Testament",
        "text": "He saith unto them, But whom say ye that I am? And Simon Peter answered and said, Thou art the Christ, the Son of the living God. And Jesus answered and said unto him, Blessed art thou, Simon Bar-jona: for flesh and blood hath not revealed it unto thee, but my Father which is in heaven. And I say also unto thee, That thou art Peter, and upon this rock I will build my church; and the gates of hell shall not prevail against it. And I will give unto thee the keys of the kingdom of heaven: and whatsoever thou shalt bind on earth shall be bound in heaven: and whatsoever thou shalt loose on earth shall be loosed in heaven.",
        "blanks": ["Christ", "living", "flesh", "revealed", "rock", "church", "gates", "keys", "kingdom", "bound"],
    },
    {
        "reference": "Matthew 22:36–39",
        "source": "New Testament",
        "text": "Master, which is the great commandment in the law? Jesus said unto him, Thou shalt love the Lord thy God with all thy heart, and with all thy soul, and with all thy mind. This is the first and great commandment. And the second is like unto it, Thou shalt love thy neighbour as thyself.",
        "blanks": ["Master", "great", "commandment", "love", "Lord", "heart", "soul", "mind", "first", "neighbour"],
    },
    {
        "reference": "Luke 2:10–12",
        "source": "New Testament",
        "text": "And the angel said unto them, Fear not: for, behold, I bring you good tidings of great joy, which shall be to all people. For unto you is born this day in the city of David a Saviour, which is Christ the Lord. And this shall be a sign unto you; Ye shall find the babe wrapped in swaddling clothes, lying in a manger.",
        "blanks": ["angel", "tidings", "joy", "born", "David", "Saviour", "Christ", "sign", "babe", "manger"],
    },
    {
        "reference": "Luke 22:19–20",
        "source": "New Testament",
        "text": "And he took bread, and gave thanks, and brake it, and gave unto them, saying, This is my body which is given for you: this do in remembrance of me. Likewise also the cup after supper, saying, This cup is the new testament in my blood, which is shed for you.",
        "blanks": ["bread", "thanks", "brake", "body", "remembrance", "cup", "supper", "testament", "blood", "shed"],
    },
    {
        "reference": "Luke 24:36–39",
        "source": "New Testament",
        "text": "And as they thus spake, Jesus himself stood in the midst of them, and saith unto them, Peace be unto you. But they were terrified and affrighted, and supposed that they had seen a spirit. And he said unto them, Why are ye troubled? and why do thoughts arise in your hearts? Behold my hands and my feet, that it is I myself: handle me, and see; for a spirit hath not flesh and bones, as ye see me have.",
        "blanks": ["Peace", "terrified", "spirit", "troubled", "thoughts", "hearts", "hands", "feet", "flesh", "bones"],
    },
    {
        "reference": "John 3:5",
        "source": "New Testament",
        "text": "Jesus answered, Verily, verily, I say unto thee, Except a man be born of water and of the Spirit, he cannot enter into the kingdom of God.",
        "blanks": ["Jesus", "Verily", "Except", "man", "born", "water", "Spirit", "enter", "kingdom", "God"],
    },
    {
        "reference": "John 3:16",
        "source": "New Testament",
        "text": "For God so loved the world, that he gave his only begotten Son, that whosoever believeth in him should not perish, but have everlasting life.",
        "blanks": ["God", "loved", "world", "gave", "begotten", "Son", "believeth", "perish", "everlasting", "life"],
    },
    {
        "reference": "John 7:17",
        "source": "New Testament",
        "text": "If any man will do his will, he shall know of the doctrine, whether it be of God, or whether I speak of myself.",
        "blanks": ["man", "will", "shall", "know", "doctrine", "whether", "God", "speak", "myself", "any"],
    },
    {
        "reference": "John 17:3",
        "source": "New Testament",
        "text": "And this is life eternal, that they might know thee the only true God, and Jesus Christ, whom thou hast sent.",
        "blanks": ["life", "eternal", "might", "know", "only", "true", "God", "Jesus", "Christ", "sent"],
    },
    {
        "reference": "1 Corinthians 6:19–20",
        "source": "New Testament",
        "text": "What? know ye not that your body is the temple of the Holy Ghost which is in you, which ye have of God, and ye are not your own? For ye are bought with a price: therefore glorify God in your body, and in your spirit, which are God’s.",
        "blanks": ["body", "temple", "Holy", "Ghost", "God", "own", "bought", "price", "glorify", "spirit"],
    },
    {
        "reference": "1 Corinthians 11:11",
        "source": "New Testament",
        "text": "Nevertheless neither is the man without the woman, neither the woman without the man, in the Lord.",
        "blanks": ["Nevertheless", "neither", "is", "the", "man", "without", "woman", "in", "Lord"],
    },
    {
        "reference": "1 Corinthians 15:20–22",
        "source": "New Testament",
        "text": "But now is Christ risen from the dead, and become the firstfruits of them that slept. For since by man came death, by man came also the resurrection of the dead. For as in Adam all die, even so in Christ shall all be made alive.",
        "blanks": ["Christ", "risen", "dead", "firstfruits", "slept", "death", "resurrection", "Adam", "die", "alive"],
    },
    {
        "reference": "1 Corinthians 15:40–42",
        "source": "New Testament",
        "text": "There are also celestial bodies, and bodies terrestrial: but the glory of the celestial is one, and the glory of the terrestrial is another. There is one glory of the sun, and another glory of the moon, and another glory of the stars: for one star differeth from another star in glory. So also is the resurrection of the dead. It is sown in corruption; it is raised in incorruption:",
        "blanks": ["celestial", "terrestrial", "glory", "sun", "moon", "stars", "resurrection", "dead", "corruption", "incorruption"],
    },
    {
        "reference": "Ephesians 1:10",
        "source": "New Testament",
        "text": "That in the dispensation of the fulness of times he might gather together in one all things in Christ, both which are in heaven, and which are on earth; even in him:",
        "blanks": ["dispensation", "fulness", "times", "gather", "together", "one", "things", "Christ", "heaven", "earth"],
    },
    {
        "reference": "Ephesians 2:19–20",
        "source": "New Testament",
        "text": "Now therefore ye are no more strangers and foreigners, but fellowcitizens with the saints, and of the household of God; And are built upon the foundation of the apostles and prophets, Jesus Christ himself being the chief corner stone;",
        "blanks": ["strangers", "foreigners", "fellowcitizens", "saints", "household", "foundation", "apostles", "prophets", "chief", "stone"],
    },
    {
        "reference": "2 Thessalonians 2:1–3",
        "source": "New Testament",
        "text": "Now we beseech you, brethren, by the coming of our Lord Jesus Christ, and by our gathering together unto him, That ye be not soon shaken in mind, or be troubled, neither by spirit, nor by word, nor by letter as from us, as that the day of Christ is at hand. Let no man deceive you by any means: for that day shall not come, except there come a falling away first, and that man of sin be revealed, the son of perdition;",
        "blanks": ["coming", "gathering", "shaken", "troubled", "deceive", "falling", "away", "sin", "revealed", "perdition"],
    },
    {
        "reference": "2 Timothy 3:15–17",
        "source": "New Testament",
        "text": "And that from a child thou hast known the holy scriptures, which are able to make thee wise unto salvation through faith which is in Christ Jesus. All scripture is given by inspiration of God, and is profitable for doctrine, for reproof, for correction, for instruction in righteousness: That the man of God may be perfect, throughly furnished unto all good works.",
        "blanks": ["child", "holy", "scriptures", "wise", "salvation", "faith", "inspiration", "doctrine", "righteousness", "perfect"],
    },
    {
        "reference": "Hebrews 12:9",
        "source": "New Testament",
        "text": "Furthermore we have had fathers of our flesh which corrected us, and we gave them reverence: shall we not much rather be in subjection unto the Father of spirits, and live?",
        "blanks": ["fathers", "flesh", "corrected", "gave", "reverence", "rather", "subjection", "Father", "spirits", "live"],
    },
    {
        "reference": "James 1:5–6",
        "source": "New Testament",
        "text": "If any of you lack wisdom, let him ask of God, that giveth to all men liberally, and upbraideth not; and it shall be given him. But let him ask in faith, nothing wavering. For he that wavereth is like a wave of the sea driven with the wind and tossed.",
        "blanks": ["lack", "wisdom", "ask", "God", "liberally", "upbraideth", "faith", "wavering", "wave", "wind"],
    },
    {
        "reference": "James 2:17–18",
        "source": "New Testament",
        "text": "Even so faith, if it hath not works, is dead, being alone. Yea, a man may say, Thou hast faith, and I have works: shew me thy faith without thy works, and I will shew thee my faith by my works.",
        "blanks": ["Even", "faith", "works", "dead", "alone", "man", "say", "shew", "without", "will"],
    },
    {
        "reference": "1 Peter 4:6",
        "source": "New Testament",
        "text": "For for this cause was the gospel preached also to them that are dead, that they might be judged according to men in the flesh, but live according to God in the spirit.",
        "blanks": ["cause", "gospel", "preached", "dead", "judged", "according", "men", "flesh", "live", "spirit"],
    },
    {
        "reference": "Revelation 20:12",
        "source": "New Testament",
        "text": "And I saw the dead, small and great, stand before God; and the books were opened: and another book was opened, which is the book of life: and the dead were judged out of those things which were written in the books, according to their works.",
        "blanks": ["dead", "small", "great", "stand", "God", "books", "opened", "life", "judged", "works"],
    },
]

# List of all 24 scripture references sorted for dropdown selection
ALL_REFERENCES = sorted([v["reference"] for v in VERSES])
