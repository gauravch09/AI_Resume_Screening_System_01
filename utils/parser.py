import pdfplumber
from docx import Document


class ResumeParser:

    @staticmethod
    def extract_pdf(file_path):

        text = ""

        with pdfplumber.open(file_path) as pdf:

            for page in pdf.pages:

                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

        return text

    @staticmethod
    def extract_docx(file_path):

        doc = Document(file_path)

        text = ""

        for para in doc.paragraphs:

            text += para.text + "\n"

        return text