import math,statistics
def summarize(d):
    xs=d["samples_ns"]; deadline=d["deadline_ns"]
    if not isinstance(xs,list) or not 1<=len(xs)<=100000 or any(type(x) is not int or not 0<=x<=10**15 for x in xs): raise ValueError("bounded nonnegative integer samples required")
    if type(deadline) is not int or deadline<=0: raise ValueError("positive deadline required")
    xs=sorted(xs); n=len(xs)
    return {"count":n,"p50_ns":statistics.median(xs),"p99_ns":xs[math.ceil(.99*n)-1],"max_ns":xs[-1],"jitter_stdev_ns":statistics.pstdev(xs),"deadline_misses":sum(x>deadline for x in xs),"deadline_ns":deadline,"target":d.get("target","unspecified")}
