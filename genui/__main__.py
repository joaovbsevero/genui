import pathlib
import sys

import uvicorn
from pydantic import ValidationError

from .settings import Settings


def main():
    settings = Settings.get()

    uvicorn.run(
        app="genui:create_app",
        factory=True,
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.RELOAD,
        workers=settings.WORKERS,
        proxy_headers=True,
        forwarded_allow_ips="*",
    )


if __name__ == "__main__":
    try:
        main()
    except ValidationError as e:
        directory = pathlib.Path(".").absolute()
        print(
            f"The .env file is invalid or could not be "
            f"found on the current directory={directory}.\nValidation: {e}",
            file=sys.stderr,
        )
