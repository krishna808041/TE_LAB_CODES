# ============================================================
# Text Analytics
# Assignment: Document Preprocessing + TF-IDF Representation
# ============================================================


# ----------------------------------------------------------
# POINT 1: Import Required Libraries + Download NLTK Data
# Purpose: Load all NLP libraries needed for preprocessing.
# ----------------------------------------------------------

import nltk
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('wordnet')
nltk.download('averaged_perceptron_tagger')
nltk.download('averaged_perceptron_tagger_eng')
nltk.download('stopwords')

import math
from nltk import sent_tokenize, word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer


# ----------------------------------------------------------
# POINT 2: Sample Document
# Purpose: Define the text document to be preprocessed.
# ----------------------------------------------------------

text = 'Real madrid is set to win the UCL for the season . Benzema might win Balon dor . Salah might be the runner up'


# ----------------------------------------------------------
# POINT 3: Tokenization — Sentence Tokenization
# Purpose: Split the document into individual sentences.
# ----------------------------------------------------------

tokens_sents = nltk.sent_tokenize(text)
print("Sentence Tokens:")
print(tokens_sents)


# ----------------------------------------------------------
# POINT 4: Tokenization — Word Tokenization
# Purpose: Split the document into individual words/tokens.
# ----------------------------------------------------------

tokens_words = nltk.word_tokenize(text)
print("\nWord Tokens:")
print(tokens_words)


# ----------------------------------------------------------
# POINT 5: Stop Words Removal
# Purpose: Remove common words (is, the, to, be...) that
#          carry no meaningful information for analysis.
# Note (CORRECTED): Applied on word tokens (not text.split())
#                   for consistency with the token pipeline.
# ----------------------------------------------------------

sw_nltk = stopwords.words('english')
print("\nStop Words List:")
print(sw_nltk)

filtered_tokens = [word for word in tokens_words if word.lower() not in sw_nltk]
print("\nTokens After Stop Word Removal:")
print(filtered_tokens)


# ----------------------------------------------------------
# POINT 6: Stemming (Porter Stemmer)
# Purpose: Reduce words to their root/base form by chopping
#          suffixes. Fast but may produce non-real words.
#          e.g., "running" -> "run", "studies" -> "studi"
# Note (CORRECTED): PorterStemmer() created OUTSIDE the loop
#                   (original created it inside = inefficient).
# ----------------------------------------------------------

ps = PorterStemmer()
stem = []
for word in tokens_words:
    stem_word = ps.stem(word)
    stem.append(stem_word)

print("\nStemmed Tokens:")
print(stem)


# ----------------------------------------------------------
# POINT 7: Lemmatization
# Purpose: Reduce words to their dictionary base form.
#          More accurate than stemming — always a real word.
#          e.g., "running" -> "run", "better" -> "good"
# Note (CORRECTED): Lemmatization applied on ORIGINAL word
#                   tokens (not on stemmed words). Applying
#                   lemmatization after stemming is wrong
#                   because stemmed words are often not valid
#                   dictionary words that the lemmatizer
#                   can look up.
# ----------------------------------------------------------

lemmatizer = WordNetLemmatizer()
leme = []
for word in tokens_words:
    lemmatized_word = lemmatizer.lemmatize(word)
    leme.append(lemmatized_word)

print("\nLemmatized Tokens:")
print(leme)

lemmatized_output = ' '.join(leme)
print("\nLemmatized Sentence:")
print(lemmatized_output)


# ----------------------------------------------------------
# POINT 8: POS Tagging (Part of Speech Tagging)
# Purpose: Assign grammatical tags to each word.
#          NN=Noun, VB=Verb, JJ=Adjective, DT=Determiner,
#          MD=Modal, IN=Preposition, RP=Particle, etc.
# Note: Applied on lemmatized tokens for clean tagging.
# ----------------------------------------------------------

print("\nParts of Speech Tags:")
print(nltk.pos_tag(leme))


# ============================================================
# POINT 9: TF-IDF — Term Frequency & Inverse Document Frequency
# Purpose: Numerical representation of documents that reflects
#          how important a word is to a document in a corpus.
#
#  TF  (Term Frequency)         = (count of word in doc) / (total words in doc)
#  IDF (Inverse Doc Frequency)  = log(total docs / docs containing word)
#  TF-IDF                       = TF * IDF
# ============================================================

# Define a small corpus (collection of documents)
corpus = [
    "Real madrid is set to win the UCL for the season",
    "Benzema might win Balon dor",
    "Salah might be the runner up"
]

# Tokenize and clean each document (lowercase, remove punctuation)
def preprocess(doc):
    tokens = word_tokenize(doc.lower())
    return [w for w in tokens if w.isalpha()]

tokenized_corpus = [preprocess(doc) for doc in corpus]
print("\nTokenized Corpus:")
for i, doc in enumerate(tokenized_corpus):
    print(f"  Doc {i+1}: {doc}")


# ----------------------------------------------------------
# POINT 9a: Term Frequency (TF)
# Formula: TF(word, doc) = count of word in doc / total words in doc
# ----------------------------------------------------------

def compute_tf(doc):
    tf = {}
    total_words = len(doc)
    for word in doc:
        tf[word] = tf.get(word, 0) + 1
    for word in tf:
        tf[word] = round(tf[word] / total_words, 4)
    return tf

print("\nTerm Frequency (TF):")
tf_corpus = []
for i, doc in enumerate(tokenized_corpus):
    tf = compute_tf(doc)
    tf_corpus.append(tf)
    print(f"  Doc {i+1}: {tf}")


# ----------------------------------------------------------
# POINT 9b: Inverse Document Frequency (IDF)
# Formula: IDF(word) = log(total docs / number of docs containing word)
# ----------------------------------------------------------

def compute_idf(tokenized_corpus):
    total_docs = len(tokenized_corpus)
    idf = {}
    # Collect all unique words
    all_words = set(word for doc in tokenized_corpus for word in doc)
    for word in all_words:
        doc_count = sum(1 for doc in tokenized_corpus if word in doc)
        idf[word] = round(math.log(total_docs / doc_count), 4)
    return idf

idf = compute_idf(tokenized_corpus)
print("\nInverse Document Frequency (IDF):")
print(idf)


# ----------------------------------------------------------
# POINT 9c: TF-IDF Score
# Formula: TF-IDF(word, doc) = TF(word, doc) * IDF(word)
# ----------------------------------------------------------

def compute_tfidf(tf, idf):
    tfidf = {}
    for word in tf:
        tfidf[word] = round(tf[word] * idf.get(word, 0), 4)
    return tfidf

print("\nTF-IDF Scores:")
for i, tf in enumerate(tf_corpus):
    tfidf = compute_tfidf(tf, idf)
    print(f"  Doc {i+1}: {tfidf}")


# ----------------------------------------------------------
# POINT 10: TF-IDF using Sklearn (Library Method)
# Purpose: Cross-verify manual TF-IDF using sklearn's
#          TfidfVectorizer — standard approach in practice.
# ----------------------------------------------------------

from sklearn.feature_extraction.text import TfidfVectorizer
import pandas as pd

vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(corpus)

df_tfidf = pd.DataFrame(
    tfidf_matrix.toarray(),
    columns=vectorizer.get_feature_names_out(),
    index=[f"Doc {i+1}" for i in range(len(corpus))]
)

print("\nTF-IDF Matrix (Sklearn):")
print(df_tfidf.to_string())