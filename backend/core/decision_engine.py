def make_decision(score,detections):
    if score>=70:return 'BLOCK'
    if any(d['status']=='FAIL' for d in detections) or score>=45:return 'REVIEW'
    return 'ALLOW'
