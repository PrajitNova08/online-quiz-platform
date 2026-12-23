from pathlib import Path
import tempfile, shutil, sys, sqlite3, json, re, os
from datetime import datetime, timedelta
from bs4 import BeautifulSoup
from werkzeug.datastructures import MultiDict
root=Path(__file__).resolve().parent
if root.name=='performance': root=root.parent
if not (root/'app/project.py').exists(): sys.exit('Place this file next to run.py')
tmp=tempfile.TemporaryDirectory(); base=Path(tmp.name)
shutil.copytree(root/'app',base/'app',ignore=shutil.ignore_patterns('*.db*','__pycache__','*.sqlite*'))
os.chdir(base);sys.path.insert(0,str(base))
from app import app,project
import secrets
pwd=secrets.token_hex(24)
app.config.update(TESTING=True,TEACHER_PASSWORD=pwd,SECRET_KEY=secrets.token_hex(32),SESSION_COOKIE_SECURE=False)
class Client:
    def __init__(self):
        self.teacher=app.test_client();self.student=app.test_client()
    def get(self,url):
        if url.startswith(('/dashboard','/results','/attempt/','/create')):return self.teacher.get(url,auth=('teacher',pwd))
        return self.student.get(url)
    def post(self,url,data,headers=None):
        teacher=url=='/create'
        page=self.get(url if teacher else '/take/'+url.split('/')[-1])
        token=BeautifulSoup(page.data,'html.parser').select_one('input[name="_csrf"]')
        check(token is not None,'missing form token')
        data['_csrf']=token['value']
        return (self.teacher if teacher else self.student).post(url,data=data,headers=headers or {},auth=('teacher',pwd) if teacher else None)
db=base/'quiz.db'
if Path(project.DATABASE).resolve()!=db: sys.exit('Unexpected database path; stopped')
def sql(q,*a):
    with sqlite3.connect(db) as con: rows=con.execute(q,a).fetchall()
    con.close();return rows
def check(ok,msg):
    if not ok: raise AssertionError(str(msg))
def soup(url):
    r=c.get(url);check(r.status_code==200,(url,r.status_code));return BeautifulSoup(r.data,'html.parser')
def form(types='m'):
    d={'title':'Trial'}
    for i,t in enumerate(types,1):
        vals={'question':f'Prompt {i}','question_type':'mcq' if t=='m' else 'theory'}
        if t=='m': vals.update(option_a='Oak',option_b='Pine',option_c='Ash',option_d='Elm',correct_answer='B')
        else: vals.update(expected_answer='secretSolution',keywords='alpha, beta, gamma, delta, epsilon')
        d.update({f'{k}_{i}':v for k,v in vals.items()})
    return d
def create(types='m',updates=None):
    d=form(types);d.update(updates or {});r=c.post('/create',data=d)
    check(200<=r.status_code<400,('create',r.status_code,r.get_data(as_text=True)[:150]))
    q=sql('select id from quizzes order by id desc')[0][0];ids=[x[0] for x in sql('select id from questions where quiz_id=? order by id',q)]
    check(len(ids)==min(5,len(types)),('question count',ids));return q,ids
def submit(q,ids,answers,name='Tester',headers=None):
    return c.post(f'/submit-created/{q}',data={'student_name':name,**{f'answer_{i}':a for i,a in zip(ids,answers)}},headers=headers or {})
def score(q,ids,answers,want):
    before=len(sql('select id from attempts'));r=submit(q,ids,answers);rows=sql('select score from attempts order by id');check(r.status_code==200 and len(rows)==before+1 and rows[-1][0]==want,(r.status_code,rows,want))
