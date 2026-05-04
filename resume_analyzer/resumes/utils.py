import PyPDF2
import docx
def extract_text_from_pdf(file):
    text = ""
    reader = PyPDF2.PdfReader(file)
    for page in reader.pages:
        text += page.extract_text() or ""
    return text
    
def extract_text_from_docx(file):
    doc = docx.Document(file)
    text = ""
    for para in doc.paragraphs:
        text += para.text + "\n"
    return text

def extract_text(file):
    filename = file.name.lower()

    if filename.endswith('.pdf'):
        return extract_text_from_pdf(file)
    
    elif filename.endswith('.docx'):
        return extract_text_from_docx(file)
    return ""