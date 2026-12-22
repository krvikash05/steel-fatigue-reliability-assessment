"""Verify the revised Streamlit interface without training or editing artifacts."""

import json
import math
import os
import platform
import resource
from pathlib import Path

from streamlit.testing.v1 import AppTest

assert platform.python_version() == "3.12.10"
app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / "app_revised.py"), default_timeout=90).run()
assert not app.exception, [x.message for x in app.exception]
assert not app.error, [x.value for x in app.error]
assert len(app.text_input) == 21


def click(label):
    next(b for b in app.button if b.label == label).click().run()
    assert not app.exception, [x.message for x in app.exception]


checks = []
for regime, expected, warned in [
    ("TH + T", 519.75, False),
    ("C + D + T", 1022.07, True),
    ("None of four", 244.80, True),
]:
    app.selectbox[0].select(regime).run()
    click("Load reference example")
    click("Predict fatigue strength")
    run = app.session_state["last_prediction_run"]
    prediction = run["prediction"]
    assert prediction["prediction_generated"]
    assert math.isclose(prediction["prediction_mpa"], expected, abs_tol=0.01)
    assert prediction["prediction_status"] == (
        "predicted_with_warnings" if warned else "predicted"
    )
    assert run["explanation_error"] is None
    explanation = run["explanation"]
    if explanation["explanation_generated"]:
        assert len(explanation["feature_contributions"]) == 21
        assert math.isclose(
            explanation["reconstructed_prediction_mpa"],
            prediction["prediction_mpa"],
            abs_tol=1e-8,
        )
    downloads = [x.proto.label for x in app.get("download_button")]
    assert "Download complete prediction result (JSON)" in downloads
    if explanation["explanation_generated"]:
        assert "Download feature contributions" in downloads
    json.dumps(run, allow_nan=False)
    checks.append({"regime": regime, "prediction_mpa": prediction["prediction_mpa"],
                   "status": prediction["prediction_status"],
                   "explanation_generated": explanation["explanation_generated"],
                   "downloads": downloads})

app.text_input(key="fatigue_input_C").set_value("invalid")
click("Predict fatigue strength")
assert not app.session_state["last_prediction_run"]["prediction"]["prediction_generated"]
click("Clear all inputs")
click("Predict fatigue strength")
assert not app.session_state["last_prediction_run"]["prediction"]["prediction_generated"]

app.selectbox[0].select("TH + T").run()
click("Load reference example")
app.text_input(key="fatigue_input_C").set_value("5.0")
click("Predict fatigue strength")
run = app.session_state["last_prediction_run"]
assert run["prediction"]["prediction_generated"]
assert run["prediction"]["prediction_status"] == "predicted_with_warnings"
assert not run["prediction"]["applicability"]["within_reference"]
assert not run["explanation"]["explanation_generated"]

peak_path = Path("/sys/fs/cgroup/memory.peak")
print(json.dumps({
    "status": "PASS", "python": platform.python_version(),
    "architecture": platform.machine(), "uid": os.getuid(),
    "reference_cases": checks,
    "invalid_numeric_rejected": True, "empty_inputs_rejected": True,
    "out_of_range_warning_and_explanation_withheld": True,
    "process_peak_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
    "container_memory_peak_bytes": int(peak_path.read_text()) if peak_path.exists() else None,
}, indent=2))
