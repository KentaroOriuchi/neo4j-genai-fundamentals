import os
from dotenv import load_dotenv
load_dotenv()

from neo4j import GraphDatabase

# Connect to Neo4j database
driver = GraphDatabase.driver(
    os.getenv("NEO4J_URI"), 
    auth=(
        os.getenv("NEO4J_USERNAME"), 
        os.getenv("NEO4J_PASSWORD")
    )
)

from neo4j_graphrag.embeddings.openai import OpenAIEmbeddings
# Create embedder
embedder = OpenAIEmbeddings(model = "text-embedding-ada-002")

from neo4j_graphrag.retrievers import VectorRetriever
# Create retriever
retriever = VectorRetriever(
    driver,
    neo4j_database= os.getenv("NEO4J_DATABASE"),
    index_name="moviePlots",
    embedder = embedder,
    return_properties = ['title', 'plot']
)


# Search for similar items

# Parse results

# CLose the database connection
driver.close()
