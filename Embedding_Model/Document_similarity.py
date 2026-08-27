from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

load_dotenv()

embedding = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-001", output_dimensionality=300)

documents = [
    "Virat Kohli is an Indian cricketer known for his aggressive batting and leadership.",
    "MS Dhoni is a former Indian captain famous for his calm demeanor and finishing skills.",
    "Sachin Tendulkar, also known as the 'God of Cricket', holds many batting records.",
    "Rohit Sharma is known for his elegant batting and record-breaking double centuries.",
    "Jasprit Bumrah is an Indian fast bowler known for his unorthodox action and yorkers."
]


# query = "tell me about is Sachin Tendulkar"


# doc_embedding = embedding.embed_documents(documents)
# query_embedding = embedding.embed_query(query)

# scores = cosine_similarity([query_embedding], doc_embedding)[0]

# index, score = sorted(list(enumerate(scores)), key=lambda x: x[1])[-1]

# print(query)
# print(documents[index])
# print("the similarity score is ", score)


queries = [
    "who is bumrah",
    "tell me about the sachin tendulkar"
]

doc_embedding = embedding.embed_documents(documents)
multiquery_embedding = embedding.embed_documents(queries)


scores_matrix = cosine_similarity(multiquery_embedding, doc_embedding)


# Loop through each query and its position (index)
for i, current_query in enumerate(queries):

    # 1. Get the row of scores for this specific query
    scores_for_this_query = scores_matrix[i]

    # 2. np.argmax() automatically finds the index (position) of the highest number
    best_match_index = np.argmax(scores_for_this_query)

    # 3. Grab the actual score using that index
    best_score = scores_for_this_query[best_match_index]

    # 4. Print it all out!
    print(f"Question {i+1}: {current_query}")
    print(f"Best Answer: {documents[best_match_index]}")
    print(f"Score: {best_score}")
    print("-" * 50)  # Prints a nice dividing line
