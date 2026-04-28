from spellchecker import SpellChecker

class SpellCheckApp:
    def __init__(self):
        self.spell = SpellChecker()

    def correct_text(self, text):
        words = text.split()
        corrected_words = []

        for word in words:
            corrected_word = self.spell.correction(word)

            # Handle None case
            if corrected_word is None:
                corrected_word = word

            if corrected_word != word.lower():
                print(f"Corrected '{word}' to '{corrected_word}'")

            corrected_words.append(corrected_word)

        return ' '.join(corrected_words)

    def run(self):
        print("Welcome to the Spell Checker App!")

        while True:
            text = input("\nEnter a sentence (or type 'exit' to quit): ")

            if text.lower() == 'exit':
                print("Goodbye!")
                break

            corrected_text = self.correct_text(text)
            print(f"Corrected Text: {corrected_text}")


if __name__ == "__main__":
    app = SpellCheckApp()
    app.run()