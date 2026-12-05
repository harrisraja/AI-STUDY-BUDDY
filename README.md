# AI STUDY BUDDY

An AI-powered study assistant that allows students to upload PDF documents and interact with their study materials through an interactive chat interface.
<img width="2526" height="1119" alt="image" src="https://github.com/user-attachments/assets/ae665bbb-e6f8-4884-bb55-877c114ab104" />

## Try it
[🚀 Try AI Study Buddy](https://huggingface.co/spaces/legentraja/AI-STUDY-BUDDY)

## Features

## ✨ Features

- **Upload any PDF**: notes, textbooks, research papers, or assignments
- **Chat with your document**: ask questions in plain language and get answers based on the PDF's content
- **Fast AI responses**: powered by Groq's LLM API
- **Accurate text extraction**: PDF content is read with PyMuPDF
- **Simple web interface**: built with Gradio, with no setup beyond running one command
- **Private API key handling**: keys are stored in a `.env` file and never pushed to GitHub

## 🛠️ Tech Stack

| Part | Tool |
|------|------|
| Language | Python |
| UI | Gradio |
| LLM | Groq API |
| PDF parsing | PyMuPDF |
| Config | python-dotenv |

## 📖 How it works

1. Upload a PDF
2. The app extracts its text
3. Your question and the PDF content are sent to the LLM
4. The answer appears in the chat

## Built with

- **Python:** Used for backend development.
- **Groq:** Provides AI-powered responses.
- **PyMuPDF:** Extracts text from PDF documents.
- **Gradio:** Provides the user interface.





