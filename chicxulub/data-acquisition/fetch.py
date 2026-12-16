"""Bounded, source-attributed public data acquisition. No downloaded code executed."""
import csv, gzip, hashlib, io, json, pathlib, re, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor

root=pathlib.Path(__file__).resolve().parent
out=root/"original"; out.mkdir(exist_ok=True)
MB=1_000_000
def get(url, limit):
    req=urllib.request.Request(url,headers={"User-Agent":"SavageScience-research/1.0"})
    with urllib.request.urlopen(req,timeout=35) as r:
        b=r.read(limit+1)
        if len(b)>limit: raise ValueError("size cap exceeded")
        return b
def save(name,b):
    p=out/name
    if p.exists() and p.read_bytes()!=b: raise ValueError("existing bytes differ: "+name)
    p.write_bytes(b)
    return {"file":name,"bytes":len(b),"sha256":hashlib.sha256(b).hexdigest()}
def table(num,name,title,license):
    url="https://doi.pangaea.de/10.1594/PANGAEA."+num+"?format=textfile"
    b=get(url,4*MB); s=b.decode("utf-8-sig")
    if "PANGAEA."+num not in s or "\t" not in s or re.search(r"<html",s[:1000],re.I): raise ValueError("not expected PANGAEA table")
    # Native textfile contains a /* metadata */ header. Preserve all bytes.
    if not re.search(r"Creative Commons Attribution|CC-BY|CC BY",s.split("*/",1)[0],re.I) or re.search(r"CC[- ]BY[- ](?:NC|ND)|noncommercial|no derivatives",s.split("*/",1)[0],re.I): raise ValueError("license not confirmed as unrestricted attribution")
    if "*/" not in s: raise ValueError("metadata header missing")
    rows=list(csv.reader(io.StringIO(s.split("*/",1)[1].strip("\r\n")),delimiter="\t"))
    if len(rows)<2 or len(rows[0])<2: raise ValueError("empty data")
    return dict(save(name,b),source=url,title=title,license=license,rows=len(rows)-1,columns=len(rows[0]),status="acquired",validation="DOI, tabular structure; local SHA256; scientific QA pending")
def paleo():
    name="Scotese_Wright_2018_Maps_1-88_1degX1deg_PaleoDEMS_nc.zip"
    url="https://zenodo.org/records/5460860/files/"+name+"?download=1"
    b=get(url,12*MB)
    if hashlib.md5(b).hexdigest()!="77147998623ab039d86ff3e0b5e40344": raise ValueError("publisher MD5 mismatch")
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        names=[x.filename for x in z.infolist() if not x.is_dir()]
        if not names or sum(x.file_size for x in z.infolist())>150*MB: raise ValueError("archive bounds")
        if z.testzip() is not None: raise ValueError("zip CRC error")
    return dict(save(name,b),source=url,title="Scotese & Wright 2018 PaleoDEMs v2",doi="10.5281/zenodo.5460860",license="CC BY 4.0",members=names,status="acquired",validation="publisher MD5 and zip CRC; coordinate/datum audit pending")
def climate():
    url="https://hs.pangaea.de/model/Tabor-etal_2019/cntl_mon_30yr.nc.gz"
    b=get(url,10*MB)
    with gzip.GzipFile(fileobj=io.BytesIO(b)) as f: nc=f.read(12*MB+1)
    if len(nc)>12*MB or not nc.startswith((b"CDF\x01",b"CDF\x02",b"CDF\x05",b"\x89HDF\r\n\x1a\n")): raise ValueError("not bounded netCDF")
    return dict(save("cntl_mon_30yr.nc.gz",b),source=url,title="Tabor et al. 2019 Maastrichtian control",doi="10.1594/PANGAEA.909529",license="CC BY 4.0",uncompressed_bytes=len(nc),status="acquired",validation="gzip CRC and netCDF magic; variables not audited")
def sulfur():
    url="https://api.figshare.com/v2/articles/27088147"
    a=json.loads(get(url,MB))
    if not str(a.get("doi","")).startswith("10.6084/m9.figshare.27088147"): raise ValueError("article DOI mismatch")
    lic=a.get("license",{}).get("name","")
    if lic not in ("CC BY 4.0","CC BY","CC0","CC0 1.0","CC BY 3.0"): raise ValueError("redistribution license requires review: "+lic)
    files=a.get("files",[])
    if not files or sum(f["size"] for f in files)>8*MB: raise ValueError("figshare size cap")
    results=[]
    for f in files:
        n=pathlib.Path(f["name"]).name
        if not n.lower().endswith((".csv",".tsv",".txt",".xlsx",".xls",".zip",".pdf")): raise ValueError("unexpected extension")
        b=get(f["downloadUrl"],8*MB)
        if len(b)!=f["size"] or hashlib.md5(b).hexdigest()!=f.get("computed_md5",f.get("supplied_md5")): raise ValueError("figshare integrity mismatch")
        results.append(save("sulfur-"+str(f["id"])+"-"+n,b))
    return {"status":"acquired","source":url,"title":a["title"],"license":lic,"doi":a["doi"],"files":results,"validation":"publisher size and MD5"}
def metadata(name,url):
    b=get(url,2*MB); j=json.loads(b)
    # Manifest only: do not assert numerical assets acquired.
    return dict(save(name,json.dumps(j,indent=2).encode()+b"\n"),source=url,status="metadata_only")
jobs={
"mad":lambda:table("883480","iodp-mad.tab","IODP Expedition 364 Scientists (2017): Moisture and density (MAD) measured on IODP Hole 364-M0077A","CC BY 3.0"),
"stratigraphy":lambda:table("883308","iodp-lithostratigraphy.tab","IODP Expedition 364 Scientists (2017): Lithostratigraphic units of IODP Hole 364-M0077A","CC BY 3.0"),
"foraminifera":lambda:table("886115","iodp-foraminifera.tab","IODP Expedition 364 Scientists (2018): Foraminifers of IODP Hole 364-M0077A","license in original metadata; verify before redistribution"),
"mineralogy":lambda:table("883379","iodp-mineralogy.tab","IODP Expedition 364 Scientists (2017): Abundance of minerals in rocks of the lower peak ring","license in original metadata; verify before redistribution"),
"isotopes":lambda:table("912752","iodp-isotopes.tab","Bralower (2026): Isotope data from samples of IODP Hole 364-M0077A; publisher notes lack of author final approval","CC BY 4.0"),
"paleodem":paleo,"climate_control":climate,"sulfur":sulfur,
"tsunami_manifest":lambda:metadata("range-manifest.json","https://dataverse.harvard.edu/api/datasets/:persistentId/?persistentId=doi%3A10.7910%2FDVN%2FGWOFIO"),
"dust_manifest":lambda:metadata("senel-osf-providers.json","https://api.osf.io/v2/nodes/2cdqg/files/"),
"ecosystem_manifest":lambda:metadata("ying-zenodo-manifest.json","https://zenodo.org/api/records/17742290"),
}
def run(item):
    k,f=item
    try: return k,f()
    except Exception as e: return k,{"status":"failed","error":str(e)[:500]}
if __name__=="__main__":
    with ThreadPoolExecutor(max_workers=4) as pool: result=dict(pool.map(run,jobs.items()))
    (out/"acquisition-results.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({k:v["status"] for k,v in result.items()},indent=2))
