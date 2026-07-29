from pathlib import Path


class FileScanner:
    """
    Scans repository files.
    """

    def scan_repository(self, repository_path: str):

        repository = Path(repository_path)

        files = []

        for file in repository.rglob("*"):

            if file.is_file():

                files.append(
                    str(file.relative_to(repository))
                )

        return files