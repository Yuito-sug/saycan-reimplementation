from janome.tokenizer import Tokenizer

t = Tokenizer()


def pickWord(target: str) -> list[str]:
    result = []

    for token in t.tokenize(target):
        hinshi = token.part_of_speech.split(",")[0]
        if hinshi=="名詞":
            result.append(token.surface)
    
    return result
