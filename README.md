\# Day 04 — AI Research Assistant with Persistent Memory



\## Overview



An AI-powered research assistant built with Python, Ollama, Qwen3, and SQLite. The application maintains persistent conversational history, allowing it to retrieve previous interactions and use them as context when answering new questions.



\## Features



\- \*\*Local AI inference:\*\* Uses the Qwen3 4B Instruct model through Ollama.

\- \*\*Persistent memory:\*\* Stores conversations in an SQLite database.

\- \*\*Conversation retrieval:\*\* Retrieves the five most recent interactions.

\- \*\*Context-aware responses:\*\* Supplies previous conversations to the language model.

\- \*\*Interactive CLI:\*\* Supports continuous conversations.

\- \*\*Memory management:\*\* View recent history and clear stored conversations with confirmation.

\- \*\*Privacy-conscious design:\*\* Conversation database and virtual environment are excluded from Git.



\## Technology Stack



| Technology | Purpose |

|---|---|

| Python | Application development |

| Ollama | Local language model runtime |

| Qwen3 4B Instruct | AI response generation |

| SQLite | Persistent conversation storage |

| SQL | Conversation retrieval and management |



\## Project Structure



```text

day04-ai-research-assistant/

├── assistant.py

├── main.py

├── memory.py

├── .gitignore

└── README.md

```



\## Installation



1\. Install Python 3.13 or a compatible Python version.

2\. Install \[Ollama](https://ollama.com/).

3\. Download the model:



```powershell

ollama pull qwen3:4b-instruct

```



4\. Clone this repository:



```powershell

git clone https://github.com/cybertraining07/Day04-AI-Research-Assistant.git

cd Day04-AI-Research-Assistant

```



5\. Create and activate a virtual environment:



```powershell

python -m venv ai-env

.\\ai-env\\Scripts\\Activate.ps1

```



6\. Install the dependency:



```powershell

pip install ollama

```



\## Run the Application



Make sure Ollama is running, then execute:



```powershell

python main.py

```



\## Available Commands



| Command | Description |

|---|---|

| `history` | Display recent conversations |

| `clear` | Clear conversation history after confirmation |

| `exit` | Close the application |



\## Example



```text

You: My favorite programming language is Python. Please remember that.



Assistant: Got it! Python is my favorite programming language...



You: exit



You: What is my favorite programming language?



Assistant: Your favorite programming language is Python!

```



The second interaction demonstrates retrieval of information saved during a previous application session.



\## Current Limitations



\- Memory retrieval is based on recent conversation history, not semantic search.

\- The assistant does not yet extract and manage independent long-term user facts.

\- The language model runs locally and requires sufficient system resources.



\## Learning Objectives



This project demonstrates practical experience with:



\- Local LLM integration

\- Python application architecture

\- SQLite database design

\- Persistent conversation storage

\- Context injection into language models

\- Interactive AI applications



\## Developer



GitHub: \[cybertraining07](https://github.com/cybertraining07)



Part of my 30-Day AI Agent Developer training portfolio.



