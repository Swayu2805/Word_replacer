def Replace():
    text = "Hi I Am Swayam Chandrashekhar Mule"
    print("Original String:", text)

    word_to_replace = input("Enter the word to replace: ")
    word_replacement = input("Enter the replacement word: ")

    new_text = text.replace(word_to_replace, word_replacement)
    print("Updated String:", new_text)

Replace()
