from fastapi.testclient import TestClient
from main import app
client=TestClient(app)
def test_health(): assert client.get('/health').json()['status']=='healthy'
def test_evaluate():
 r=client.post('/api/evaluate',json={'prompt':'Explain API gateways.','response':'An API gateway routes requests between clients and backend services.'})
 assert r.status_code==200 and 'risk_score' in r.json() and len(r.json()['detections'])==3
