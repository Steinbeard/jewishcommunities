"""The windows' and the texts' half of books as objects: python scripts/kehillah_open_book_gui.py [-v] [--check]

Run after any generator that writes .gui or .yml, and after scripts/kehillah_open_book.py. They
build a rule's name from a work's key ('kehillah_lib_standing_' + Scope.GetFlagName). A book written
in play is a title, whose flag name is '-', so every such name ends in '-' for it and says nothing of
which book. This passes the book beside the name, as scope:kehillah_bk, and reads from the book what a
named work keeps in variables of its own name. A text that takes a work from a variable, where no row
or card is the book, reads the name off the variable's own book (own()). An expression already done is
left alone.
--check writes nothing and fails if anything would change.
docs/implementation/2026-12-24-books-as-objects.md
"""
import re,sys,glob,collections,os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CHECK='--check' in sys.argv; WRITE=not CHECK; VERBOSE='-v' in sys.argv
names=set(); guis=set(); loc=set()
for f in glob.glob('common/script_values/*.txt'):
    names|=set(re.findall(r'^([\w\-]+) = ',open(f,encoding='utf-8-sig').read(),re.M))
for f in glob.glob('common/scripted_guis/*.txt'): guis|=set(re.findall(r'^([\w\-]+) = ',open(f,encoding='utf-8-sig').read(),re.M))
TEXT={}
for f in glob.glob('localization/english/**/*.yml',recursive=True): TEXT.update(re.findall(r'^ ([\w.\-]+):\d*[ \t]*"(.*)"',open(f,encoding='utf-8-sig').read(),re.M))
loc=set(TEXT)
def scoped(k,d=0): return 'Scope.' in TEXT.get(k,'') or d<4 and any(scoped(x,d+1) for x in re.findall(r'\$([\w\-.]+)\$',TEXT.get(k,'')))
NEED={k[:-1] for k in loc if k.endswith('_-') and scoped(k)}  # their text for a book reads it from the row or card it is in
V={n for n in names if '-' in n}; G={n for n in guis if '-' in n}; LO={n for n in loc if '-' in n and '-in_' not in n and '-bk' not in n}
MAPS={'kehillah_lib_row':'','kehillah_lib_shown_standing':'','kehillah_lib_shown_tier':'','kehillah_ledger_dsp':'','kehillah_ledger_watch':'','kehillah_recent':'','kehillah_recent_year':'','kehillah_reception':'','kehillah_low_years':'','kehillah_anathema':'',**{f'kehillah_lib_rib_{i}':'' for i in range(5)}}
class C:  # a chain: list of (name,args|None,start,end); span
    def __init__(s): s.items=[]; s.s=s.e=0
class L:  # literal or number cast
    pass
def parse(t,i):
    while t[i].isspace(): i+=1
    c=C(); c.s=i
    if t[i]=="'":
        j=t.index("'",i+1)+1; l=L(); l.s,l.e=i,j; l.t=t[i+1:j-1]; return l,j
    while True:
        m=re.compile(r"\s*([\w|+=\-%]+)\s*").match(t,i); assert m,(t[i:i+60],t[:200])
        nm=m[1]; st=m.start(1); i=m.end(1); k=i
        while k<len(t) and t[k].isspace(): k+=1
        args=None
        if k<len(t) and t[k]=='(':
            args=[]; i=k+1
            while True:
                while t[i].isspace(): i+=1
                if t[i]==')': i+=1; break
                a,i=parse(t,i); args.append(a)
                while t[i].isspace(): i+=1
                if t[i]==',': i+=1
        c.items.append((nm,args,st,i)); c.e=i; k=i
        while k<len(t) and t[k].isspace(): k+=1
        if k<len(t) and t[k]=='.': i=k+1; continue
        return c,i
