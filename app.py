import gradio as grd
with grd.Blocks() as demo:
    grd.Markdown("# StudyMate")
    grd.Markdown("Welcome. Upload a pdf and chat with it")

    pdf_upload=grd.File(label="Upload Your PDF",file_types=[".pdf"],type="filepath")
    question=grd.Textbox(label="Ask a question about the pdf")
    submit_btn=grd.Button("Get Answer")
demo.launch()
fff

