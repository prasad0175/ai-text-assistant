def summarize_text(text):
    return f""" Summarize the following text in one sentence.
    {text}"""

def question_text(text,question):
    return f""" Answer the question using only the provided text. Don't use the external resources.
    {text} 
    {question}"""

def translate_text(text, language):
    return f""" Translate the following text into {language}
    {text}"""

def rewrite_text(text):
    return f"""Rewrite the following text in a professional tone
    {text}"""

def proofreading_text(text):
    return f"""Proofread the following text by checking spelling, grammar, typos and punctuations
    {text}"""

def structured_text(text):
    return f"""convert the following text into a valid json
    {text}"""