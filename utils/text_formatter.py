class TextFormatter():
    def align_text(self, text):
        MAX_TEXT_WIDTH = 11
        result = ''
        tmp = ''

        for word in text.strip().split(' '):
            if len(tmp + ' ' + word) > MAX_TEXT_WIDTH:
                result += tmp + '\n'
                tmp = word
            else:
                tmp += ' ' + word

        if tmp:
            result += tmp

        print(result)
        return result


text_formatter = TextFormatter()
