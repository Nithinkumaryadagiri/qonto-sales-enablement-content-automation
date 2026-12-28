def workflow(items):
    out=[]
    for i in items:
        issues=[]
        if not i.get('source'): issues.append('missing_source')
        if i.get('claim') and not i.get('approved_claim'): issues.append('unapproved_claim')
        out.append({'title':i['title'],'market':i['market'],'issues':issues,'status':'blocked' if issues else 'ready_for_review'})
    return {'items':out,'ready':sum(x['status']=='ready_for_review' for x in out),'blocked':sum(x['status']=='blocked' for x in out)}
def demo(): return workflow([{'title':'Credit deck FR','market':'FR','source':'product notes','claim':'fast decisions','approved_claim':True},{'title':'Banking one pager DE','market':'DE','claim':'best bank'}])

if __name__=='__main__':
    print(demo())