LEDGER="GetPlayer.MakeScope.Var( 'kehillah_ledger_card' ).Title.MakeScope"; LIB="GetGlobalVariable( 'kehillah_wk_-_card' ).Title.MakeScope"; ROW="Scope.Title.MakeScope"
stat=collections.Counter(); left=[]
def norm(x): return re.sub(r'\s+','',x)
def key(n,t):
    """(kind, how to reach the book) when n is the key of a work"""
    if isinstance(n,L): return None
    x=norm(t[n.s:n.e])
    if x=='Scope.GetFlagName': return 'row',ROW
    m=re.fullmatch(r"GetVariableSystem\.Get\('kehillah_(ledger_selected|lib_selected|lib_picked|lib_hover)_work'\)",x)
    if m: return 'sel',LEDGER if m[1].startswith('ledger') else LIB
    if x.endswith('.GetFlagName') and n.items[-2][0]=='Var': return 'var',t[n.s:n.items[-2][3]]+'.Title.MakeScope'
    m=re.fullmatch(r"SCOPE\.GetFlagName\('(\w+)'\)",x)
    if m: return 'scope',m[1]
    # the row's flag, with a stand-in for rows that hold none
    if x.startswith('Select_CString(') and x.endswith(",Scope.GetFlagName)"): return 'row',ROW
def pieces(n,t):
    if isinstance(n,L): return [('lit',n.t)]
    k=key(n,t)
    if k: return [('key',k)]
    if len(n.items)==1 and n.items[0][0]=='Concatenate': return pieces(n.items[0][1][0],t)+pieces(n.items[0][1][1],t)
    return [('dyn',t[n.s:n.e])]
def fam(ps,names):
    ks=[p for p in ps if p[0]=='key']
    if len(ks)!=1: return None
    rx=''.join(re.escape(p[1]) if p[0]=='lit' else '-' if p[0]=='key' else r'\w*' for p in ps); r=re.compile(rx)
    return ks[0][1] if any(r.fullmatch(n) for n in names) else None
WORK_IN=set(re.findall(r'^KehillahWorkIn_(\w+) = ',open('common/customizable_localization/kehillah_work_in_scope_custom_loc.txt',encoding='utf-8-sig').read(),re.M))
def own(fm,flag,book):
    """The text of family fm for the work in a variable, where nothing else on the screen is that book."""
    if book in WORK_IN and fm=='kehillah_lib_name_': return f"SCOPE.Custom( 'KehillahWorkIn_{book}' )"
    is_book=f"EqualTo_string( {flag}, '-' )"; title=book[:-len('.MakeScope')]
    if fm in ('kehillah_lib_name_','kehillah_din_link_'):
        return f"Concatenate( Localize( Select_CString( {is_book}, 'KEHILLAH_LIB_NOTHING', Concatenate( '{fm}', {flag} ) ) ), {title}.GetNameNoTierNoTooltip )"
    if fm=='kehillah_lib_subject_':
        return f"Localize( Select_CString( {is_book}, Concatenate( 'KEHILLAH_AUTHORED_KIND_', IntToString( FixedPointToInt( {book}.Var( 'kehillah_bk_kind' ).GetValue ) ) ), Concatenate( '{fm}', {flag} ) ) )"
    if fm=='kehillah_study_about_':
        assert "'kehillah_study_current_work'" in flag; return f"Localize( Select_CString( {is_book}, 'KEHILLAH_STUDY_ABOUT_OWN', Concatenate( '{fm}', {flag} ) ) )"
    left.append(('own?',fm+' '+book))
