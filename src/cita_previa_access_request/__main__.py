from __future__ import annotations

import argparse
from pathlib import Path

from cita_previa_access_request.load import load_request_data_file
from cita_previa_access_request.render_annex import render_annex_pdf


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="cita-previa-access-request",
        description="Generate the annex PDF for a cita previa access request.",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    render_parser = subparsers.add_parser(
        "render-annex",
        help="Render the annex PDF from a TOML input file.",
    )
    render_parser.add_argument(
        "input_file",
        type=Path,
        help="Path to a TOML or JSON file containing the request data.",
    )
    render_parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Path to the output PDF file. Defaults to a PDF next to the input file.",
    )

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "render-annex":
        request = load_request_data_file(args.input_file)
        output_path_arg = args.output
        if output_path_arg is None:
            output_path_arg = args.input_file.with_suffix(".pdf")

        output_path = render_annex_pdf(request=request, output_path=output_path_arg)
        print(output_path)
        return

    parser.error(f"Unknown command: {args.command}")
