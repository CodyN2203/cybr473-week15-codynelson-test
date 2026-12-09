## This example will be useful for the module on Machine Learning.
## For Assignment #16 - Don't Worry about it unless you want to get ahead.

import random
import nltk

from nltk.tokenize import word_tokenize
# Tokenizing means splitting text into tokens - words or processable chunks

from nltk.corpus import stopwords

# Stop Words are words that are not super helpful to processing
# Common words like “the”, “and”, “is” etc.

# Comment these out after the first successful run
# NLTK Already provides some models for us.

def download_nltk_data():

    # The Code Below Avoids SSL Errors When Downloading the NLTK Data
    import ssl
    try:
        _create_unverified_https_context = ssl._create_unverified_context
    except AttributeError:
        pass
    else:
        ssl._create_default_https_context = _create_unverified_https_context

    nltk.download("punkt")       # tokenizer models
    nltk.download("stopwords")   # stopword list


# download_nltk_data() # <--- Comment This out once you run it once.

# Create Some labeled data and categorize it in this format
documents = [
    ("I love this product, it works great", "positive"),
    ("Absolutely terrible experience, will not buy again", "negative"),
    ("The food was horrible, will never visit again", "negative"),
    ("Pretty good overall, I'm satisfied", "positive"),
    ("This is the worst thing I've ever purchased", "negative"),
    ("Amazing! Exceeded all my expectations", "positive"),
    ("Bad quality and awful support", "negative"),
    ("The meal was excellent, will definitely come again", "positive"),
    ("It was so good, I hated that I couldn't stay longer.", "positive"),
    ("I did not like the olives at all.", "negative"),
]

#  Set Your English Stop Words
all_stop_words = set(stopwords.words("english"))
negation_words = {"not", "no", "nor", "never"} # Consider what would happen if we took these out
stop_words = all_stop_words - negation_words

# Tokenize and Clean the Words
def tokenize_and_clean(text):
    # Convert all the text to lowercase
    lower_text = text.lower()

    # Tokenize text into words/ workable chunks
    tokens = word_tokenize(lower_text)

    # Create an empty list to store the clean tokens
    clean_tokens = []

    # Loop through each token
    for token in tokens:
        # Keep only alphabetic tokens and remove the stopwords
        if token.isalpha() and token not in stop_words:
            clean_tokens.append(token)

    # Return the filtered list
    return clean_tokens

    # For larger data sets we would even consider stemming.

# NLTK classifiers like NaiveBayesClassifier don’t understand raw text
# They require feature dictionaries of the form:
'''
{'feature_name': value, 'feature_name2': value2, ...}
ie..
{contains(amazing): True, contains(product): True}
'''
## This function converts the features to usable data.
## Check out https://www.nltk.org/book/ch06.html#document-classification

def text_to_features(text):
    tokens = tokenize_and_clean(text)
    return {f"contains({word})": True for word in tokens}

# Obtain the features as a set.
feature_sets = [(text_to_features(text), label) for text, label in documents]

# Shuffle the text to avoid ordering bias
random.shuffle(feature_sets)

# Simple train/test split
split_index = int(0.8 * len(feature_sets))
train_set = feature_sets[:split_index]
test_set = feature_sets[split_index:]

# Train a Classifier
from nltk.classify import NaiveBayesClassifier
from nltk.classify.util import accuracy as nltk_accuracy

classifier = NaiveBayesClassifier.train(train_set)

# Evaluate Data
print("Accuracy:", nltk_accuracy(classifier, test_set))

# Show the most informative features NLTK found
classifier.show_most_informative_features(10)

# Use the Model to Classify Text
def classify_text(text):
    feats = text_to_features(text)
    return classifier.classify(feats)

examples = [
    "The service was fantastic and I loved the staff",
    "Horrible quality, complete waste of money",
    "I did not like the service.",
    "I hated it.", # how did this one get rated? Why?
    "My food was bad.",
    "My favorite place, I will definitely come back.",
]

# Review how the examples were classified.
def print_examples():
    for ex in examples:
        print(f"{ex!r} -> {classify_text(ex)}")

print_examples()