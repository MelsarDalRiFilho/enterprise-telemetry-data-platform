"""Offline deterministic sample data. Run from any directory."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
import csv, json, random, uuid
ROOT=Path(__file__).resolve().parents[1]
F=ROOT/'fixtures'
def iso(dt): return dt.isoformat().replace('+00:00','Z')
def uid(s): return str(uuid.uuid5(uuid.NAMESPACE_URL,'enterprise-telemetry-data-platform:'+s))
def write_csv(path, rows):
    with path.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
def generate():
    F.mkdir(exist_ok=True)
    r=random.Random(42)
    base=datetime(2026,1,1,tzinfo=timezone.utc)
    raw=[]; assets=[]; maintenance=[]
    for t in ('tenant-a','tenant-b'):
        for j in range(2):
            asset=f'asset-{j+1:02d}'; device=f'device-{j+1:02d}'
            assets.append(dict(tenant_id=t,asset_id=asset,device_id=device,model='M1',customer_id=f'{t}-customer',valid_from=iso(base-timedelta(days=30)),valid_to=''))
            maintenance.append(dict(tenant_id=t,order_id=f'order-{j+1}',asset_id=asset,opened_at=iso(base+timedelta(days=1)),closed_at=iso(base+timedelta(days=2)),component='cooling',cost_brl='125.00',failure=int(j==0)))
            for k in range(60):
                time=base+timedelta(seconds=k*10)
                payload=dict(event_id=uid(f'{t}/{device}/{k}'),schema_version='1.0',tenant_id=t,device_id=device,asset_id=asset,event_type='telemetry',event_time=iso(time),boot_id=uid(f'{t}/{device}/boot'),sequence_number=k,location={'latitude':-25.0+j*.001,'longitude':-49.0+k*.0001},measurements={'speed_kmh':round(r.uniform(20,70),2),'engine_rpm':r.randint(800,2300),'temperature_c':round(r.uniform(80,95) if not (j==0 and 30<=k<35) else 110+r.random(),2),'battery_voltage':round(r.uniform(24,28),2),'odometer_km':round(1000+k*.1,2)})
                arrival=time+timedelta(seconds=180 if k==10 else 1)
                raw.append({'payload':payload,'ingestion_time':iso(arrival),'trusted_topic':f'etdp/{t}/{device}/telemetry','record_ref':f'fixture-{len(raw):04}'})
    # duplicate one payload (different receipt); invalid distinct event; cross-tenant mismatch
    dup=json.loads(json.dumps(raw[0])); dup['record_ref']='fixture-duplicate'; dup['ingestion_time']=iso(base+timedelta(seconds=2)); raw.append(dup)
    invalid=json.loads(json.dumps(raw[1])); invalid['payload']['event_id']=uid('invalid'); invalid['payload']['measurements']['speed_kmh']=-1; invalid['record_ref']='fixture-invalid'; raw.append(invalid)
    mismatch=json.loads(json.dumps(raw[2])); mismatch['payload']['event_id']=uid('mismatch'); mismatch['trusted_topic']='etdp/tenant-b/device-01/telemetry'; mismatch['record_ref']='fixture-mismatch'; raw.append(mismatch)
    raw.sort(key=lambda e:(e['ingestion_time'],e['record_ref']))
    (F/'telemetry.jsonl').write_text(''.join(json.dumps(x,sort_keys=True)+'\n' for x in raw),encoding='utf-8')
    write_csv(F/'assets.csv',assets); write_csv(F/'maintenance.csv',maintenance)
    expected={'raw_records':243,'valid_unique':240,'duplicates':1,'quarantine_invalid':1,'quarantine_identity':1,'late_valid_unique':4,'tenants':2,'assets':4,'maintenance_total_brl':'500.00'}
    (F/'expected.json').write_text(json.dumps(expected,indent=2)+'\n')
    print('Generated',len(raw),'raw records; 240 unique valid, 1 duplicate, 2 rejected.')
if __name__=='__main__': generate()
