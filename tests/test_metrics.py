import subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from metrics import all_metrics

def test_sanity():
    m = all_metrics()
    assert 0 < m["leakage"]["recovery_rate"] < 100
    assert m["regional_sales"]["attainment"] > 0
    assert m["rfm"]["customers"] == 1000
    assert len(m["forecast"]["seasonality"]) == 12

def test_readmes_match_data():
    root = Path(__file__).resolve().parents[1]
    r = subprocess.run([sys.executable, str(root / "tools" / "check_readmes.py")], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout
