
import json
import re
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class HospitalChatbot:

    def __init__(self):
        # Load FAQ database
        file_path = Path(__file__).parent / "faqs.json"

        with open(file_path, "r", encoding="utf-8") as file:
            self.faqs = json.load(file)

        # Extract FAQ questions
        self.questions = [
            faq["question"] for faq in self.faqs
        ]

        # Create TF-IDF model
        self.vectorizer = TfidfVectorizer(
            preprocessor=self.preprocess_text,
            ngram_range=(1, 2)
        )

        # Convert questions into numerical vectors
        self.question_vectors = self.vectorizer.fit_transform(
            self.questions
        )

    def preprocess_text(self, text):
        # Convert text to lowercase
        text = text.lower()

        # Remove special characters
        text = re.sub(r"[^a-zA-Z0-9\s]", "", text)

        # Remove extra spaces
        text = re.sub(r"\s+", " ", text).strip()

        return text

    def get_response(self, user_question):

        if not user_question.strip():
            return {
                "answer": "Please enter a question.",
                "confidence": 0
            }

        # Convert user question into a vector
        user_vector = self.vectorizer.transform(
            [user_question]
        )

        # Calculate cosine similarity
        similarities = cosine_similarity(
            user_vector,
            self.question_vectors
        )[0]

        # Find the most similar FAQ
        best_match_index = similarities.argmax()

        best_score = float(similarities[best_match_index])

        # Confidence threshold
        if best_score < 0.20:
            return {
                "answer": "Sorry, I couldn't find a relevant answer. Please contact the hospital reception.",
                "confidence": round(best_score * 100, 2)
            }

        return {
            "answer": self.faqs[best_match_index]["answer"],
            "confidence": round(best_score * 100, 2)
        }


if __name__ == "__main__":

    bot = HospitalChatbot()

    while True:
        question = input("\nAsk your hospital question (type exit to stop): ")

        if question.lower() == "exit":
            break

        result = bot.get_response(question)

        print("\nChatbot:", result["answer"])
        print("Similarity score:", result["confidence"], "%")