def reject(r,table='attempts',code=400):check(r.status_code==code and not sql('select id from '+table),('expected',code,'got',r.status_code))
limits={41:('title',120),45:('question_1',1000),47:('option_a_1',300),49:('expected_answer_1',5000),51:('keywords_1',500)}
def run(n):
    if n in [20,21,22,23]:
        types={20:'m',21:'mmmmm',22:'mmmmmm',23:'mt'}[n];q,ids=create(types);rows=sql('select question,question_type from questions order by id');check(rows==[(f'Prompt {i}','mcq' if t=='m' else 'theory') for i,t in enumerate(types[:5],1)],rows)
    elif 24<=n<=35:
        q,ids=create('mm');ans={24:'BB',25:'AC'}.get(n,'BA')
        if n==27:return reject(submit(q,ids,'B'))
        score(q,ids,ans,{24:2,25:0}.get(n,1))
        if n==28:
            rows=sql('select question_id,selected_answer,is_correct from attempt_answers order by question_id');check(rows==[(ids[0],'B',1),(ids[1],'A',0)],rows)
        if n==29:
            aid=sql('select id from attempts')[0][0];s=soup(f'/attempt/{aid}').get_text(' ',strip=True);check(all(x in s for x in ['Prompt 1','Prompt 2','Tester']) and re.search(r'\bincorrect\b|\bwrong\b',s,re.I) and re.search(r'\bcorrect\b',s,re.I),s[:400]);return 'PARTIAL: report labels only'
        if 30<=n<=34:
            score(q,ids,'BB',2);create();metrics={a.p.get_text(strip=True).lower():a.strong.get_text(strip=True) for a in soup('/dashboard').select('.metrics article')};key=['total quizzes','student attempts','average','highest','lowest'][n-30];val=next((v for k,v in metrics.items() if key in k),'');check(val and float(val.rstrip('%'))==[2,2,75,100,50][n-30],metrics)
        if n==35:
            dt=datetime.fromisoformat(sql('select submitted_at from attempts')[0][0])+timedelta(minutes=330);s=soup('/results').select_one('.responses tbody time').get_text(' ',strip=True);check(any(dt.strftime(f) in s for f in ['%H:%M','%I:%M %p','%I:%M:%S %p']),s);return 'PARTIAL: IST clock only, check date manually'
    elif n==39:
        s=soup('/quizzes').get_text(' ',strip=True);check(re.search(r'no quiz|no available quiz|empty|first quiz',s,re.I),s[:300])
    elif n==40:soup('/dashboard')
    elif n in (43,44,53,54):
        q,ids=create('m' if n<50 else 't');name='x'*(100+(n==44));a='B' if n<50 else 'x'*(5000+(n==54));r=submit(q,ids,[a],name)
        if n%2==0:return reject(r)
        check(r.status_code==200 and sql('select student_name,selected_answer from attempts')==[(name,a)],r.status_code)
    elif 41<=n<=52:
        k,size=limits[n if n%2 else n-1];v='x'*(size+(n%2==0));t='t' if n>=49 else 'm'
        if n%2==0:return reject(c.post('/create',data={**form(t),k:v}),'quizzes')
        create(t,{k:v});col=k.removesuffix('_1');table='quizzes' if n==41 else 'questions';check(sql(f'select {col} from {table}')==[(v,)],k)
    elif n==55:reject(c.post('/create',data={'title':'x'*1048577}),'quizzes',413)
    elif 56<=n<=70:
        words='alpha beta gamma delta epsilon'.split();kw=', '.join(words);a=' '.join(words[:61-n]) if n<=60 else 'other';want=int(n<=58)
        if n==65:kw='alpha, beta, alpha'
        if n==68:kw='machine learning'
        if n==69:kw='car, fast, big'
        if n==70:kw=', '.join(words+['six','seven','eight','nine','ten'])
        q,ids=create('t',{'keywords_1':kw})
        if n==65:
            v=sql('select keywords from questions')[0][0];return check([x.strip() for x in v.split(',')]==['alpha','beta'],v)
        a={62:'ALPHA BETA GAMMA',63:'alpha alpha alpha beta',64:'alphabets beta gamma',66:'',67:'   ',68:'machine learning',69:'automobile quick large',70:'alpha beta gamma delta epsilon six'}.get(n,a)
        if n in (66,67):return reject(submit(q,ids,[a]))
        score(q,ids,[a],int(n in (62,68,70)) or want)
    elif n==71:
        create();v="O'Brien'); DROP TABLE quizzes; --";create('m',{'title':v});check(sql('select title from quizzes order by id')==[('Trial',),(v,)],'record mismatch')
    elif n==72:
        v='<script>window.evaloraProbe=1</script>';create('m',{'title':v});s=soup('/quizzes');check(v in s.get_text() and not any('evaloraProbe' in x.get_text() for x in s.find_all('script')),'inspect HTML');return 'PARTIAL: escaped library HTML; browser not tested'
    elif n==73:reject(c.post('/create',data=MultiDict(list(form().items())+[('title','Other')])),'quizzes')
    elif n==74:reject(c.post('/create',data={**form(),'question_type_1':'invalid'}),'quizzes')
    elif n==75:
        q,ids=create();reject(submit(q,ids,['Z']))
    elif n in (76,77):
        r=c.get('/take/'+('-1' if n==76 else str(2**64)));check(r.status_code==404,r.status_code)
    elif n==78:
        q,ids=create();score(q,ids,'B',1);r=app.test_client().get('/results');check(r.status_code in (401,403) or (r.status_code in (302,303) and 'login' in r.location),('anonymous results HTTP',r.status_code))
    elif n==79:
        c.get('/create');r=c.teacher.post('/create',auth=('teacher',pwd),data=form(),headers={'Origin':'https://untrusted.invalid','Sec-Fetch-Site':'cross-site'});check(r.status_code==403 and not sql('select id from quizzes'),('cross-origin POST HTTP',r.status_code))
    elif n==80:
        q,ids=create('mt');s=str(soup(f'/take/{q}'));check(not any(x in s for x in ['secretSolution','alpha, beta','correct_answer']),'possible exposed answers');return 'PARTIAL: marker scan only; inspect source manually'
    else:return 'MANUAL: browser/device required'
results={}
for n in range(20,91):
    if n==42:continue
    try:
        with sqlite3.connect(db) as con:
            for table in ['attempt_answers','attempts','questions','quizzes']:con.execute('delete from '+table)
        con.close();c=Client();status=run(n) or 'PASS'
    except AssertionError as e:status='FAIL: '+str(e)[:350]
    except Exception as e:status='ERROR: '+repr(e)[:350]
    key=f'TC-{n:03}';results[key]=status;print(key,status)
from collections import Counter
print(dict(Counter(x.split(':')[0] for x in results.values())))
out=root.parent/'evalora-validation.json';out=out.with_name('evalora-validation-'+datetime.now().strftime('%Y%m%d-%H%M%S-%f')+'.json');out.write_text(json.dumps(results,indent=2),encoding='utf8');print('Report:',out)
os.chdir(root);tmp.cleanup()