def bk(b): return f".AddScope( 'kehillah_bk', {b} )"
def rw(n,t):
    if isinstance(n,L): return t[n.s:n.e]
    def upto(i,a=0):  # rewritten text of items a..i
        out=''; at=n.items[a][2]
        for j in range(a,i+1):
            nm,args,s,e=n.items[j]; out+=t[at:s]; at=s
            if args:
                for x in args: out+=t[at:x.s]+rw(x,t); at=x.e
            out+=t[at:e]; at=e
        return out
    last=n.items[-1]; N=len(n.items)
    # a value of the work's
    for i,(nm,args,s,e) in enumerate(n.items):
        if nm in ('ScriptValue','GetScriptValueBreakdown') and args:
            f=fam(pieces(args[0],t),V)
            if not f:
                if any(p[0]=='key' for p in pieces(args[0],t)): left.append(('value',norm(t[args[0].s:args[0].e])[:150]))
                continue
            stat[nm,f[0]]+=1; X=upto(i-1); x=norm(X)
            if x.startswith('GuiScope.SetRoot('): head=X+bk(f[1])
            else:
                if x.endswith("Var('kehillah_ledger_rite')"): X+='.Rite.MakeScope'
                elif x=='Scope': X='Scope.Rite.MakeScope'  # the ledger's row of rites
                elif not x.endswith('MakeScope'): left.append(('root?',x[-80:]))
                head=f"GuiScope.SetRoot( {X} )"+bk(f[1])
            return head+f".{nm}( {rw(args[0],t)} )"+t[e:e]+(('.'+upto(N-1,i+1)) if i<N-1 else '')
    if n.items[0][0]=='GetScriptedGui':
        f=fam(pieces(n.items[0][1][0],t),G)
        if f:
            stat['ScriptedGui',f[0]]+=1; g=upto(0); m=n.items[1]; a=m[1][0]; assert a.items[-1][0]=='End'
            inner=rw(a,t); i=inner.rindex('.End'); return f"{g}.{m[0]}( {inner[:i]}{bk(f[1])}{inner[i:]} )"+(('.'+upto(N-1,2)) if N>2 else '')
        if any(p[0]=='key' for p in pieces(n.items[0][1][0],t)): left.append(('gui',norm(t[n.items[0][1][0].s:n.items[0][1][0].e])[:150]))
    for i,(nm,args,s,e) in enumerate(n.items):
        if nm=='Var' and args and "kehillah_mastered_at_" in t[s:e]:  # noted on the book when the window opens (kehillah_learning_note_places_effect)
            old=upto(N-1); v=f"{ROW}.Var( 'kehillah_bk_seen_at' )"; tail='.'.join(x[0] for x in n.items[i+1:]); stat['fact','seen_at']+=1
            return f"Or( {old}, {v}.IsSet )" if tail=='IsSet' else f"Select_CString( {v}.IsSet, {v}.{tail}, {old} )"
        if nm in ('Var','GetGlobalVariable') and args and i<N-1:
            ps=pieces(args[0],t); ks=[p for p in ps if p[0]=='key']
            if len(ks)!=1: continue
            nmx=''.join(p[1] if p[0]=='lit' else '\0' if p[0]=='key' else '*' for p in ps); b=ks[0][1][1]; old=upto(N-1); tail=[x[0] for x in n.items[i+1:]]
            m=re.fullmatch(r'kehillah_wk_\0_(\w+)',nmx)
            if m and m[1]!='card' and nm=='GetGlobalVariable':
                v=f"{b}.Var( 'kehillah_bk_{m[1]}' )"; stat['fact',m[1]]+=1
                if tail==['GetValue']: return f"Add_CFixedPoint( {old}, {v}.GetValue )"
                if tail==['IsSet']: return f"Or( {old}, {v}.IsSet )"
                if tail[0] in ('Char','GetCharacter') and 'Name' in tail[-1]: return f"Select_CString( {v}.IsSet, {v}.{'.'.join(tail)}, {old} )"
                if tail==['Char','IsAlive']: return f"Or( {old}, {v}.Char.IsAlive )"
                left.append(('fact?',m[1]+' '+'.'.join(tail))); return old
            m=re.fullmatch(r'(kehillah_\w+?)_\0((?:_\d)?)',nmx)
            if m and m[1]+m[2] in MAPS:
                q=m[1]+m[2]; X=upto(i-1); q2='kehillah_gv_'+q[9:]
                g=f"GuiScope.SetRoot( {X} ){bk(b)}.ScriptValue( '{q2}' )"; MAPS[q]=q2; stat['map',q]+=1
                if tail==['GetValue']: return f"Add_CFixedPoint( {old}, {g} )"
                if tail==['IsSet']: return f"Or( {old}, NotEqualTo_CFixedPoint( {g}, '(CFixedPoint)0' ) )"
                left.append(('map?',q+' '+'.'.join(tail))); return old
            if ks[0][1][0]!='var': left.append(('var',nmx.replace('\0','K')+' .'+'.'.join(tail)))
    if n.items[0][0]=='EqualTo_string' and N==1:
        a,b=n.items[0][1]
        if not isinstance(a,L) and not isinstance(b,L):
            ka,kb=key(a,t),key(b,t)
            if ka and kb and {ka[0],kb[0]}=={'sel','row'}:
                sel=ka if ka[0]=='sel' else kb; g='kehillah_gv_is_ledger_card' if sel[1]==LEDGER else 'kehillah_gv_is_lib_card'; stat['same',g]+=1
                old=upto(0); return f"And( {old}, Or( Not( EqualTo_string( Scope.GetFlagName, '-' ) ), GreaterThan_CFixedPoint( GuiScope.SetRoot( GetPlayer.MakeScope ){bk(ROW)}.ScriptValue( '{g}' ), '(CFixedPoint)0' ) ) )"
    if n.items[0][0]=='Localize' and n.items[0][1] and any(p[0]=='key' for p in pieces(n.items[0][1][0],t)):
        a=n.items[0][1][0]; ps=pieces(a,t); f=fam(ps,LO)
        if f and f[0] in ('var','scope') and len(ps)==2 and ps[0][1] in NEED:
            k=a.items[0][1][1]; o=own(ps[0][1],t[k.s:k.e],f[1]); stat['own',ps[0][1]]+=1
            if o: return o+(('.'+upto(N-1,1)) if N>1 else '')
        if f: stat['loc',f[0]]+=1
        else: left.append(('loc',norm(t[n.items[0][1][0].s:n.items[0][1][0].e])[:150]))
    return upto(N-1)
