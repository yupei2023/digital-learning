"""Shared builder for the tiered Semester 1 modules B1-B4 and M1-M5 (style of B5/B6).
Content lives in b1.py ... b4.py and m1.py ... m5.py; run tools/build-b1-b4-tiered.py or tools/build-m1-m5-tiered.py."""
from pathlib import Path
import json,re
ROOT=Path(__file__).resolve().parents[2]
REF=ROOT/'s1/b5-search-save-cite'
FRAG=json.loads((Path(__file__).parent/'fragments.json').read_text(encoding='utf-8'))
PAGE={'base':'base-camp.html','ridge':'ridge.html','summit':'summit.html'}
LIST={'base':'bc-list','ridge':'rg-list','summit':'sm-list'}
BADGE={'base':'base-camp','ridge':'ridge','summit':'summit'}
NAME={'base':('起点营地','Base Camp'),'ridge':('山脊','Ridge Trail'),'summit':('登顶','Summit')}
def bi(zh,en): return f'<span class="zh">{zh}</span><span class="en">{en}</span>'
def p(zh,en,cls=''): return '<p'+(f' class="{cls}"' if cls else '')+'>'+bi(zh,en)+'</p>'
def h(n,zh,en,id=''): return f'<h{n}'+(f' id="{id}"' if id else '')+'>'+bi(zh,en)+f'</h{n}>'
def a(url,zh,en): return f'<a href="{url}">'+bi(zh,en)+'</a>'
def links(*items): return '<div class="q-links">'+''.join(a(*x) for x in items)+'</div>'
def ul(items,tag='ul'): return f'<{tag}>'+''.join('<li>'+bi(*t)+'</li>' for t in items)+f'</{tag}>'
def card(zh,en,cls='card'): return f'<div class="{cls}">'+bi(zh,en)+'</div>'
def details(zh,en,*paras): return '<details><summary>'+bi(zh,en)+'</summary>'+''.join(p(*x) for x in paras)+'</details>'
KIND={'learn':'学','practice':'练','make':'做','submit':'交','reflect':'思'}
def fmt(x): return str(int(x)) if float(x)==int(x) else str(x)
def step(n,kind,zh,en,mins,body):
    return f'<li class="q-step"><div class="q-step-n"><b>{n}</b></div><h3><span class="q-kind {kind}">'+bi(KIND[kind],kind.upper())+'</span> '+bi(zh,en)+'<span class="q-mins">'+bi(f'{mins} 分钟',f'{mins} min')+'</span></h3><div class="q-step-body">'+body+'</div></li>'
def steps(rows,start=1):
    return '<ol class="q-steps">'+''.join(step(i,*r) for i,r in enumerate(rows,start))+'</ol>'
def total(rows): return sum(r[3] for r in rows)
def checklist(id,items):
    return f'<ul class="checklist" id="{id}">'+''.join(f'<li><input type="checkbox" id="{id}{i}"><label for="{id}{i}">'+bi(*t)+'</label></li>' for i,t in enumerate(items,1))+'</ul>'
def video(pair,zh,en):
    return '<div class="video"><div class="ratio">'+pair[0]+'</div><p class="cap">'+pair[1]+'<br>'+bi(zh,en)+'</p></div>'

