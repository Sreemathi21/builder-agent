from pathlib import Path
import json


class TechnologyDetector:
    """
    Detects framework and build tools
    from a project folder.
    """

    def detect(self, project_path: str):

        project = Path(project_path)

        result = {
            "language": "Unknown",
            "framework": "Unknown",
            "dockerfile": False,
            "build_tool": "Unknown"
        }

        # =====================================================
        # Dockerfile
        # =====================================================

        if (project / "Dockerfile").exists():
            result["dockerfile"] = True

        # =====================================================
        # JavaScript / Node
        # =====================================================

        package_file = project / "package.json"

        if package_file.exists():

            result["language"] = "JavaScript"
            result["build_tool"] = "npm"

            try:
                data = json.loads(package_file.read_text())

                dependencies = {}
                dependencies.update(data.get("dependencies", {}))
                dependencies.update(data.get("devDependencies", {}))

                if "react" in dependencies:
                    result["framework"] = "React"

                elif "next" in dependencies:
                    result["framework"] = "NextJS"

                elif "express" in dependencies:
                    result["framework"] = "Express"

                elif "@nestjs/core" in dependencies:
                    result["framework"] = "NestJS"

            except Exception:
                pass

            return result

        # =====================================================
        # Python
        # =====================================================

        requirements = project / "requirements.txt"

        if requirements.exists():

            result["language"] = "Python"
            result["build_tool"] = "pip"

            text = requirements.read_text().lower()

            if "fastapi" in text:
                result["framework"] = "FastAPI"

            elif "flask" in text:
                result["framework"] = "Flask"

            elif "django" in text:
                result["framework"] = "Django"

            elif (project / "manage.py").exists():
                result["framework"] = "Django"

            elif (
                (project / "templates").exists()
                and (project / "static").exists()
            ):
                result["framework"] = "Django"

            return result

        # =====================================================
        # Java (Maven / Gradle)
        # =====================================================

        pom = project / "pom.xml"

        if pom.exists():

            result["language"] = "Java"
            result["framework"] = "Spring Boot"
            result["build_tool"] = "Maven"

            return result

        gradle = project / "build.gradle"

        if gradle.exists():

            result["language"] = "Java"
            result["framework"] = "Spring Boot"
            result["build_tool"] = "Gradle"

            return result

        gradle_kts = project / "build.gradle.kts"

        if gradle_kts.exists():

            result["language"] = "Java"
            result["framework"] = "Spring Boot"
            result["build_tool"] = "Gradle"

            return result

        # =====================================================
        # Unknown project
        # =====================================================

        return result