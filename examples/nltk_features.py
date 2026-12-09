#
# NLTK QUERY Example
#

import nltk  # Import the Natural Language Toolkit
from nltk.corpus import stopwords

# Use the Gutenberg Corpus
from nltk.corpus import gutenberg
from time import sleep
from prettytable import PrettyTable

def setup_nltk():
    # The Code Below Avoids SSL Errors When Downloading the NLTK Data
    import ssl
    try:
        _create_unverified_https_context = ssl._create_unverified_context
    except AttributeError:
        pass
    else:
        ssl._create_default_https_context = _create_unverified_https_context

    nltk.download("gutenberg")
    nltk.download("punkt")
    nltk.download("stopwords")




# setup_nltk() <-- Uncomment this if you haven't downloaded all the NLTK Stuff above

stop_set = set(stopwords.words('english')) # Set of Stop Words


# Class to perform NLTK Queries
class NLTKQuery:
    def text_corpus_init(self, file_id="carroll-alice.txt", text:str=None):

        if text: # If Text is Specified Default to using the specified Text
            self.rawText = text
            print("Corpus successfully loaded:", "Custom Text Provided")
        else:   # Otherwise use the gutenberg texts provided by nltk
            if file_id not in gutenberg.fileids():
                print("Please provide a valid Gutenberg file. The Available options are:")
                print(gutenberg.fileids())
                return "Corpus Creation Failed"
            else:
                print("Processing Gutenberg file: ", file_id)
                self.rawText = gutenberg.raw(file_id)
                print("Corpus successfully loaded:", file_id)

        # Load raw text, tokenize, and wrap in nltk.Text for concordance/similar
        self.tokens = nltk.word_tokenize(self.rawText)
        self.TextCorpus = nltk.Text(self.tokens)
        self.ActiveTextCorpus = True

        return "Success"

    # Print The Length of the Corpus
    def get_corpus_length(self):
        return len(self.rawText)

    def print_corpus_length(self):
        print("\n\nCorpus Text Length: ", '{:,}'.format(self.get_corpus_length()))


    # Print the Number of Tokens
    def print_tokens_found(self):
        """Print the number of tokens (words/punctuation) in the corpus."""
        print("\n\nTokens Found: ", '{:,}'.format(len(self.tokens)))

    # Print the Size of the Vocabulary  - Unique Words
    def print_vocab_size(self):
        print("\n\nCalculating Vocabulary Size...")
        # You will code this piece

    # Print the top collocations (common word pairs)
    def print_collocation(self):
        print("\n\nCompiling Top 20 Collocations ...")
        # You will code this piece

    # Ask for a word and see how often it occurs
    def search_word_occurrence(self):
        """Ask for a word and print how often it occurs."""
        my_word = input("\n\nEnter Search Word : ").strip()
        if my_word:
            print("Searching for: ", my_word)
            # You will code this piece

    # Show the Word in Context
    def generate_concordance(self):
        """Ask for a word and show concordance lines (word-in-context)."""
        my_word = input("\n\nEnter word to Concord : ").strip()
        if my_word:
            print("Compiling First 50 Concordance Entries ...")
            # You will code this piece

    # Ask for a seed word and show words used in similar contexts
    def generate_similarities(self):
        my_word = input("\n\nEnter seed word : ").strip()
        if my_word:
            print("Compiling First 100 Similarity Entries ...")
            # You will code this piece

    #Ask for a word and print its first index in the token list.
    def print_word_index(self):
        my_word = input("\n\nFind first occurrence of what Word? : ").strip()
        if my_word:
            print("Searching for first occurrence of: ", my_word)
            # You will code this piece

    def print_vocabulary(self):
        """Print top vocabulary items and their frequencies."""
        print("\n\nCompiling Top 50 Vocabulary Frequencies")
        table = PrettyTable(["Vocabulary", "Occurrences"])
        # Your Code Goes Here

    # Show the Full Raw Text
    def print_entire_corpus(self):
        print("\n\n===== FULL CORPUS TEXT =====\n")
        print(self.rawText)



def print_menu():
    """Function to print the NLTK Query Option Menu."""
    print("========== NLTK Query Options =========")
    print("[1]    Print Length of Corpus")
    print("[2]    Print Number of Tokens Found")
    print("[3]    Print Vocabulary Size")
    print("[4]    Search for Word Occurrence")
    print("[5]    Generate Concordance")
    print("[6]    Generate Similarities")
    print("[7]    Print Word Index")
    print("[8]    Print Vocabulary (Top 50)")
    print("[9]    Print Entire Text")

    print()
    print("[0]    Exit NLTK Experimentation")
    print()


# Get the Menu for the user
def get_user_selection():
    print_menu()

    while True:
        try:
            sel = input('Select an Option from 0 - 9')
            menu_selection = int(sel)
        except ValueError:
            print('Invalid input. Enter a value between 0 - 9.')
            continue

        if menu_selection not in range(0, 10):
            print('Invalid input. Enter a value between 0 - 9.')
            continue

        return menu_selection


if __name__ == '__main__':
    # You can adjust this later to take in text perhaps?
    fileid = input("Enter Gutenberg file: ").strip()
    if not fileid:
        fileid = "carroll-alice.txt" # Default to ALice

    # Attempt to create a text Corpus
    query_tool = NLTKQuery() # This is our NLTK Query
    result = query_tool.text_corpus_init(fileid)

    if result == "Success":
        menu_selection = -1
        while menu_selection != 0:

            if menu_selection != -1:
                print()
                _ = input('Press Enter to continue...')
                print_menu()

            menu_selection = get_user_selection()

            if menu_selection == 1:
                query_tool.print_corpus_length()

            elif menu_selection == 2:
                query_tool.print_tokens_found()

            elif menu_selection == 3:
                query_tool.print_vocab_size()

            elif menu_selection == 4:
                query_tool.search_word_occurrence()

            elif menu_selection == 5:
                query_tool.generate_concordance()

            elif menu_selection == 6:
                query_tool.generate_similarities()

            elif menu_selection == 7:
                query_tool.print_word_index()

            elif menu_selection == 8:
                query_tool.print_vocabulary()

            elif menu_selection == 9:
                query_tool.print_entire_corpus()

            elif menu_selection == 0:
                print("Goodbye")
                print()

            elif menu_selection == -1:
                continue

            else:
                print("Unexpected error condition")
                menu_selection = 0

            sleep(2)

    else:
        print("Closing NLTK Query Experimentation")