class Module:
    """One module. `parts` are the two halves of Base Camp, scored separately."""
    def __init__(m,code,folder,zh,en,weeks,pts,ai,aicard,privacy,parts,ridge,summit,index,signposts,nextlinks,faq,rubric_notes,challenge_weeks):
        m.__dict__.update({k:v for k,v in locals().items() if k!='m'})
        m.dir=ROOT/'s1'/folder
        m.mins={'base':sum(total(x['steps']) for x in parts),'ridge':total(ridge['steps']),'summit':total(summit['steps'])}
        m.items={'base':[t for x in parts for t in x['items']],'ridge':ridge['items'],'summit':summit['items']}
        m.total=sum(pts)
        half=pts[0]/2; m.half=half
        m.levels=[fmt(half),fmt(half*2/3),fmt(half/3)]
        m.gate_base=fmt(pts[0]*2/3); m.gate_ridge=fmt(pts[1]*2/3)
        m.check_minutes()
        D={'tiers':[{'id':t,'page':PAGE[t],'list':LIST[t],'total':len(m.items[t]),'pts':v} for t,v in zip(PAGE,pts)]}
        m.defn='<script type="application/json" id="quest-def">'+json.dumps(D)+'</script>'
        m.nav='<nav aria-label="Module 本单元">'+''.join(a(*x) for x in [('index.html','任务地图','Quest map'),('base-camp.html','⛺ 起点营地','⛺ Base Camp'),('ridge.html','🧭 山脊','🧭 Ridge'),('summit.html','🚩 登顶','🚩 Summit'),('rubric.html','量规','Rubric'),('quiz.html','自测','Quiz')])+'</nav>'
        head=(REF/'base-camp.html').read_text(encoding='utf-8').split('<main id="main">')[0]
        head=re.sub(r'<script type="application/json" id="quest-def">.*?</script>',lambda _:m.defn,head,flags=re.S)
        m.head=re.sub(r'<nav aria-label="Module 本单元">.*?</nav>',lambda _:m.nav,head,flags=re.S)
        m.foot=f'</main>\n<footer class="site">Digital Learning 数字化学习 · 公开课程 A public course · 段玉佩 Yupei Duan · 第一学期 {code}</footer>\n<script src="../../assets/lang.js"></script><script src="../../assets/checklist.js"></script><script src="../../assets/quest.js"></script>\n</body></html>\n'
    def check_minutes(m):
        """Every week, with every challenge attempted, must fit 120 minutes."""
        week={}
        for x in m.parts: week[x['week']]=week.get(x['week'],0)+total(x['steps'])
        for t,w in m.challenge_weeks.items(): week[w]=week.get(w,0)+m.mins[t]
        bad={w:v for w,v in week.items() if v>120}
        assert not bad,(m.code,bad)
        m.week=week
        print(m.code,'minutes',m.mins,'by week',week)
    def write(m,name,tzh,ten,body,role='tier'):
        s=m.head
        s=re.sub(r'<title.*?</title>',lambda _:f'<title data-zh="{tzh} · {m.code} {m.zh} · Digital Learning 数字化学习" data-en="{ten} · {m.code} {m.en} · Digital Learning">{ten} · {m.code} {m.en} · Digital Learning</title>',s,flags=re.S)
        s=re.sub(r'<meta name="description"[^>]*>',lambda _:f'<meta name="description" content="{m.code} {m.zh}：{tzh}。{m.en}: {ten}.">',s)
        s=re.sub(r'<meta name="dl-page-role"[^>]*>',f'<meta name="dl-page-role" content="{role}">',s)
        s=s.replace(' aria-current="page"','').replace(f'href="{name}">',f'href="{name}" aria-current="page">')
        (m.dir/name).write_text(s+'<main id="main">\n'+body+'\n'+m.foot,encoding='utf-8',newline='\n')
    def tierhead(m,t,extra=()):
        i=list(PAGE).index(t); v=m.pts[i]; cum=sum(m.pts[:i+1]); lab=fmt(v) if i==0 else f'+{fmt(v)} → {fmt(cum)}'
        tags=[(lab+' 分',lab+' pts'),(f'约 {m.mins[t]} 分钟',f'~{m.mins[t]} min'),m.ai]
        return f'<div class="q-tier-head"><img src="../../assets/img/quest/badge-{BADGE[t]}.svg" alt=""><div>'+p(f'{m.code} · {m.weeks[0]} · '+('每个人都要完成' if i==0 else '选做挑战'),f'{m.code} · {m.weeks[1]} · '+('everyone completes this' if i==0 else 'optional challenge'),'kicker')+h(1,*NAME[t])+'</div></div><div class="meta">'+''.join('<span class="tag'+(' time' if k==1 else '')+'">'+bi(*x)+'</span>' for k,x in enumerate(tags))+'</div>'
    def rules(m):
        b,r,s=map(fmt,m.pts); T=fmt(m.total); mb,mr,ms=m.mins['base'],m.mins['ridge'],m.mins['summit']
        two=len(m.week)>1
        return h(2,'三关怎么玩','How the tiers work')+p(
         f'起点营地全部达标得 {b} 分，是 {T} 分里的及格线；山脊、登顶选做。起点营地分两部分，各 {m.levels[0]} 分，分开评。导师按量规评分：起点营地至少 {m.gate_base} 分才计山脊，山脊至少 {m.gate_ridge} 分才计登顶。公开学习者用同一张量规自评。',
         f'A full Base Camp earns {b} of {T} points, the pass mark; Ridge and Summit are optional. Base Camp has two parts, {m.levels[0]} points each, scored separately. Mentors score with the rubric: Base Camp must earn at least {m.gate_base} before Ridge counts, and Ridge at least {m.gate_ridge} before Summit counts. Open learners self-score with the same rubric.')+p(
         f'时间预算：起点营地 {mb} + 山脊 {mr} + 登顶 {ms} = {mb+mr+ms} 分钟'+('，分在两周里；三关全做，每周也不超过 120 分钟。' if two else '。')+('选做小测验、选看视频和拓展另计。' if m.code[0]=='B' else '自测、选看视频和拓展不计入。'),
         f'Time budget: Base Camp {mb} + Ridge {mr} + Summit {ms} = {mb+mr+ms} minutes'+(', spread over two weeks; even with all three tiers, no week exceeds 120 minutes.' if two else '.')+' The quiz, optional clips and extensions are extra.')+p(
         '徽章来自本浏览器的勾选，表示已准备好接受评分；它不是成绩，也不会跨设备同步。山路只比喻先后顺序：真的登山不登顶算没走完，这里停在营地就是完整的及格；勾选也不等于学会了。',
         'Badges come from ticks saved in this browser and mean “ready for review”; they are not grades and do not sync across devices. The mountain only stands for the order of tasks: a climber who stops at camp has not finished, but stopping at Base Camp here is a complete pass. A tick is not proof of learning either.')
    def index_page(m):
        X=m.index
        status=re.search(r'<div class="q-status" data-quest-status>.*?</div>\s*<h2>',(REF/'index.html').read_text(encoding='utf-8'),re.S).group(0).rsplit('<h2>',1)[0]
        hero='<div class="q-hero"><img src="../../assets/img/quest/quest-banner.svg" alt="" width="960" height="320"><div class="q-hero-text">'+p(f'第一学期 · {m.weeks[0]} · {m.code}',f'Semester 1 · {m.weeks[1]} · {m.code}','q-label')+h(1,m.zh,m.en)+p(*X['tagline'])+'</div></div>'
        cards='<div class="q-tiers">'
        for i,t in enumerate(PAGE):
            v=m.pts[i]; cum=sum(m.pts[:i+1])
            lab=(f'{fmt(v)} 分 · 及格线',f'{fmt(v)} pts · pass mark') if i==0 else (f'+{fmt(v)} → {fmt(cum)} 分',f'+{fmt(v)} → {fmt(cum)} pts')
            cards+=f'<section class="q-tier {t}" data-tier="{t}"><div class="q-tier-top"><img class="q-on" src="../../assets/img/quest/badge-{BADGE[t]}.svg" alt=""><img class="q-off" src="../../assets/img/quest/badge-'+('base-camp' if i==0 else 'locked')+'.svg" alt=""><div>'+p(*(('必做','Required') if i==0 else ('选做挑战','Optional challenge')),'q-label')+h(3,*NAME[t])+'</div></div><div class="q-tier-body"><div class="q-tier-meta"><span class="q-chip pts">'+bi(*lab)+'</span><span class="q-chip time">'+bi(f'{m.mins[t]} 分钟',f'{m.mins[t]} min')+'</span><span class="q-chip q-done">'+bi('✓ 清单完成','✓ Checklist done')+'</span></div>'+ul(X['cards'][t])
            W=(m.ridge if i==1 else m.summit).get('when') if i else None
            if W: cards+=p(W[0]+'随时可预览，本地勾选不决定分数。',W[1]+' Preview anytime; local ticks do not decide your score.','q-lock')
            elif i: cards+=p('先完成前一关的清单；随时可预览。本地勾选不决定分数。','Finish the earlier checklist first; preview anytime. Local ticks do not decide your score.','q-lock')
            cards+=f'<a class="q-btn" href="{PAGE[t]}">'+bi('打开步骤 →','Open the steps →')+'</a></div></section>'
        cards+='</div>'
        body=hero+'<div class="meta"><span class="tag">'+bi(f'{fmt(m.total)} 分',f'{fmt(m.total)} pts')+'</span><span class="tag">'+bi('每周 ≤ 120 分钟','≤ 120 min a week')+'</span><span class="tag">'+bi(*m.ai)+'</span></div>'+X['intro']+status+h(2,'从起点营地开始','Start at Base Camp')+cards+X.get('plan','')+m.rules()+h(2,'学完你能做到','What you will be able to do')+ul(X['goals'],'ol')+'<div class="card note" id="ai">'+h(2,'AI 使用与隐私','AI use and privacy')+m.aicard+m.privacy+'</div>'+X.get('figure','')+X.get('videos','')+links(('rubric.html','评分量规','Scoring rubric'),*([('reading.html','读本','Reader')] if (m.dir/'reading.html').exists() else []),('quiz.html','选做自测','Optional self-quiz'),('want-more.html','选做拓展','Optional extensions'),*X.get('links',[]))+links(*m.nextlinks)
        m.write('index.html','任务地图','Quest map',body,'quest-map')
    def base_page(m):
        body=m.tierhead('base')+'<div class="card">'+m.index['base_note']+'</div>'; n=1
        if len(m.week)>1: body+=links(*[('#'+x['id'],x['jump'][0]+' ↓',x['jump'][1]+' ↓') for x in m.parts])
        for x in m.parts:
            mm=total(x['steps'])
            body+=h(2,x['title'][0]+f' · {mm} 分钟',x['title'][1]+f' · {mm} min',x['id'])+x.get('lead','')+steps(x['steps'],n); n+=len(x['steps'])
        body+=h(2,'起点营地清单','Base Camp checklist')+checklist('bc-list',m.items['base'])+'<div class="q-cheer" data-cheer="base" role="status">'+p(*m.index.get('cheer',('清单完成，可以请导师按量规评分了。停在这里就是完整的及格；想继续就去山脊。','Checklist done: ready for your mentor’s rubric review. Stopping here is a complete pass; to go on, try the Ridge.')))+'</div>'+links(('rubric.html','查看量规','See the rubric'),('ridge.html',*m.index.get('ridge_link',('选做：上山脊 →','Optional: Ridge →'))))+m.faq_html()+links(*m.nextlinks)
        m.write('base-camp.html',*NAME['base'],body)
    def challenge(m,t):
        X=getattr(m,t); prev='起点营地' if t=='ridge' else '山脊'; preven='Base Camp' if t=='ridge' else 'the Ridge'
        g=m.gate_base if t=='ridge' else m.gate_ridge
        w=X.get('when',(f'先完成{prev}；这里随时可读。',f'Finish {preven} first; this page is always readable.'))
        gate=f'<div class="q-gate" data-gate="{t}">'+p(w[0]+f'{prev}至少得 {g} 分，本关才计分。',w[1]+f' This tier counts once {preven} earns at least {g}.')+'</div>'
        after=links(('index.html','← 任务地图','← Quest map'),('summit.html','选做：登顶 →','Optional: Summit →')) if t=='ridge' else links(('index.html','← 任务地图','← Quest map'))
        cheer=('山脊清单完成，等待导师评分。还想继续，就去登顶。','Ridge checklist done, ready for review. To go further, try the Summit.') if t=='ridge' else ('登顶清单完成。分数看量规，不看徽章。','Summit checklist done. The rubric decides the points, not the badge.')
        body=m.tierhead(t)+gate+'<div class="card">'+X['note']+'</div>'+steps(X['steps'])+h(2,'本关清单','Checklist')+checklist(LIST[t],m.items[t])+f'<div class="q-cheer" data-cheer="{t}" role="status">'+p(*cheer)+'</div>'+after+m.faq_html()+links(*m.nextlinks)
        m.write(PAGE[t],*NAME[t],body)
    def faq_html(m):
        return h(2,'常见问题','FAQ','faq')+m.faq+details('已经按原来的任务做了，或正做到一半？','Already did the original tasks, or halfway through them?',(
          '不用重做。旧链接照常有效，已经给的分数不会因为改版降低。还没评分的，导师按旧量规和新量规各看一遍，取对你有利的那个。想补山脊或登顶，随时可以。',
          'No need to redo anything. Your links still work and no score already given will drop because of the redesign. If yours is not scored yet, the mentor reads it against both the old and the new rubric and keeps the better result. You may add Ridge or Summit at any time.'))+details('节假日、卡住、迟交或想修改？','Holidays, getting stuck, late work or revisions?',(
          '法定假日和学校放假的日子不安排任务；撞上了就顺延到下一个工作日。迟交不扣分，改好可以重评。卡住了先看本页，再邮件导师（开课信里有邮箱），附链接和打好码的截图，通常 24–48 小时内回复；分数和一条建议在一周内给出。',
          'Nothing is scheduled on public or school holidays; anything that lands on one moves to the next working day. Late work loses no points, and revised work is re-scored. If you are stuck, check this page, then email your mentor (address in the welcome letter) with the link and a masked screenshot; replies usually take 24–48 hours, and a score with one suggestion comes within a week.'))
    def rubric_page(m):
        L=m.levels; th=[('关卡','Tier'),('达标','Meets'),('发展中','Developing'),('尚未达标 / 无证据','Not yet / no evidence')]
        body=p(f'{m.code} · {fmt(m.total)} 分 · {m.ai[0]}',f'{m.code} · {fmt(m.total)} points · {m.ai[1]}','kicker')+h(1,'三关怎么计分','How the three tiers score')+m.rules()
        body+='<div class="table-wrap"><table class="cards rubric"><tr class="head">'+''.join('<th>'+bi(*x)+'</th>' for x in th)+'</tr>'
        rows=[]
        for i,x in enumerate(m.parts,1):
            rows.append((f'row{i}',f'起点营地 · {x["short"][0]} · {L[0]} 分',f'Base Camp · {x["short"][1]} · {L[0]} pts',
              (f'{L[0]} · {x.get("opens",("作品打得开","The work opens"))[0]}，下面这一部分的证据组一组不缺。',f'{L[0]} · {x.get("opens",("作品打得开","The work opens"))[1]} and no evidence group listed for this part is missing.'),
              (f'{L[1]} · 恰好缺一组。',f'{L[1]} · Exactly one group missing.'),
              (f'{L[2]} · 缺两组或更多，但有可读{"" if m.code[0]=="B" else "（可听）"}的原创内容。0 · 没有可看到的原创证据。',f'{L[2]} · Two or more groups missing, but some original work can be read{"" if m.code[0]=="B" else " or heard"}. 0 · No original evidence can be seen.')))
        for t,i in (('ridge',1),('summit',2)):
            r=getattr(m,t)['rubric']; v=fmt(m.pts[i])
            rows.append((f'row{i+2}',f'{NAME[t][0]} · +{v} 分',f'{NAME[t][1]} · +{v} pt'+('' if v=='1' else 's'),(f'{v} · '+r[0][0],f'{v} · '+r[0][1]),
              ((f'{m.gate_ridge} · '+r[1][0],f'{m.gate_ridge} · '+r[1][1]) if t=='ridge' else ('不设部分分。','No partial credit.')),('0 · '+r[2][0],'0 · '+r[2][1])))
        for id,zh,en,*cells in rows:
            body+=f'<tr id="{id}">'+''.join(f'<td data-zh="{x[0]}" data-en="{x[1]}">'+c+'</td>' for x,c in zip(th,['<b>'+bi(zh,en)+'</b>']+[bi(*t) for t in cells]))+'</tr>'
        body+='</table></div>'+h(2,'起点营地：缺项怎么数','Base Camp: counting what is missing')+p(*m.index.get('count_note',('两部分分开数。每组最多算缺一次，同一个问题不重复扣。登记、日志、微课和练习不计分；作品看得到就先评，再提醒补登记。','Count the two parts separately. A group counts as missing at most once, and the same problem is never counted twice. Registration, logs, lessons and practice carry no points; if the work can be seen, score it first and then ask for the registration.')))
        for x in m.parts: body+=h(3,*x['short'])+ul(x['groups'],'ol')
        body+=m.rubric_notes+h(2,'共同要求（不计分）','Shared requirements (not scored)')+m.aicard+m.privacy+p(*m.index.get('link_note',tuple(t.replace('process, never guesses from style','process; mentors never guess from style') if m.code[0]=='B' else t for t in ('链接打不开先当技术问题处理：导师请你检查有没有点“发布”，修好再评，不扣分。怀疑代写时按课程学术诚信程序核实，不凭文风猜。两位导师先用同一份样例对齐尺度。','A link that will not open is treated as a technical fault first: the mentor asks whether you pressed “publish” and scores it once fixed, with no deduction. Suspected ghost-writing goes through the course integrity process, never guesses from style. The two mentors calibrate on one shared sample first.'))))+links(('index.html','← 任务地图','← Quest map'),('base-camp.html','起点营地 →','Base Camp →'))
        m.write('rubric.html','量规','Rubric',body)
    def signpost_pages(m):
        for name,(zh,en,target,anchors) in m.signposts.items():
            extra=''.join(f'<span id="{x}"></span>' for x in anchors)
            m.write(name,zh,en,extra+h(1,zh,en)+p('旧链接继续可用。这个单元现在分成三关，步骤和评分以新页面为准。','Your old link still works. This module now has three tiers; follow the new pages for steps and scoring.')+links((target,'去做这一步 →','Go to this step →'),('index.html','任务地图','Quest map'),('rubric.html','评分量规','Scoring rubric'))+m.faq_html(),'signpost')
    def support_pages(m,notes,back,patches):
        """Keep lesson content; refresh navigation, tier notes and outdated scoring words."""
        own={'index.html','base-camp.html','ridge.html','summit.html','rubric.html',*m.signposts}
        files=[f for f in sorted(m.dir.glob('*.html')) if f.name not in own]+sorted((m.dir/'media/handouts').glob('*.html'))
        used=set()
        for f in files:
            s=f.read_text(encoding='utf-8'); hand='handouts' in f.parts; pre='../../' if hand else ''
            nav=m.nav if not hand else re.sub(r'href="',f'href="{pre}',m.nav)
            s=re.sub(r'<nav aria-label="Module 本单元">.*?</nav>',lambda _:nav.replace(f'href="{f.name}">',f'href="{f.name}" aria-current="page">'),s,flags=re.S)
            if not hand and 'assets/quest.css' not in s: s=s.replace('</head>','<link rel="stylesheet" href="../../assets/quest.css">\n</head>',1)
            # The page remembers how many of its fixes it already has, so a second run skips them.
            mine=[(i,o,n) for i,(name,o,n) in enumerate(patches) if name==f.name]; used|={i for i,_,_ in mine}
            mark=re.search(r'<!--tier-fixes:(\d+)-->\n?',s); done=int(mark[1]) if mark else 0
            for i,old,new in mine[done:]:
                if old not in s: raise SystemExit(f'patch not found: {m.code} {f.name}: {old[:70]}')
                s=s.replace(old,new)
            if mine:
                s=re.sub(r'<!--tier-fixes:\d+-->\n?','',s).replace('</body>',f'<!--tier-fixes:{len(mine)}-->\n</body>',1)
            for old,(url,zh,en) in back.items():
                s=re.sub(r'<a href="'+re.escape(pre+old)+r'(?:#[^"]*)?">.*?</a>',lambda _:a(pre+url,zh,en),s,flags=re.S)
            if f.name in notes:
                t,zh,en=notes[f.name]
                s=re.sub(r'<div data-tier-note.*?<!--/tier-note-->','',s,flags=re.S)
                s=s.replace('<main id="main">','<main id="main"><div data-tier-note class="card">'+p(zh,en)+links((t,'返回关卡步骤','Return to the tier steps'))+'</div><!--/tier-note-->',1)
            f.write_text(s,encoding='utf-8',newline='\n')
        miss=[patches[i][:2] for i in range(len(patches)) if i not in used]
        assert not miss,miss
    def build(m):
        m.index_page();m.base_page();m.challenge('ridge');m.challenge('summit');m.rubric_page();m.signpost_pages()

