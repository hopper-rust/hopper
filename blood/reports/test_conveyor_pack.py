#!/usr/bin/env python3
"""Exercise reviewed private-index packaging without changing the real repository."""
import importlib.util, json, os, pathlib, subprocess, tempfile, unittest

spec=importlib.util.spec_from_file_location("conveyor",pathlib.Path(__file__).with_name("conveyor.py"))
conveyor=importlib.util.module_from_spec(spec);spec.loader.exec_module(conveyor)

class Pack(unittest.TestCase):
    def test_private_index_exact_and_binary(self):
        old_root,old_here=conveyor.ROOT,conveyor.HERE
        with tempfile.TemporaryDirectory() as tmp:
            root=pathlib.Path(tmp)/"repo";root.mkdir()
            def git(*args,env=None):return subprocess.check_output(["git","-C",str(root),*args],env=env,stderr=subprocess.DEVNULL).decode().strip()
            git("init");git("config","user.email","example@example.invalid");git("config","user.name","Fixture")
            (root/"blood").mkdir()
            (root/"blood/a.txt").write_text("old\n")
            (root/"blood/unrelated.txt").write_text("old\n")
            (root/"outside.txt").write_text("outside\n")
            git("add",".");git("commit","-m","base")
            (root/"blood/a.txt").write_text("new Ω\n")
            (root/"blood/unrelated.txt").write_text("unrelated staged work\n")
            git("add","blood/unrelated.txt")
            (root/"blood/b.bin").write_bytes(b"\x00\xff\x01")
            real_before=git("write-tree")
            listfile=pathlib.Path(tmp)/"reviewed.txt"
            listfile.write_text("blood/a.txt\nblood/b.bin\n")
            try:
                conveyor.ROOT=root;conveyor.HERE=root/"blood"
                out=pathlib.Path(tmp)/"pack"
                result=conveyor.pack_reviewed_worktree(out,240000,listfile)
                self.assertEqual(result["changed_files"],["blood/a.txt","blood/b.bin"])
                self.assertEqual(result["binary_blobs"],1)
                self.assertEqual(git("write-tree"),real_before)
                expected_env=os.environ|{"GIT_INDEX_FILE":str(pathlib.Path(tmp)/"expected-index")}
                git("read-tree","HEAD",env=expected_env)
                git("add","blood/a.txt","blood/b.bin",env=expected_env)
                self.assertEqual(git("write-tree",env=expected_env),result["expected_index_tree"])
                entries=json.loads((out/"000.json").read_text());self.assertEqual(entries[0]["content"],"new Ω\n")
                binary=json.loads((out/"binaries.json").read_text())[0]
                self.assertEqual((out/binary["file"]).read_bytes(),b"\x00\xff\x01")
                for i,bad in enumerate(("outside.txt\n","blood/a.txt\nblood/a.txt\n","blood/../outside.txt\n")):
                    listfile.write_text(bad)
                    with self.assertRaises(ValueError):conveyor.pack_reviewed_worktree(pathlib.Path(tmp)/f"bad{i}",240000,listfile)
                    self.assertEqual(git("write-tree"),real_before)
            finally:
                conveyor.ROOT,conveyor.HERE=old_root,old_here

if __name__=="__main__":unittest.main()