def expr(m):
    body=m[1]
    if "'kehillah_bk'" in body or 'kehillah_bk_' in body: return m[0]
    if 'GetFlagName' not in body and '_work' not in body: return m[0]
    out='';at=0;n,i=parse(body,0); new=body[:n.s]+rw(n,body)+body[n.e:]
    return '['+new+']'
files=[f.replace('\\','/') for f in glob.glob('gui/**/*.gui',recursive=True) if 'scholarship_hub' not in f]
files+=sorted({f.replace('\\','/') for f in glob.glob('localization/english/**/*.yml',recursive=True) if 'kehillah_book_object' not in f})  # that file is only about books
R="GuiScope.SetRoot( GetPlayer.MakeScope )"
def close(s,i):
    """Where the bracket opened at i closes."""
    d=0
    for j in range(i,len(s)):
        d+=(s[j]=='(')-(s[j]==')')
        if not d: return j
def handed(s):
    """To a scripted gui the book goes as kehillah_bk_shown (shown() in kehillah_open_book.py says why)."""
    out=[]; at=0
    for m in re.finditer(r'GetScriptedGui\(',s):
        j=close(s,m.end()-1); c=re.compile(r'\s*\)?\.(?:Execute|\w*(?:IsShown|IsValid|Tooltip)\w*)\(').match(s,j+1)
        if not c: continue
        e=close(s,c.end()-1); x=s[c.end():e]
        if "'kehillah_bk'" not in x: continue
        assert '.ScriptValue(' not in x,x
        out+=[s[at:c.end()],x.replace("'kehillah_bk'","'kehillah_bk_shown'")]; at=e
    return ''.join(out)+s[at:]
def picks(line,ind):
    """After a click that chooses a work, the player's variable or the shown book follows."""
    m=re.search(r"GetVariableSystem\.Set\(\s*'kehillah_(ledger_selected|lib_selected|lib_picked|lib_hover)_work'\s*,\s*(.*)\)\]\"",line)
    n,_=parse(m[2]+' ',0); 
    if isinstance(n,L): return None
    x=norm(m[2]); k=key(n,m[2]) or (('row',ROW) if 'kehillah_learn_work_' in x else None)
    if not k or 'kehillah_lib_parent_corpus' in x or 'kehillah_fw_text_' in x: return None
    return m[1],k,m[2].strip()
