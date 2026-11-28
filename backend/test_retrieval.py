
from retrieval import retrieve_article

question = "My VPN keeps disconnecting on my Mac"

results = retrieve_article(question)

print("\nEmployee question:", question)
print("\nRetrieved articles:")

for article in results:
    print("\nArticle ID:", article["id"])
    print("Title:", article["title"])
    print("Similarity:", article["similarity_score"])
    print("Content:", article["content"])
