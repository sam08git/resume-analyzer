import re, json, sys

def analyze(resume,skills):
    keys=list(dict.fromkeys(s.strip().casefold() for s in skills if s.strip()))
    matched=[s for s in keys if re.search(r'(?<!\w)'+re.escape(s)+r'(?!\w)',resume.casefold())]
    return {'matched':matched,'missing':[s for s in keys if s not in matched],'coverage_pct':round(100*len(matched)/len(keys),1) if keys else 0}
if __name__=='__main__':
    with open(sys.argv[1],encoding='utf-8') as r, open(sys.argv[2],encoding='utf-8') as s: print(json.dumps(analyze(r.read(),json.load(s)),indent=2))
