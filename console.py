from colorama import Fore, Style, init

from logger import logger

init(autoreset=True)


def info(message: str) -> None:
    print(f"{Fore.CYAN}[INFO]{Style.RESET_ALL} {message}")
    logger.info(message)


def success(message: str) -> None:
    print(f"{Fore.GREEN}[SUCCESS]{Style.RESET_ALL} {message}")
    logger.info(message)


def warning(message: str) -> None:
    print(f"{Fore.YELLOW}[WARNING]{Style.RESET_ALL} {message}")
    logger.warning(message)


def error(message: str) -> None:
    print(f"{Fore.RED}[ERROR]{Style.RESET_ALL} {message}")
    logger.error(message)