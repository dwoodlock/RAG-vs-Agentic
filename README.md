
# RAG vs Agent GitHub Project

A Python project that demonstrates two different approaches to building question-answering systems for board game rules: **Retrieval-Augmented Generation (RAG)** and **Agentic AI**. Both approaches process PDF documents (board game rules) and allow users to query them using natural language, but use fundamentally different methodologies.

## 🚀 Features

### RAG Approach
- **Document Processing**: Automatically processes PDF files from the `data/` directory
- **Vector Database**: Uses ChromaDB for efficient similarity search
- **RAG Pipeline**: Combines document retrieval with OpenAI's GPT models for accurate answers
- **Incremental Updates**: Smart document management that only adds new content

### Agentic Approach
- **Tool-Based AI**: Uses function calling to search and retrieve relevant information
- **Dynamic Tool Selection**: AI decides which tools to use based on the query
- **Structured Responses**: Returns formatted JSON responses with citations
- **No Pre-built Database**: Searches documents on-demand using AI tools

### Common Features
- **CLI Interface**: Easy-to-use command-line interface for queries
- **Multiple Board Games**: Supports Monopoly, Ticket to Ride, Chutes and Ladders, and Codenames

## 📋 Prerequisites

- Python 3.11+ or Docker
- OpenAI API key

## 🛠️ Installation

### Option 1: Local Python Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd RAG-vs-Agent-github
   ```

2. **Create a virtual environment**
   ```bash
   python3.11 -m venv venv
   ```

3. **Activate the virtual environment**
   ```bash
   # For macOS/Linux
   source venv/bin/activate
   
   # For Windows
   venv\Scripts\activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Set up environment variables**
   Set your OpenAI API key as an environment variable:
   ```bash
   export OPENAI_API_KEY=your_openai_api_key_here
   ```

### Option 2: Docker Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd RAG-vs-Agent-github
   ```

2. **Build the Docker image**
   ```bash
   docker build -t rag-vs-agent .
   ```

3. **Set up environment variables**
   Set your OpenAI API key as an environment variable:
   ```bash
   export OPENAI_API_KEY=your_openai_api_key_here
   ```

4. **Start the container**
   ```bash
   docker run -d -v $(pwd):/usr/src/app -e OPENAI_API_KEY=$OPENAI_API_KEY --name rag-agent-container rag-vs-agent tail -f /dev/null
   ```

5. **Access the container**
   ```bash
   docker exec -it rag-agent-container bash
   ```

6. **When finished, stop the container**
   ```bash
   docker stop rag-agent-container
   docker rm rag-agent-container
   ```

## 📚 Usage

This project offers two different approaches to answer questions about board games. Choose the method that best fits your needs:

### Approach 1: RAG (Retrieval-Augmented Generation)

The RAG approach pre-processes documents into a vector database for fast retrieval.

#### 1. Populate the Database

First, process your PDF documents and create the vector database:

**Local Python:**
```bash
# Reset and populate the database (removes existing data)
cd RAG-Version
python populate_database.py --reset

# Or update the database with new documents (keeps existing data)
cd RAG-Version
python populate_database.py
```

**Docker (inside container):**
```bash
# Reset and populate the database (removes existing data)
cd RAG-Version
python populate_database.py --reset

# Or update the database with new documents (keeps existing data)
cd RAG-Version
python populate_database.py
```

#### 2. Query the RAG System

Ask questions about your documents:

**Local Python:**
```bash
cd RAG-Version
python rag_query.py "How do you get a hotel in monopoly?"
python rag_query.py "What are the winning conditions in Ticket to Ride?"
python rag_query.py "How many players can play Chutes and Ladders?"
```

**Docker (inside container):**
```bash
cd RAG-Version
python rag_query.py "How do you get a hotel in monopoly?"
python rag_query.py "What are the winning conditions in Ticket to Ride?"
python rag_query.py "How many players can play Chutes and Ladders?"
```

### Approach 2: Agentic AI

The Agentic approach uses AI tools to search and retrieve information on-demand without pre-building a database.

#### Query the Agentic System

Simply ask questions directly - no database setup required:

**Local Python:**
```bash
cd agentic-version1
python agentic_query.py "How do you get a hotel in monopoly?"
python agentic_query.py "What are the winning conditions in Ticket to Ride?"
python agentic_query.py "How many players can play Chutes and Ladders?"
```

**Docker (inside container):**
```bash
cd agentic-version1
python agentic_query.py "How do you get a hotel in monopoly?"
python agentic_query.py "What are the winning conditions in Ticket to Ride?"
python agentic_query.py "How many players can play Chutes and Ladders?"
```

## 📁 Project Structure

```
RAG-vs-Agent-github/
├── data/                    # PDF documents to process
│   ├── Chutes_and_Ladders_2004.pdf
│   ├── codenames - rules.pdf
│   ├── monopoly.pdf
│   └── ticket_to_ride.pdf
├── RAG-Version/             # RAG approach implementation
│   ├── chroma/              # ChromaDB vector database
│   ├── populate_database.py # Script to process PDFs and create database
│   ├── rag_query.py        # Script to query the RAG system
│   └── get_embedding_function.py # Embedding function configuration
├── agentic-version1/        # Agentic approach implementation
│   ├── agentic_query.py    # Script to query using AI tools
│   ├── tools.py            # Tool definitions for AI function calling
│   └── system_prompt.txt   # System prompt for AI behavior
├── requirements.txt        # Python dependencies
├── requirements.in         # Source requirements file
└── README.md              # This file
```

## 🔧 Configuration

### RAG Approach Settings
- **Chunk Size**: 800 characters
- **Chunk Overlap**: 80 characters
- **Embedding Model**: OpenAI text-embedding-ada-002
- **LLM Model**: GPT-4o-mini
- **Vector Database**: ChromaDB
- **Similarity Search**: Top 5 most relevant chunks
- **Persistence**: Local SQLite database

### Agentic Approach Settings
- **LLM Model**: GPT-4o-mini
- **Tool Selection**: AI-driven based on query context
- **Response Format**: Structured JSON with citations
- **Document Processing**: On-demand PDF parsing

## 🎯 Example Queries

Try these example queries to test both approaches:

### RAG Approach Examples

**Local Python:**
```bash
# Monopoly questions
cd RAG-Version
python rag_query.py "What happens when you land on Free Parking?"
python rag_query.py "How much does a house cost in Monopoly?"

