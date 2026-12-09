# Categorizing Text with a Large Language Model (LLM) (Transformers)
# This example uses a pre-trained Large Language Model (LLM) from Hugging Face to do sentiment classification.

from transformers import pipeline
# This is a high-level interface to LLMs

from sklearn.metrics import accuracy_score
# We will use this to compare LLM predictions to our labels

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

# Create a sentiment-analysis pipeline.
# This downloads and loads a pre-trained sentiment model.
sentiment_model = pipeline(model="cardiffnlp/twitter-roberta-base-sentiment", task="text-classification")

# Feel free to use or look for models that might better meet your needs at https://huggingface.co/models/
# We used a sentiment one here but for your assignment maybe a different one will make sense
# For classifying email I may suggest perhaps:
# classifier = pipeline("zero-shot-classification",
# model="facebook/bart-large-mnli")

# Helper function to map the LLM's output to our label format
label_map = {
    "label_0": "negative",
    "label_1": "neutral",
    "label_2": "positive"
}

def classify_with_llm(text):
    result = sentiment_model(text)[0]
    raw_label = result["label"].lower()
    score = result["score"]

    mapped_label = label_map.get(raw_label, raw_label)

    return mapped_label, score

# Evaluate the LLM on our tiny dataset
texts = [text for (text, label) in documents]
true_labels = [label for (text, label) in documents]

predicted_labels = []
scores = []

for text in texts:
    pred_label, pred_score = classify_with_llm(text)
    predicted_labels.append(pred_label)
    scores.append(pred_score)

# Compute accuracy of the LLM on our labeled examples
accuracy = accuracy_score(true_labels, predicted_labels)

# Show each document, true label, predicted label, and confidence
print("Detailed LLM predictions on training examples:")
for (text, true_label), pred_label, score in zip(documents, predicted_labels, scores):
    print(f"{text!r}")
    print(f"  true: {true_label}, predicted: {pred_label}, confidence: {score:.3f}")
    print()

# Now, test the LLM on the same examples we used before
examples = [
    "The service was fantastic and I loved the staff",
    "Horrible quality, complete waste of money",
    "I did not like the service.",
    "I hated it.",
    "My food was bad.",
    "My favorite place, I will definitely come back.",
    "Not good, not bad.",
    "Today it is 35 degrees outside."
]

print("LLM predictions examples:")
def print_examples():
    for example in examples:
        prediction_label, prediction_score = classify_with_llm(example)
        print(f"{example!r} -> {prediction_label} (confidence: {prediction_score:.3f})")

print_examples()