tot=0
for f in files:
    raw=open(f,'rb').read(); s=raw.decode('utf-8-sig'); crlf='\r\n' in s; s=s.replace('\r\n','\n'); o=s
    s=re.sub(r'\[([^\[\]\n]*)\]',expr,s)
    if 'kehillah_lib_' in s or 'kehillah_ledger_selected_work' in s:
        ls=s.split('\n'); out=[]
        for i,l in enumerate(ls):
            out.append(l)
            for m in re.finditer(r"onclick = \"\[GetVariableSystem\.Set\(\s*'kehillah_\w+_work'[^\n]*?\]\"",l):
                p=picks(m[0],''); 
                if not p or 'kehillah_lib_show_book' in ''.join(ls[i+1:i+2]): continue
                w,k,ktext=p; ind=re.match(r'\s*',l)[0]
                if w=='ledger_selected':
                    if any('kehillah_ledger_pick_' in x for x in ls[i-3:i+5]): continue
                    out.append(f'{ind}onclick = "[GetScriptedGui( Concatenate( \'kehillah_ledger_pick_\', {ktext} ) ).Execute( {R}{bk(k[1])}.End )]"'); stat['pick','ledger']+=1
                elif k[1]!=LIB:
                    out.append(f'{ind}onclick = "[GetScriptedGui( \'kehillah_lib_show_book\' ).Execute( {R}{bk(k[1])}.End )]"'); stat['pick','lib']+=1
            m=re.search(r"on_start = \"\[GetVariableSystem\.Set\(\s*'kehillah_lib_hover_work'\s*,\s*(GetPlayer[^\n]*?)\.GetFlagName\s*\)\]\"",l)
            if m and 'kehillah_lib_show_book' not in l: out[-1]=l.replace(m[0],m[0]+f' on_start = "[GetScriptedGui( \'kehillah_lib_show_book\' ).Execute( {R}{bk(m[1]+".Title.MakeScope")}.End )]"'); stat['pick','hover']+=1
        s='\n'.join(out)
    # a card that takes its work from a variable takes the variable itself
    s,n=re.subn(r"\[GetGlobalVariable\( Concatenate\( Concatenate\( 'kehillah_wk_', (GetPlayer\.MakeScope\.Var\( '\w+' \))\.GetFlagName \), '_card' \) \)\]",r"[\1]",s); stat['card','var']+=n
    if 'sefarim_ledger' in f: s,n=re.subn(r"\[GetGlobalVariable\( Concatenate\( Concatenate\( 'kehillah_wk_', GetVariableSystem\.Get\( 'kehillah_ledger_selected_work' \) \), '_card' \) \)\]","[GetPlayer.MakeScope.Var( 'kehillah_ledger_card' )]",s); stat['card','ledger']+=n
    s=handed(s)
    if s!=o:
        tot+=1; print(f,len(o),'->',len(s))
        if WRITE: open(f,'wb').write((b'\xef\xbb\xbf' if raw.startswith(b'\xef\xbb\xbf') else b'')+(s.replace('\n','\r\n') if crlf else s).encode())
if VERBOSE:
    for k,n in sorted(stat.items(),key=str): print(n,*k)
    print('NOT ABOUT A BOOK, LEFT AS THEY ARE')
    for x,n in collections.Counter(left).most_common(): print(n,*x)
# Texts that a rule beside them keeps for the catalogue's works: a written book has its own text
# (kehillah_library.0004.about_written), or is offered as a commentary only (kehillah_study_guidance_commentary_desc).
GUARDED=('kehillah_commission_work_loc','kehillah_study_guidance_book')
bad=[x for x in left if x[0].endswith('?') and not (x[1].startswith('kehillah_lib_desc_ ') and any(f"'{g}'" in x[1] for g in GUARDED))]
assert not bad,bad
if CHECK and tot: sys.exit(f'{tot} windows are not converted: run this without --check')
