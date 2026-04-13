from __future__ import annotations

import argparse
from pathlib import Path

from cita_previa_access_request.fill_access_form import fill_access_form_pdf
from cita_previa_access_request.load import load_request_data_file
from cita_previa_access_request.reg_snippets import build_reg_snippets_text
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
        help="Path to a TOML file containing the request data.",
    )
    render_parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Path to the output PDF file. Defaults to a PDF next to the input file.",
    )

    fill_parser = subparsers.add_parser(
        "fill-access-form",
        help="Fill the official AEPD access form PDF from a TOML input file.",
    )
    fill_parser.add_argument(
        "input_file",
        type=Path,
        help="Path to a TOML file containing the request data.",
    )
    fill_parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Path to the output PDF file. Defaults to a PDF next to the input file.",
    )
    fill_parser.add_argument(
        "--template",
        type=Path,
        help="Path to the blank official form PDF. Optional if a packaged asset exists.",
    )

    snippets_parser = subparsers.add_parser(
        "print-reg-snippets",
        help="Print copy-paste text snippets for the REG portal from a TOML input file.",
    )
    snippets_parser.add_argument(
        "input_file",
        type=Path,
        help="Path to a TOML file containing the request data.",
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

    if args.command == "fill-access-form":
        request = load_request_data_file(args.input_file)
        output_path_arg = args.output
        if output_path_arg is None:
            output_path_arg = args.input_file.with_name(
                f"{args.input_file.stem}.access-form.pdf"
            )

        output_path = fill_access_form_pdf(
            request=request,
            output_path=output_path_arg,
            template_path=args.template,
        )
        print(output_path)
        return

    if args.command == "print-reg-snippets":
        request = load_request_data_file(args.input_file)
        print(build_reg_snippets_text(request))
        return

    parser.error(f"Unknown command: {args.command}")
