"""Offline World Bank WDI current-account snapshot; retrieved 2026-12-10.
Indicators BN.CAB.XOKA.GD.ZS and BN.CAB.XOKA.CD are licensed CC BY 4.0.
Parse JSON decimal values exactly and preserve their precision in CSV output.
"""
from pathlib import Path
from decimal import Decimal
import csv
import hashlib
import json

ROOT=Path(__file__).resolve().parent
manifest=json.loads((ROOT/'archive/manifest.json').read_text())
for entry in manifest:
    raw=(ROOT/'archive'/entry['file']).read_bytes()
    assert len(raw)==entry['bytes'],f"Byte count changed: {entry['file']}"
    assert hashlib.sha256(raw).hexdigest()==entry['sha256'],f"Checksum changed: {entry['file']}"
for filename,checksum in [('percent-gdp.json','5f5096d5ffc636be3c98420e987315cda875431da376ea997b49985ba7a0593e'),('current-usd.json','b3fba233457a02872270c863082184920675066f2542aaa03c508bd36caa0200')]:
    assert hashlib.sha256((ROOT/'archive'/filename).read_bytes()).hexdigest()==checksum,'Frozen indicator source changed; independently review a new snapshot'
def response(filename,expected):
    data=json.loads((ROOT/'archive'/filename).read_text(),parse_float=Decimal)
    assert isinstance(data,list) and len(data)==2 and isinstance(data[1],list),'Unexpected API/error payload'
    metadata,rows=data
    assert int(metadata['page'])==1 and int(metadata['pages'])==1,'Incomplete pagination'
    assert int(metadata['total'])==len(rows)==expected,'API total differs from archive'
    assert int(metadata['per_page'])>=len(rows)
    return metadata,rows
_,catalogue=response('economies.json',296)
by_iso2={}
for economy in catalogue:
    code=economy['iso2Code'];assert code and code not in by_iso2
    by_iso2[code]=economy
assert sum(e['region']['id']=='NA' for e in catalogue)==79
specs=[('percent-gdp.json','BN.CAB.XOKA.GD.ZS','percent_gdp','indicator-percent.json'),('current-usd.json','BN.CAB.XOKA.CD','current_usd','indicator-usd.json')]
metrics={};versions=[]
for filename,indicator,field,metadata_filename in specs:
    _,definitions=response(metadata_filename,1)
    assert definitions[0]['id']==indicator and definitions[0]['source']['id']=='2'
    metadata,source_rows=response(filename,17556)
    assert metadata['sourceid']=='2';versions.append(metadata['lastupdated'])
    values={}
    for r in source_rows:
        assert r['indicator']['id']==indicator and r['indicator']['value']==definitions[0]['name'],'Indicator meaning changed'
        code=r['country']['id'];assert code in by_iso2,'Country catalogue orphan'
        economy=by_iso2[code]
        assert r['country']['value'].strip()==economy['name'].strip(),'Economy name disagrees with catalogue'
        assert r['unit']=='' and r['obs_status']=='','New unit or observation-status metadata requires review'
        year=int(r['date']);assert str(year)==r['date'] and 1960<=year<=2025
        value=r['value'];assert value is None or (isinstance(value,(int,Decimal)) and not isinstance(value,bool) and (not isinstance(value,Decimal) or value.is_finite()))
        key=(code,year);assert key not in values,'Duplicate economy/year'
        if economy['region']['id']!='NA':assert r['countryiso3code']==economy['id'],'Economy code disagreement'
        values[key]=value
    assert len({key[0] for key in values})==266
    for code in {key[0] for key in values}:assert {year for country,year in values if country==code}==set(range(1960,2026))
    metrics[field]=values
assert versions==['2026-11-11','2026-11-11'],'Indicator snapshots differ'
assert set(metrics['percent_gdp'])==set(metrics['current_usd']),'Indicator key sets differ'
rows=[]
for code,year in sorted(metrics['percent_gdp']):
    economy=by_iso2[code]
    if economy['region']['id']=='NA':continue
    percent=metrics['percent_gdp'][(code,year)];usd=metrics['current_usd'][(code,year)]
    if percent is None and usd is None:continue
    rows.append({'country_code':economy['id'],'year':year,'percent_gdp':percent if percent is not None else '', 'current_usd':usd if usd is not None else ''})
rows.sort(key=lambda r:(r['country_code'],r['year']))
assert len(rows)==7842 and len({(r['country_code'],r['year']) for r in rows})==7842
assert sum(r['percent_gdp']=='' for r in rows)==69 and sum(r['current_usd']=='' for r in rows)==0
used={r['country_code'] for r in rows};assert len(used)==200
metadata=[]
for economy in catalogue:
    if economy['id'] not in used:continue
    assert economy['region']['id']!='NA'
    observations=[r for r in rows if r['country_code']==economy['id']]
    metadata.append({'country_code':economy['id'],'country_code_2':economy['iso2Code'],'economy_name':economy['name'].strip(),'region_code':economy['region']['id'],'region_name':economy['region']['value'].strip(),'income_level_code':economy['incomeLevel']['id'],'income_level_name':economy['incomeLevel']['value'].strip(),'first_year':min(r['year'] for r in observations),'last_year':max(r['year'] for r in observations),'observation_count':len(observations)})
metadata.sort(key=lambda r:r['country_code']);assert len(metadata)==200
by_key={(r['country_code'],r['year']):r for r in rows}
for code,year,percent,usd in [('USA',1970,'0.244106277537657','2620000000'),('USA',2025,'-3.8254126624569','-1177068000000'),('CHN',2025,'3.76972243689338','735021965565.35'),('DEU',2025,'4.44736378284623','224632916868.02'),('JPN',2025,'4.86496093471918','215768947339.997')]:
    assert by_key[(code,year)]['percent_gdp']==Decimal(percent) and by_key[(code,year)]['current_usd']==Decimal(usd),f'Source anchor {code} {year}'
(ROOT/'data').mkdir(exist_ok=True)
def write_csv(filename,data):
    with (ROOT/'data'/filename).open('w',newline='',encoding='utf-8') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(data[0]),lineterminator='\n');writer.writeheader();writer.writerows(data)
write_csv('annual.csv',rows);write_csv('economies.csv',metadata)
print(json.dumps({'observations':len(rows),'economies':len(metadata),'years':[min(r['year'] for r in rows),max(r['year'] for r in rows)],'missing_percent_gdp':69,'missing_current_usd':0,'selected_2025':[by_key[(code,2025)] for code in ['USA','CHN','DEU','JPN']]},default=str,indent=2))
