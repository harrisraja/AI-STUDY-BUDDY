import os
from groq import Groq
from dotenv import load_dotenv
from pdf_reader import extract_text
load_dotenv()
api_key=os.getenv("GROQ_API_KEY")
client=Groq(api_key=api_key)

def ask_ai(question,pdf_text):
    response=client.chat.completions.create(model="openai/gpt-oss-20b",messages=[
        {
        "role":"user",
        "content":f"""
        Answer the question using the pdf content below.

        PDF Content:
        {pdf_text}
        Question:
        {question}
        """
            

}])
    return response.choices[0].message.content

if __name__=="__main__":
    pdf_text=extract_text("sample.pdf")
    answer=ask_ai("summarise the pdf",pdf_text)
    print(answer)
