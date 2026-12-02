import csv, sys, json, re, collections
csv.field_size_limit(sys.maxsize)
CUR=['USD','EUR','INR','BGN','CZK','DKK','HUF','PLN','RON','SEK','GBP','NZD','ILS','AUD','TWD','BRL','ARS','ZAR','CLP','MXN']
def num(s):
    s=s.strip().lower().replace(',','')
    m={'k':1e3,'m':1e6,'b':1e9}
    if s and s[-1] in m: return float(s[:-1])*m[s[-1]]
    return float(s)
def impr(s):
    s=s.strip()
    if not s: return None
    t=s.replace('≤','<=').replace('≥','>=')
    try:
        if t.startswith('<='): return (0.0, num(t[2:]))
        if t.startswith('>='): v=num(t[2:]); return (v, v)
        if t.startswith('>'):  v=num(t[1:]); return (v, v)
        if t.startswith('<'):  return (0.0, num(t[1:]))
        a,b=t.split('-'); return (num(a), num(b))
    except Exception: return None
RCUR={'US':'USD','IN':'INR','AR':'ARS','AU':'AUD','BR':'BRL','GB':'GBP','MX':'MXN','IL':'ILS','NZ':'NZD','CL':'CLP','TW':'TWD','ZA':'ZAR','EU':'EUR'}
agg=collections.defaultdict(lambda:[0,0.0,0.0,0.0,0.0,0,0,0,0,0])
buckets=collections.Counter(); bad=0
with open(sys.argv[1], newline='', encoding='utf-8') as f:
    r=csv.reader(f); h=next(r); ix={k:i for i,k in enumerate(h)}
    NEED=ix["Spend_Range_Max_MXN"]+1
    cmin={c:ix["Spend_Range_Min_"+c] for c in CUR}; cmax={c:ix['Spend_Range_Max_'+c] for c in CUR}
    for n,row in enumerate(r):
        if len(row)<NEED: bad+=1; continue
        reg=row[ix['Regions']].split(',')[0].strip()
        cur=RCUR.get(reg)
        if cur is None: bad+=1; continue
        smin=float(row[cmin[cur]] or 0); smax=float(row[cmax[cur]] or 0)
        im=impr(row[ix['Impressions']]); buckets[row[ix['Impressions']]]+=1
        key=(reg, cur, row[ix['Ad_Type']], row[ix['Date_Range_Start']][:7])
        a=agg[key]; a[0]+=1; a[1]+=smin; a[2]+=smax
        if im: a[3]+=im[0]; a[4]+=im[1]
        else: a[9]+=1
        a[5]+= 1 if row[ix['Age_Targeting']].strip() else 0
        a[6]+= 1 if row[ix['Gender_Targeting']].strip() else 0
        a[7]+= 1 if row[ix['Geo_Targeting_Included']].strip() else 0
        try: a[8]+=int(row[ix['Num_of_Days']] or 0)
        except: pass
        if n%300000==0: print('rows',n,file=sys.stderr,flush=True)
out=[[k[0],k[1],k[2],k[3]]+[round(x,1) if isinstance(x,float) else x for x in v] for k,v in agg.items()]
json.dump({'cols':['region','cur','ad_type','month','ads','spend_min','spend_max','impr_min','impr_max','age_t','gender_t','geo_t','days','impr_unknown'],'rows':out,'bad':bad,'buckets':buckets.most_common(40)},open(sys.argv[2],'w'))
print('groups',len(out),'bad',bad); print(buckets.most_common(25))
