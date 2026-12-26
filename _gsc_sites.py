import json,time,urllib.request,urllib.parse,io,sys
import jwt
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding="utf-8",errors="replace")
KEY=json.load(open(r"F:\projetos_novos\sites\.secrets\gcp-indexing.json"))
now=int(time.time())
j=jwt.encode({"iss":KEY["client_email"],"scope":"https://www.googleapis.com/auth/webmasters","aud":KEY["token_uri"],"iat":now,"exp":now+3600},KEY["private_key"],algorithm="RS256")
d=urllib.parse.urlencode({"grant_type":"urn:ietf:params:oauth:grant-type:jwt-bearer","assertion":j}).encode()
tok=json.loads(urllib.request.urlopen(KEY["token_uri"],data=d).read())["access_token"]
r=urllib.request.Request("https://www.googleapis.com/webmasters/v3/sites",headers={"Authorization":"Bearer "+tok})
print(urllib.request.urlopen(r).read().decode()[:900])
print("email SA:",KEY["client_email"])
