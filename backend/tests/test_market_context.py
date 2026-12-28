"""Check generated market inputs against the actual ingestion path, offline."""

from pathlib import Path
import runpy

from app.config import Config
from app.services.ontology_generator import OntologyGenerator
from app.services.text_processor import TextProcessor
from app.utils.file_parser import FileParser


def test_market_evidence_survives_ingestion(tmp_path):
    root = Path(__file__).resolve().parents[2]
    script = runpy.run_path(str(root / "scripts/finnest_context.py"))
    records = script["read_evidence"]()
    local = script["read_evidence"]([script["CONTEXT"] / "pt-BR.txt"])
    assert set(local) == set(script["PRESETS"]["02"].split())
    assert set(local) <= records.keys()
    assert set(script["PRESETS"]) == {p.parent.name[:2] for p in script["ROOT"].glob("??-*/seed.md")}
    for case, ids in script["PRESETS"].items():
        for pt in ([False, True] if case == "02" else [False]):
            content = script["build"](case, records, portuguese=pt)
            filename = f"FIN-{case}{'-pt-BR' if pt else ''}-{script['SNAPSHOT']}.md"
            if pt:
                pilot = script["ROOT"] / "02-positioning/pt-BR" / filename
                assert content == pilot.read_text(encoding="utf-8")
                assert "[AI1]" not in content and "[AI2]" not in content
            path = tmp_path / filename
            path.write_text(content, encoding="utf-8")
            doc = TextProcessor.preprocess_text(FileParser.extract_text(str(path)))
            assert len(doc) <= OntologyGenerator.MAX_TEXT_LENGTH_FOR_LLM
            chunks = TextProcessor.split_text(
                f"\n\n=== {filename} ===\n{doc}",
                Config.DEFAULT_CHUNK_SIZE,
                Config.DEFAULT_CHUNK_OVERLAP,
            )
            for key in ids.split():
                claim = (local if pt else records)[key]
                assert any(claim in chunk for chunk in chunks), (case, key)
