"""Explainable, phrase-based interview practice with optional LLM feedback."""
import re
from llm import complete

BANK = {
    'Machine learning': ('How would you diagnose and reduce overfitting?', {
        'Compare splits':['training','train set'], 'Validate':['validation','held out','cross validation'],
        'Control complexity':['regularization','dropout','pruning','early stopping'],
        'Measure performance':['f1','accuracy','loss','error']}),
    'Data engineering': ('How would you load daily events without duplicating records?', {
        'Stable key':['unique key','event id','primary key'], 'Safe retry':['idempotent','upsert','merge'],
        'Incremental state':['watermark','checkpoint'], 'Verification':['row count','reconcile','duplicates']}),
    'Backend': ('How would you investigate a slow API?', {
        'Baseline':['p95','latency','percentile'], 'Locate cost':['trace','profile','logs'],
        'Intervention':['index','cache','batch'], 'Verify':['load test','benchmark','compare']}),
    'Behavioral': ('Describe a project setback and how you responded.', {
        'Context':['project','team','deadline'], 'Problem':['issue','challenge','failed','delay'],
        'Action':['i built','i changed','i tested','i proposed'], 'Outcome':['improved','reduced','saved','learned']}),
}
MODES = list(BANK)+['AI coach']
CONFIG = dict(name='InterviewAI',title='Practice room',action='Review answer',
              description='Practice a technical explanation and see exactly which concepts you covered.',
              prompt='Your answer',accept='',modes=MODES,
              query='I compare training and validation loss. For example, on one project I used early stopping and reduced validation error by 12%.',
              questions=[BANK[k][0] for k in BANK]+[BANK['Machine learning'][0]])


def review(answer, rubric):
    clean = re.sub('[^a-z0-9]+',' ',answer.lower()).strip()
    rows = []
    for topic, options in rubric.items():
        found = next((p for p in options if f' {p} ' in f' {clean} '), '')
        rows.append([topic,found or 'Missing', 'Covered' if found else 'Discuss '+options[0]])
    return rows


def analyze(files, query, mode):
    if len(query.split()) < 4:
        raise ValueError('Write at least four words to review.')
    question, rubric = BANK.get(mode, BANK['Machine learning'])
    rows = review(query, rubric)
    missed = [r[0] for r in rows if r[1]=='Missing']
    covered = len(rows)-len(missed)
    numeric = bool(re.search(r'\b\d+',query))
    detail = 'Next attempt · '+('Explain '+missed[0].lower()+'.' if missed else 'Explain a trade-off or counterexample.')
    if not numeric:
        detail += ' Include one measured outcome if available.'
    if mode=='AI coach':
        detail=complete('Give concise constructive coaching and one follow-up question. '
                        'Evaluate only the technical content.',question+'\n'+query)
    return dict(heading=question,summary=detail,metrics={'Coverage':f'{covered}/{len(rows)}',
                'Words':len(query.split()),'Numbers present':'Yes' if numeric else 'No'},
                columns=['Criterion','Matched phrase','Feedback'],rows=rows,
                chart=[[r[0],int(r[1]!='Missing')] for r in rows],
                note='The rubric checks phrasing. Coverage alone cannot establish correctness or ability.')
