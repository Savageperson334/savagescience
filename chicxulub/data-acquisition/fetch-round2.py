"""Selective second acquisition, only small verified data; no downloaded code execution."""
from fetch import get, save, metadata, out, MB
import hashlib,json,pathlib,re
from concurrent.futures import ThreadPoolExecutor
def range_small():
    m=json.loads((out/"range-manifest.json").read_text())["data"]["latestVersion"]
    if m["license"]["rightsIdentifier"]!="CC0-1.0": raise ValueError("license needs review")
    wanted={"asteroid.inp","material.inp","README_MOM6_RESULTS","SI_Fig4_data.mat"}
    results=[]
    for item in m["files"]:
        f=item["dataFile"]; name=f["filename"]
        if name not in wanted: continue
        if item["restricted"] or f["filesize"]>100000: raise ValueError("restricted or oversized")
        u="https://dataverse.harvard.edu/api/access/datafile/"+str(f["id"])
        b=get(u,100000)
        if len(b)!=f["filesize"] or hashlib.md5(b).hexdigest()!=f["checksum"]["value"]: raise ValueError("size/hash mismatch "+name)
        results.append(dict(save("range-"+name,b),source=u))
    if len(results)!=len(wanted): raise ValueError("missing target")
    return {"status":"acquired","files":results,"doi":"10.7910/DVN/GWOFIO","license":"CC0 1.0","title":"Range et al. 2022 original tsunami input and supplemental files"}
def ying_readme():
    m=json.loads((out/"ying-zenodo-manifest.json").read_text())
    if m["metadata"]["license"]["id"]!="cc-by-4.0": raise ValueError("license needs review")
    f=next(f for f in m["files"] if f["key"]=="README.md")
    b=get(f["links"]["self"],100000)
    if len(b)!=f["size"] or "md5:"+hashlib.md5(b).hexdigest()!=f["checksum"]: raise ValueError("size/hash mismatch")
    return dict(save("ying-README.md",b),status="acquired",source=f["links"]["self"],license="CC BY 4.0",doi="10.5281/zenodo.17742290")
def figshare_meta():
    u="https://api.figshare.com/v2/articles/27088147"
    a=json.loads(get(u,MB))
    if not str(a.get("doi","")).startswith("10.6084/m9.figshare.27088147"): raise ValueError("wrong DOI")
    m=save("sulfur-figshare-manifest.json",json.dumps(a,indent=2).encode()+b"\n")
    lic=a.get("license") or {}; name=lic.get("name") or ""; url=lic.get("url") or ""
    if not (name in ("CC BY 4.0","CC BY","CC0","CC0 1.0","CC BY 3.0") or re.match(r"https?://creativecommons.org/(?:licenses/by/(?:3.0|4.0)|publicdomain/zero/1.0)/?$",url)):
        return dict(m,status="metadata_only",source=u,reason="explicit permissive license not verified",license=lic)
    results=[]
    for f in a.get("files",[]):
        n=pathlib.Path(f["name"]).name
        if f["size"]>4*MB or not n.lower().endswith((".csv",".tsv",".txt",".xlsx",".xls",".zip",".pdf")): continue
        b=get(f["downloadUrl"],4*MB)
        digest=f.get("computed_md5") or f.get("supplied_md5")
        if len(b)!=f["size"] or not digest or hashlib.md5(b).hexdigest()!=digest: raise ValueError("file integrity mismatch")
        results.append(save("sulfur-"+str(f["id"])+"-"+n,b))
    return dict(m,status="acquired" if results else "metadata_only",files=results,source=u,doi=a["doi"],license=lic)
def osf_listing():
    u="https://api.osf.io/v2/nodes/2cdqg/files/osfstorage/"
    b=get(u,2*MB); a=json.loads(b)
    return dict(save("senel-osf-files.json",json.dumps(a,indent=2).encode()+b"\n"),status="metadata_only",source=u)
jobs={"range_small":range_small,"ying_readme":ying_readme,"sulfur_retry":figshare_meta,"senel_files":osf_listing}
def run(item):
    k,f=item
    try:return k,f()
    except Exception as e:return k,{"status":"failed","error":str(e)[:500]}
if __name__=="__main__":
    with ThreadPoolExecutor(max_workers=4) as pool: result=dict(pool.map(run,jobs.items()))
    (out/"acquisition-round2.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({k:v["status"] for k,v in result.items()},indent=2))
