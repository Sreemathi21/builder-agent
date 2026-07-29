from pathlib import Path


class RepositoryScanner:
    """
    Scans repository and finds deployable applications.
    """


    def scan(self, repository_path: str):

        repository = Path(repository_path)

        applications = []


        # =====================================================
        # Recursive project detection
        # =====================================================

        for package in repository.rglob("package.json"):


            project_path = package.parent


            if self.should_ignore(project_path):
                continue


            applications.append(
                {
                    "name": project_path.name,

                    "path": str(project_path),

                    "type": "node"
                }
            )



        for requirements in repository.rglob("requirements.txt"):


            project_path = requirements.parent


            if self.should_ignore(project_path):
                continue


            applications.append(
                {
                    "name": project_path.name,

                    "path": str(project_path),

                    "type": "python"
                }
            )



        for pom in repository.rglob("pom.xml"):


            project_path = pom.parent


            if self.should_ignore(project_path):
                continue


            applications.append(
                {
                    "name": project_path.name,

                    "path": str(project_path),

                    "type": "java"
                }
            )



        # =====================================================
        # Root project fallback
        # =====================================================

        if not applications:


            if (repository / "package.json").exists():

                applications.append(
                    {
                        "name": repository.name,
                        "path": str(repository),
                        "type": "node"
                    }
                )


            elif (repository / "requirements.txt").exists():

                applications.append(
                    {
                        "name": repository.name,
                        "path": str(repository),
                        "type": "python"
                    }
                )


            elif (repository / "pom.xml").exists():

                applications.append(
                    {
                        "name": repository.name,
                        "path": str(repository),
                        "type": "java"
                    }
                )


        return applications



    def should_ignore(self, path):

        ignored = [
            "node_modules",
            ".git",
            ".venv",
            "venv",
            "__pycache__"
        ]


        for part in path.parts:

            if part in ignored:
                return True


        return False