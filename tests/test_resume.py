import json

from morphdream.resume import measure_resume, save_resume


def test_generated_resume_records_placeholder_provenance(tmp_path):
    path = tmp_path / "quadruped.json"
    save_resume(measure_resume("quadruped"), path)

    provenance = json.loads(path.read_text(encoding="utf-8"))["provenance"]
    assert provenance["placeholder"] == "true"
    assert provenance["method"] == "hand-specified"
