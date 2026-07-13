import json
from pathlib import Path
from typing import Any

from console import error, success
from status_code import get_status_description


def save_json(
    json_file: Path,
    data: list[dict[str, Any]]
) -> None:
    """
    Save scan results as JSON.
    """

    with open(
        json_file,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )


def save_txt(
    txt_file: Path,
    data: list[dict[str, Any]]
) -> None:
    """
    Save scan results as TXT.
    """

    with open(
        txt_file,
        "w",
        encoding="utf-8"
    ) as file:

        for host in data:

            url = host.get("url", "-")

            status = host.get("status_code")
            description = get_status_description(status)

            title = host.get("title", "-")

            tech = host.get("tech", [])

            if isinstance(tech, list):
                tech = ", ".join(tech)

            file.write(
                f"{url} | {status} ({description}) | {title} | {tech}\n"
            )


def save_results(
    domain: str,
    data: list[dict[str, Any]],
    output: str | None = None
) -> None:
    """
    Save all scan results.
    """

    try:

        output_dir = Path("results") / domain
        output_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        if output:

            json_file = Path(output)

            if not json_file.is_absolute():
                json_file = output_dir / json_file

        else:

            json_file = output_dir / "alive.json"

        txt_file = output_dir / "alive.txt"

        save_json(
            json_file,
            data
        )

        save_txt(
            txt_file,
            data
        )

        success(f"JSON report saved: {json_file}")
        success(f"TXT report saved : {txt_file}")

    except Exception as e:
        error(f"Failed to save report: {e}")