import logging
from pathlib import Path


def configurar_logger():
    carpeta = Path("reports")
    carpeta.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        filename=carpeta / "test_execution.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        force=True
    )

    return logging.getLogger("automation")