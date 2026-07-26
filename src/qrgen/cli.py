from enum import Enum
from pathlib import Path

import typer

from qrgen.core import generate_qr

app = typer.Typer(
    add_completion=False,
    help="Generate QR codes with optional centered logo.",
)


class ErrorCorrection(str, Enum):
    L = "L"
    M = "M"
    Q = "Q"
    H = "H"


@app.command()
def main(
    data: str = typer.Argument(..., help="Text or URL to encode."),
    output: Path = typer.Argument(..., help="Output image path (.png)."),
    logo: Path | None = typer.Option(
        None,
        "--logo",
        "-l",
        exists=True,
        dir_okay=False,
        readable=True,
        help="Optional logo image to embed at the center.",
    ),
    logo_scale: float = typer.Option(
        0.3, "--logo-scale", min=0.05, max=0.5,
        help="Logo size as a fraction of the QR width.",
    ),
    fill_color: str = typer.Option("black", "--fill-color", help="QR foreground color."),
    back_color: str = typer.Option("white", "--back-color", help="QR background color."),
    box_size: int = typer.Option(10, "--box-size", min=1, help="Pixel size of each QR module."),
    border: int = typer.Option(2, "--border", min=0, help="Border width in modules."),
    error_correction: ErrorCorrection = typer.Option(
        ErrorCorrection.H,
        "--error-correction",
        "-e",
        case_sensitive=False,
        help="Error correction level. Use H when embedding a logo.",
    ),
    version: int | None = typer.Option(
        None, "--version", "-v", min=1, max=40,
        help="QR version (1-40). Omit for auto-fit.",
    ),
) -> None:
    """Generate a QR code and save it to OUTPUT."""
    try:
        img = generate_qr(
            data,
            logo_path=logo,
            logo_scale=logo_scale,
            fill_color=fill_color,
            back_color=back_color,
            box_size=box_size,
            border=border,
            error_correction=error_correction.value,
            version=version,
        )
        output.parent.mkdir(parents=True, exist_ok=True)
        img.save(output)
    except (OSError, ValueError) as exc:
        typer.echo(f"Error: {exc}", err=True)
        raise typer.Exit(code=1)

    typer.echo(f"QR saved to {output}")
