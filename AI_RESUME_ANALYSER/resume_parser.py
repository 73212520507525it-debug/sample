
# AI RESUME ANALYZER
# Resume PDF Text Extraction

from pypdf import PdfReader


def extract_resume_text(uploaded_file):

    try:
        pdf = PdfReader(uploaded_file)

        resume_text = ""

        for page in pdf.pages:
            text = page.extract_text()

            if text:
                resume_text += text + "\n"

        if not resume_text.strip():
            return "ERROR: No readable text found in PDF."

        return resume_text

    except Exception as e:
        return f"ERROR: Unable to read PDF: {str(e)}"
