# Categorizing Text with Scikit Learn

from sklearn.feature_extraction.text import TfidfVectorizer # Converts Raw Text into Numerical Features that a Machine can understand
from sklearn.linear_model import LogisticRegression  # This the actual classifier that learns from the numerical features
from sklearn.model_selection import train_test_split # This will separate your data into training and test
from sklearn.metrics import accuracy_score #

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


texts = [text for (text, label) in documents] # Split Text and Labels
labels = [label for (text, label) in documents] # Get the Labels

# So now we have two lists - one with text and one with labels.
# The labels and text have the same index.

# Our Texts are the features (X)
# Our Labels are the targets (Y)

# Here We Split these lists into Training and Testing
X_train_texts, X_test_texts, y_train, y_test = train_test_split(
    texts,
    labels,
    test_size=0.2,   # test_size=0.2 means 20% of the data will be used for testing
    random_state=42, # seed for reproducibility.
    stratify=labels  # stratify=labels makes sure that the testing is neatly split for example, not only testing positive reviews
)

# This Vectorizer - Tokenizes the text for us, Removes Stop Words By Passing in the stop_words,and computes the TF –IDF scores (importance of each word)
# TF - Term Frequency # IDF Inverse Document Frequency

vectorizer = TfidfVectorizer(
    stop_words="english",   # Use the built-in English stopword list
    ngram_range=(1, 2)      # Use unigrams and bigrams (e.g., "not good")
)


# Begin the Training
X_train = vectorizer.fit_transform(X_train_texts)

# fit -> learns which words/bigrams exist and their inverse document frequency (IDF) weights
# Common words will get a low IDF | Rare and meaningful words get a high IDF.

# transform -> converts each text into a numeric feature vector the ML can use

# Now Transform the Test List (not fit because we don't train the test)
X_test = vectorizer.transform(X_test_texts)


# Build and train the classifier
classifier = LogisticRegression(
    max_iter=1000,      # Allow enough iterations to allow the model to finish learning
    solver="liblinear"  # Stable solver for small datasets like the one we are using
)

classifier.fit(X_train, y_train)

# See how it predicts labels for our test set
y_pred = classifier.predict(X_test)

# Calculate the Accuracy
accuracy = accuracy_score(y_test, y_pred)

print("Accuracy:", accuracy)

# This function helps visualize which words/bigrams are most strongly associated with each class, based on the model's learned coefficients.
def show_most_informative_features(vectorizer, classifier, n=10):
    feature_names = vectorizer.get_feature_names_out()
    coefficients = classifier.coef_[0]
    top_pos_idx = coefficients.argsort()[-n:][::-1]
    top_neg_idx = coefficients.argsort()[:n]
    print("\nMost informative features:")
    print(f"\nToward class: {classifier.classes_[1]}")
    for i in top_pos_idx:
        print(f"  {feature_names[i]:<25} {coefficients[i]:.3f}")
    print(f"\nToward class: {classifier.classes_[0]}")
    for i in top_neg_idx:
        print(f"  {feature_names[i]:<25} {coefficients[i]:.3f}")
    print("\n")

show_most_informative_features(vectorizer, classifier, n=10)



def classify_text(text):
    classification = vectorizer.transform([text]) # Transform the text into a vector using our created vectorizer with our model trained.
    return classifier.predict(classification)[0]

examples = [
    "The service was fantastic and I loved the staff",
    "Horrible quality, complete waste of money",
    "I did not like the service.",
    "I hated it.",
    "My food was bad.",
    "My favorite place, I will definitely come back.",
]

def print_examples():
    for example in examples:
        print(f"{example!r} -> {classify_text(example)}")

print_examples()
