import unittest,csv,json
from pathlib import Path
from datetime import datetime
from decimal import Decimal
F=Path(__file__).resolve().parents[1]/'fixtures'

def parse_utc(value):
    # Python 3.10 needs the explicit UTC offset for RFC 3339 timestamps.
    return datetime.fromisoformat(value.replace('Z', '+00:00'))

class FixtureTest(unittest.TestCase):
    def test_counts(self):
        raw=[json.loads(line) for line in (F/'telemetry.jsonl').read_text().splitlines()]
        ex=json.loads((F/'expected.json').read_text())
        seen=set(); dup=late=invalid=mismatch=0
        for r in raw:
            p=r['payload']; k=(p['tenant_id'],p['event_id'])
            if r['trusted_topic']!=f"etdp/{p['tenant_id']}/{p['device_id']}/telemetry":
                mismatch+=1; continue
            if not 0<=p['measurements']['speed_kmh']<=160:
                invalid+=1; continue
            if k in seen: dup+=1; continue
            seen.add(k)
            if (parse_utc(r['ingestion_time'])-parse_utc(p['event_time'])).total_seconds()>120: late+=1
        self.assertEqual((len(raw),len(seen),dup,invalid,mismatch,late),(ex['raw_records'],ex['valid_unique'],ex['duplicates'],ex['quarantine_invalid'],ex['quarantine_identity'],ex['late_valid_unique']))
    def test_corporate(self):
        with (F/'assets.csv').open() as f: assets=list(csv.DictReader(f))
        with (F/'maintenance.csv').open() as f: maint=list(csv.DictReader(f))
        self.assertEqual(len({(a['tenant_id'],a['asset_id']) for a in assets}),4)
        self.assertEqual(sum(Decimal(x['cost_brl']) for x in maint),Decimal('500.00'))
if __name__=='__main__': unittest.main()
