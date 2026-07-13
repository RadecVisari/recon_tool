import argparse
import sys

from console import info, success, warning, error
from subdomain import get_subdomains
from httpcheck import check_alive
from output import save_results


def banner():
    print(r"""
   ____                        ______            _
  / __ \___  _________  ____  /_  __/___  ____  / /
 / /_/ / _ \/ ___/ __ \/ __ \  / / / __ \/ __ \/ /
/ _, _/  __/ /__/ /_/ / / / / / / / /_/ / /_/ / /
/_/ |_|\___/\___/\____/_/ /_/ /_/  \____/\____/_/

        Custom Python Recon Tool
""")


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Custom Python Recon Tool"
    )

    parser.add_argument(
        "-d",
        "--domain",
        required=True,
        help="Target domain"
    )

    parser.add_argument(
        "-t",
        "--threads",
        type=int,
        default=50,
        help="Number of concurrent threads (default: 50)"
    )

    parser.add_argument(
        "--timeout",
        type=int,
        default=5,
        help="HTTP timeout in seconds (default: 5)"
    )

    parser.add_argument(
        "-o",
        "--output",
        help="Output file name"
    )

    parser.add_argument(
        "--no-banner",
        action="store_true",
        help="Hide banner"
    )

    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="Enable verbose mode"
    )

    return parser.parse_args()


def run_subdomain_scan(
    domain: str,
    timeout: int,
    verbose: bool
):

    info(f"Target: {domain}")
    info("Starting subdomain enumeration...")

    subdomains = get_subdomains(
        domain=domain,
        timeout=timeout,
        verbose=verbose
    )

    success(f"Found {len(subdomains)} subdomains.")

    if not subdomains:
        error("No subdomains found.")
        sys.exit(1)

    return subdomains


def run_http_check(
    subdomains: list[str],
    threads: int,
    timeout: int,
    verbose: bool
):

    warning("Checking alive hosts...")

    alive = check_alive(
        subdomains=subdomains,
        threads=threads,
        timeout=timeout,
        verbose=verbose
    )

    success(f"Found {len(alive)} alive hosts.")

    if not alive:
        error("No alive hosts found.")
        sys.exit(1)

    return alive


def generate_report(
    domain: str,
    alive: list,
    output: str | None
):

    save_results(
        domain,
        alive,
        output
    )

    success("Report saved successfully.")


def main():

    args = parse_arguments()

    if not args.no_banner:
        banner()

    subdomains = run_subdomain_scan(
        domain=args.domain,
        timeout=args.timeout,
        verbose=args.verbose
    )

    alive = run_http_check(
        subdomains=subdomains,
        threads=args.threads,
        timeout=args.timeout,
        verbose=args.verbose
    )

    generate_report(
        domain=args.domain,
        alive=alive,
        output=args.output
    )

    success("Recon completed successfully.")


if __name__ == "__main__":

    try:
        main()

    except KeyboardInterrupt:
        warning("\nInterrupted by user.")
        sys.exit(130)

    except Exception as e:
        error(f"Unexpected error: {e}")
        sys.exit(1)