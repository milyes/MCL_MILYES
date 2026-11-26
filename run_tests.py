import sys, os, traceback
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "tests"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))
import importlib.util
total = passed = failed = 0
failed_list = []
for fname in sorted(os.listdir("tests")):
    if not fname.startswith("test_") or not fname.endswith(".py"):
        continue
    path = os.path.join("tests", fname)
    spec = importlib.util.spec_from_file_location(fname[:-3], path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except Exception as e:
        print(f"IMPORT FAIL {fname}: {e}")
        continue
    for name in sorted(dir(mod)):
        if not name.startswith("test_"):
            continue
        total += 1
        try:
            getattr(mod, name)()
            passed += 1
            print(f"PASS {fname}::{name}")
        except Exception:
            failed += 1
            failed_list.append(f"{fname}::{name}")
            print(f"FAIL {fname}::{name}")
            traceback.print_exc()
print(f"\nTOTAL={total} PASS={passed} FAIL={failed}")
if failed_list:
    print("FAILED:")
    for f in failed_list:
        print(f" - {f}")
