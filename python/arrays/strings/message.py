class TextEditor:
    def __init__(self, text):
        self.chars = list(text)

    def show_text(self):
        return "".join(self.chars)

    def count_letters(self):
        return sum(1 for ch in self.chars if ch.isalpha())

    def replace_symbol(self, old, new):
        for i in range(len(self.chars)):
            if self.chars[i] == old:
                self.chars[i] = new

    def reverse_text(self):
        self.chars.reverse()


editor = TextEditor("Hello Python!")

print(editor.show_text())
print(editor.count_letters())

editor.replace_symbol("o", "0")
print(editor.show_text())

editor.reverse_text()
print(editor.show_text())
