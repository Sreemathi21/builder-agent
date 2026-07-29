from pathlib import Path
from datetime import datetime

from git import Repo


class GitHubTool:
    """
    Handles GitHub repository cloning.
    """

    def __init__(self):

        self.temp_directory = Path("temp")

        self.temp_directory.mkdir(exist_ok=True)

    # =====================================================
    # Repository Name
    # =====================================================

    def get_repository_name(
        self,
        repo_url: str
    ) -> str:
        """
        Extract repository name from GitHub URL.

        Example

        https://github.com/user/traveloop.git

        becomes

        traveloop
        """

        return (
            repo_url
            .rstrip("/")
            .split("/")[-1]
            .replace(".git", "")
        )

    # =====================================================
    # Clone Repository
    # =====================================================

    def clone_repository(
        self,
        repo_url: str
    ) -> Path:

        repository_name = self.get_repository_name(repo_url)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        destination = (
            self.temp_directory /
            f"{repository_name}_{timestamp}"
        )

        Repo.clone_from(
            repo_url,
            destination
        )

        return destination