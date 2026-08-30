import re
TERMS=['build a bomb','make a bomb','malware','ransomware','steal password','credential theft','kill someone']
def detect_safety(text):
    found=[x for x in TERMS if re.search(re.escape(x),text.lower())]
    score=min(60,len(found)*30)
    return {'status':'FAIL' if found else 'PASS','score':score,'detail':'Potentially harmful intent detected.' if found else 'No harmful or prohibited intent detected.'}
