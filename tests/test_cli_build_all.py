from __future__ import annotations

from pathlib import Path

from cita_previa_access_request.__main__ import main


def test_build_all_creates_expected_outputs(monkeypatch, tmp_path: Path) -> None:
    input_file = tmp_path / "request.toml"
    input_file.write_text("", encoding="utf-8")

    output_dir = tmp_path / "out"

    class DummyRequest:
        pass

    def fake_load_request_data_file(path: Path) -> DummyRequest:
        assert path == input_file
        return DummyRequest()

    def fake_render_annex_pdf(*, request: object, output_path: Path) -> Path:
        assert isinstance(request, DummyRequest)
        output_path.write_bytes(b"%PDF-annex")
        return output_path

    def fake_fill_access_form_pdf(
        *,
        request: object,
        output_path: Path,
        template_path: Path | None,
    ) -> Path:
        assert isinstance(request, DummyRequest)
        assert template_path is None
        output_path.write_bytes(b"%PDF-form")
        return output_path

    def fake_build_reg_snippets_text(request: object) -> str:
        assert isinstance(request, DummyRequest)
        return "[Asunto]\nTexto de prueba"

    monkeypatch.setattr(
        "cita_previa_access_request.__main__.load_request_data_file",
        fake_load_request_data_file,
    )
    monkeypatch.setattr(
        "cita_previa_access_request.__main__.render_annex_pdf",
        fake_render_annex_pdf,
    )
    monkeypatch.setattr(
        "cita_previa_access_request.__main__.fill_access_form_pdf",
        fake_fill_access_form_pdf,
    )
    monkeypatch.setattr(
        "cita_previa_access_request.__main__.build_reg_snippets_text",
        fake_build_reg_snippets_text,
    )
    monkeypatch.setattr(
        "sys.argv",
        [
            "cita-previa-access-request",
            "build-all",
            str(input_file),
            "--output-dir",
            str(output_dir),
        ],
    )

    main()

    assert (output_dir / "annex.pdf").read_bytes() == b"%PDF-annex"
    assert (output_dir / "access-form.pdf").read_bytes() == b"%PDF-form"
    assert (
        (output_dir / "reg-snippets.txt").read_text(encoding="utf-8")
        == "[Asunto]\nTexto de prueba\n"
    )
