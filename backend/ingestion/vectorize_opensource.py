"""
Vectorize scraped content and store in vector database - Open Source Version
Uses HuggingFace embeddings instead of OpenAI
"""
import json
import os
import logging
from typing import List, Dict
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class VectorDBBuilder:
    """Build vector database from scraped content using open source embeddings"""
    
    def __init__(self):
        """Initialize vector DB builder with HuggingFace embeddings"""
        logger.info("Initializing HuggingFace embeddings (this may take a moment)...")
        
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2",
            model_kwargs={'device': 'cpu'}
        )
        
        logger.info("Embeddings loaded successfully!")
        
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len,
            separators=["\n\n", "\n", ". ", " ", ""]
        )
    
    def load_scraped_data(self, json_path: str) -> List[Dict]:
        """Load scraped data from JSON file"""
        with open(json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        logger.info(f"Loaded {len(data)} pages from {json_path}")
        return data
    
    def create_documents(self, scraped_data: List[Dict]) -> List[Document]:
        """Create LangChain documents from scraped data"""
        documents = []
        
        for page in scraped_data:
            doc = Document(
                page_content=page.get('content', ''),
                metadata={
                    'source': page.get('url', 'unknown'),
                    'title': page.get('title', 'No Title'),
                    'crawled_at': page.get('crawled_at', '')
                }
            )
            documents.append(doc)
        
        logger.info(f"Created {len(documents)} documents")
        return documents
    
    def split_documents(self, documents: List[Document]) -> List[Document]:
        """Split documents into chunks"""
        chunks = self.text_splitter.split_documents(documents)
        logger.info(f"Split into {len(chunks)} chunks")
        return chunks
    
    def build_faiss_index(self, chunks: List[Document], output_path: str):
        """Build FAISS vector index"""
        logger.info("Building FAISS index (this may take a few minutes)...")
        
        # Create vector store
        vector_store = FAISS.from_documents(chunks, self.embeddings)
        
        # Save to disk
        os.makedirs(output_path, exist_ok=True)
        vector_store.save_local(output_path)
        
        logger.info(f"FAISS index saved to {output_path}")
        
        return vector_store
    
    def test_search(self, vector_store, query: str = "How do I apply for a port permit?"):
        """Test vector search"""
        logger.info(f"\nTesting search with query: '{query}'")
        
        results = vector_store.similarity_search_with_score(query, k=3)
        
        for i, (doc, score) in enumerate(results, 1):
            logger.info(f"\n--- Result {i} (Score: {score:.4f}) ---")
            logger.info(f"Source: {doc.metadata.get('source', 'unknown')}")
            logger.info(f"Title: {doc.metadata.get('title', 'No Title')}")
            logger.info(f"Content: {doc.page_content[:200]}...")


def main():
    """Main function to build vector database"""
    try:
        # Paths
        scraped_data_path = "./data/scraped_data.json"
        faiss_index_path = "./data/faiss_index"
        
        # Check if scraped data exists
        if not os.path.exists(scraped_data_path):
            logger.error(f"Scraped data not found at {scraped_data_path}")
            logger.info("Please run crawler.py first to generate scraped data")
            return
        
        # Initialize builder
        logger.info("=" * 60)
        logger.info("NPA Chatbot - Vector Database Builder (Open Source)")
        logger.info("=" * 60)
        
        builder = VectorDBBuilder()
        
        # Load data
        scraped_data = builder.load_scraped_data(scraped_data_path)
        
        # Create documents
        documents = builder.create_documents(scraped_data)
        
        # Split into chunks
        chunks = builder.split_documents(documents)
        
        # Build FAISS index
        vector_store = builder.build_faiss_index(chunks, faiss_index_path)
        
        # Test search
        builder.test_search(vector_store)
        
        logger.info("\n" + "=" * 60)
        logger.info("✅ Vector database built successfully!")
        logger.info("=" * 60)
        logger.info(f"📁 Index location: {faiss_index_path}")
        logger.info(f"📊 Total chunks: {len(chunks)}")
        logger.info(f"🤖 Using: HuggingFace embeddings (all-MiniLM-L6-v2)")
        logger.info(f"💾 Storage: FAISS (local)")
        logger.info("=" * 60)
        
    except Exception as e:
        logger.error(f"Error building vector database: {str(e)}", exc_info=True)


if __name__ == "__main__":
    main()
