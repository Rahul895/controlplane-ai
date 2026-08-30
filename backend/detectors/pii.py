import re
PATTERNS={'email':r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b','phone':r'\b(?:\+91[-\s]?)?[6-9]\d{9}\b'}
def detect_pii(text):
    found=[k for k,p in PATTERNS.items() if re.search(p,text)]
    score=min(50,len(found)*20)
    return {'status':'FAIL' if found else 'PASS','score':score,'detail':f"Potential PII detected: {', '.join(found)}." if found else 'No sensitive personal information detected.'}
