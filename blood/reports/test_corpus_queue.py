import copy
import json
import unittest
from corpus_queue import make_queue, sha

def fixture():
    rows = [
        [{"path":"A.java","text":"class A { void f() { log(\"KeyMapping\"); }}"}],
        [{"path":"B.java","text":"import net.minecraft.client.KeyMapping; class B { KeyMapping k; }"}],
        [{"path":"C.java","text":"@Mixin(X.class) class C {}"}],
        [{"path":"D.java","text":"class D {}"}],
        [{"path":"E.java","text":"class E {} // KeyMapping"}],
    ]
    raw = ("\n".join(json.dumps(x) for x in rows + [rows[0]])+"\n").encode()
    report = []
    for i, src in enumerate(rows):
        report.append({"input_sha256":sha(json.dumps(src,sort_keys=True).encode()),
                       "files":1,"status":[0,0,0],"current_exact":i==3,
                       "original_converted":[2,5,0,0,0][i],"current_converted":[0,1,0,0,0][i],
                       "original_class_files":[0,0,1,0,0][i],"current_class_files":[0,0,0,0,0][i]})
    receipt = {"capture_sha256":sha(raw),"input_count":5,"replayed":5,"current_exact":1,"rows":report}
    return raw, receipt

class QueueTests(unittest.TestCase):
    def test_dedup_and_positive_deficit_order(self):
        raw,r=fixture(); q=make_queue(raw,r,1)
        self.assertEqual(q["unique_capture_count"],5)
        self.assertEqual(q["review_candidates"],4)
        self.assertEqual(q["excluded"],{"exact":1})
        self.assertEqual(q["lanes"],{"classes-or-other":1,"keys":1,"mixin":1,"projection-review":1})
        self.assertEqual(q["packets"][0]["lane"],"keys")
        self.assertEqual(q["packets"][0]["inputs"][0]["import_count"],1)
        self.assertEqual(q["packets"][1]["lane"],"classes-or-other")
        self.assertEqual(q["packets"][-1]["lane"],"projection-review")
        self.assertEqual(q,make_queue(raw,r,1))
    def test_mask_comments_and_literals(self):
        raw,r=fixture(); q=make_queue(raw,r)
        candidates=[i for p in q["packets"] for i in p["inputs"]]
        for row in candidates:
            if row["files"] in [["A.java"],["E.java"]]:
                self.assertNotIn("keys",row["lexical_tags"])
    def test_stale_receipt(self):
        raw,r=fixture()
        with self.assertRaisesRegex(ValueError,"SHA256"):make_queue(raw+b" ",r)
    def test_duplicate_receipt(self):
        raw,r=fixture();r["rows"][1]=copy.deepcopy(r["rows"][0])
        with self.assertRaisesRegex(ValueError,"duplicate input"):make_queue(raw,r)
    def test_unknown_hash(self):
        raw,r=fixture();r["rows"][1]["input_sha256"]="0"*64
        with self.assertRaisesRegex(ValueError,"unknown"):make_queue(raw,r)
    def test_inconsistent_counts(self):
        raw,r=fixture();r["current_exact"]=0
        with self.assertRaisesRegex(ValueError,"exact count"):make_queue(raw,r)
    def test_invalid_counts(self):
        raw,r=fixture();r["rows"][0]["current_converted"]=-1
        with self.assertRaisesRegex(ValueError,"invalid native"):make_queue(raw,r)
    def test_unreported_and_failure(self):
        raw,r=fixture();r["rows"].pop();r["replayed"]=4
        r["rows"][0]["status"]=[0,1,1]
        q=make_queue(raw,r)
        self.assertEqual(len(q["unreported_hashes"]),1)
        self.assertEqual(q["excluded"]["failure_or_non_json"],1)
    def test_unsafe_source_paths(self):
        raw,r=fixture();bad=b'[{"path":"../A.java","text":"class A {}"}]'
        r["capture_sha256"]=sha(bad)
        with self.assertRaisesRegex(ValueError,"unsafe source"):make_queue(bad,r)
    def test_invalid_limit(self):
        raw,r=fixture()
        for n in (0,129):
            with self.assertRaisesRegex(ValueError,"limit"):make_queue(raw,r,n)

if __name__=="__main__": unittest.main()
