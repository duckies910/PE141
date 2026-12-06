import re
def setrev(out,revsum,entries):
    """entries: [(n,desc),...] newest first"""
    cur=entries[0][0]
    li=''.join('<li><b>rev.%d</b>%s</li>'%(n,d) for n,d in entries)
    blk='<!--REV--><details class="revlog"><summary>개정 이력 — 지금 보는 판은 rev.%d (%s)</summary><ol>%s</ol></details><!--/REV-->'%(cur,revsum,li)
    out2,k=re.subn(r'<!--REV-->.*?<!--/REV-->',lambda m:blk,out,flags=re.S)
    assert k==1,k
    return out2
