
# RAG vs Agent GitHub Project

A Python-based Retrieval-Augmented Generation (RAG) system that demonstrates how to build a question-answering system using LangChain, ChromaDB, and OpenAI. This project processes PDF documents (board game rules) and allows users to query them using natural language.

## 🚀 Features

- **Document Processing**: Automatically processes PDF files from the `data/` directory
- **Vector Database**: Uses ChromaDB for efficient similarity search
- **RAG Pipeline**: Combines document retrieval with OpenAI's GPT models for accurate answers
- **Incremental Updates**: Smart document management that only adds new content
- **CLI Interface**: Easy-to-use command-line interface for queries

## 📋 Prerequisites

- Python 3.11+
- OpenAI API key
- PDF documents in the `data/` directory

## 🛠️ Installation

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
   Create a `.env` file in the project root:
   ```bash
   OPENAI_API_KEY=your_openai_api_key_here
   ```

## 📚 Usage

### 1. Populate the Database

First, you need to process your PDF documents and create the vector database:

```bash
# Reset and populate the database (removes existing data)
python populate_database.py --reset

# Or update the database with new documents (keeps existing data)
python populate_database.py
```

### 2. Query the System

Ask questions about your documents:

```bash
python query_data.py "How do you get a hotel in monopoly?"
python query_data.py "What are the winning conditions in Ticket to Ride?"
python query_data.py "How many players can play Chutes and Ladders?"
```

## 📁 Project Structure

```
RAG-vs-Agent-github/
├── data/                    # PDF documents to process
│   ├── Chutes_and_Ladders_2004.pdf
│   ├── codenames - rules.pdf
│   ├── monopoly.pdf
│   └── ticket_to_ride.pdf
├── chroma/                  # ChromaDB vector database (auto-generated)
├── populate_database.py     # Script to process PDFs and create database
├── query_data.py           # Script to query the RAG system
├── get_embedding_function.py # Embedding function configuration
├── requirements.txt        # Python dependencies
├── requirements.in         # Source requirements file
└── README.md              # This file
```

## 🔧 Configuration

### Document Processing
- **Chunk Size**: 800 characters
- **Chunk Overlap**: 80 characters
- **Embedding Model**: OpenAI text-embedding-ada-002
- **LLM Model**: GPT-4o-mini

### Database Settings
- **Vector Database**: ChromaDB
- **Similarity Search**: Top 5 most relevant chunks
- **Persistence**: Local SQLite database

## 🎯 Example Queries

Try these example queries to test the system:

```bash
# Monopoly questions
python query_data.py "What happens when you land on Free Parking?"
python query_data.py "How much does a house cost in Monopoly?"

# Ticket to Ride questions  
python query_data.py "How many train cards can you hold?"
python query_data.py "What are the different types of routes?"

# General game questions
python query_data.py "Which games are for 2-4 players?"
python query_data.py "What is the recommended age for these games?"
```

## 🛠️ Development

### Adding New Documents
1. Place PDF files in the `data/` directory
2. Run `python populate_database.py` to update the database
3. The system will automatically detect and process new documents

### Modifying the RAG Pipeline
- **Chunking**: Edit `populate_database.py` to modify text splitting parameters
- **Embeddings**: Update `get_embedding_function.py` to change embedding models
- **LLM**: Modify `query_data.py` to use different language models

## 📦 Dependencies

### Core Libraries
- **LangChain**: Framework for building LLM applications
- **ChromaDB**: Vector database for similarity search
- **OpenAI**: Language models and embeddings
- **PyPDF**: PDF document processing

### Key Features
- Automatic document chunking and indexing
- Semantic similarity search
- Context-aware question answering
- Incremental database updates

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