# Ticket to Ride questions  
cd RAG-Version
python rag_query.py "How many train cards can you hold?"
python rag_query.py "What are the different types of routes?"

# General game questions
cd RAG-Version
python rag_query.py "Which games are for 2-4 players?"
python rag_query.py "What is the recommended age for these games?"
```

**Docker (inside container):**
```bash
# Monopoly questions
cd RAG-Version
python rag_query.py "What happens when you land on Free Parking?"
python rag_query.py "How much does a house cost in Monopoly?"

# Ticket to Ride questions  
cd RAG-Version
python rag_query.py "How many train cards can you hold?"
python rag_query.py "What are the different types of routes?"

# General game questions
cd RAG-Version
python rag_query.py "Which games are for 2-4 players?"
python rag_query.py "What is the recommended age for these games?"
```

### Agentic Approach Examples

**Local Python:**
```bash
# Monopoly questions
cd agentic-version1
python agentic_query.py "What happens when you land on Free Parking?"
python agentic_query.py "How much does a house cost in Monopoly?"

# Ticket to Ride questions  
cd agentic-version1
python agentic_query.py "How many train cards can you hold?"
python agentic_query.py "What are the different types of routes?"

# General game questions
cd agentic-version1
python agentic_query.py "Which games are for 2-4 players?"
python agentic_query.py "What is the recommended age for these games?"
```

**Docker (inside container):**
```bash
# Monopoly questions
cd agentic-version1
python agentic_query.py "What happens when you land on Free Parking?"
python agentic_query.py "How much does a house cost in Monopoly?"

# Ticket to Ride questions  
cd agentic-version1
python agentic_query.py "How many train cards can you hold?"
python agentic_query.py "What are the different types of routes?"

# General game questions
cd agentic-version1
python agentic_query.py "Which games are for 2-4 players?"
python agentic_query.py "What is the recommended age for these games?"
```

## 🛠️ Development

### Adding New Documents
1. Place PDF files in the `data/` directory
2. **For RAG approach**: Run `cd RAG-Version` then `python populate_database.py` to update the database
3. **For Agentic approach**: No additional setup needed - documents are processed on-demand

### Modifying the RAG Pipeline
- **Chunking**: Edit `RAG-Version/populate_database.py` to modify text splitting parameters
- **Embeddings**: Update `RAG-Version/get_embedding_function.py` to change embedding models
- **LLM**: Modify `RAG-Version/rag_query.py` to use different language models

### Modifying the Agentic Pipeline
- **Tools**: Edit `agentic-version1/tools.py` to add or modify AI tools
- **System Prompt**: Update `agentic-version1/system_prompt.txt` to change AI behavior
- **LLM**: Modify `agentic-version1/agentic_query.py` to use different language models

## 📦 Dependencies

### Core Libraries
- **LangChain**: Framework for building LLM applications (RAG approach)
- **ChromaDB**: Vector database for similarity search (RAG approach)
- **OpenAI**: Language models and embeddings (both approaches)
- **PyPDF**: PDF document processing (both approaches)

### Key Features
#### RAG Approach
- Automatic document chunking and indexing
- Semantic similarity search
- Context-aware question answering
- Incremental database updates

#### Agentic Approach
- Dynamic tool selection and execution
- On-demand document processing
- Structured JSON responses with citations
- No pre-processing required

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test with sample queries
5. Submit a pull request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🆘 Troubleshooting

### Common Issues

**"No module named 'langchain'"**
- Make sure your virtual environment is activated
- Run `pip install -r requirements.txt`

**"OpenAI API key not found"**
- Create a `.env` file with your OpenAI API key
- Ensure the `.env` file is in the project root

**"No documents found"**
- Check that PDF files are in the `data/` directory
- Run `python populate_database.py --reset` to rebuild the database

**Empty or poor responses**
- Try rephrasing your question
- Check that the relevant documents are in the database
- Verify your OpenAI API key has sufficient credits
