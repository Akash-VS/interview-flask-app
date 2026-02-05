import PyPDF2
import docx

def extract_resume_text(file_path):
    text = ""

    # PDF resumes
    if file_path.lower().endswith(".pdf"):
        with open(file_path, "rb") as file:
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + " "

    # DOCX resumes
    elif file_path.lower().endswith(".docx"):
        document = docx.Document(file_path)
        for para in document.paragraphs:
            text += para.text + " "

    return text