INDEP=p('本周标注 🚫 独立：全程不用生成式 AI，包括润色。评的是你做了没有、写得具体不具体，不评文采。朴素、清楚就可以拿满分。','This week is 🚫 Independent: no generative AI at any point, polishing included. What counts is that you did it and wrote it specifically, never fine prose. Plain and clear can earn full marks.')
ASSISTED=p('本单元标注 ✅ 辅助：可以用课程认可清单里的 AI 工具帮忙改通顺文字，在文末附两三句“AI 使用说明”；没用就写“本文未使用 AI”。不用 AI 同样可以拿满分。经历、观点和记录必须是你自己的，不能让 AI 代写。','This module is ✅ Assisted: tools on the course’s approved list may help smooth your wording, with a two- or three-sentence AI use note at the end; otherwise write “No AI was used”. Full marks are equally reachable without AI. The experiences, views and records must be your own; AI may not write them for you.')
PRIVACY=p('发布前检查：没有真名、正脸照片、学校全名，也没有别人的姓名和信息。不小心放了，先撤下或遮住再发布，不扣分。','Before publishing, check: no real names, face photos or full school name, and nobody else’s name or details. If something slips through, remove or mask it and republish; it costs no points.')
def submit(code,title,email=False):
    if email: return p(f'加到同一条作品下面，重新发布，用访客模式看一遍；备份更新后的正文。给导师发一封邮件，主题“{code} 已更新”，附原链接；公开学习者发给自己。',f'Add it under the same Portfolio entry, republish, and view it once as a visitor; back up the updated text. Email your mentor with the subject “{code} updated” and the same link; open learners email themselves.')
    return p(f'发布到网站“作品集”页，标题“{title[0]}”。用访客模式打开一次，确认能看到。在校学生在导师登记表填三样：学生编号 · 任务编号 {code} · 链接（登记表网址见开课信）；公开学习者把链接发给自己。',f'Publish on your site’s Portfolio page, titled “{title[1]}”. Open it once as a visitor to confirm it shows. Enrolled students enter three things on the mentor’s tracking sheet: student number · task code {code} · link (sheet address in the welcome letter); open learners email themselves the link.')
