from datetime import datetime

from app.tools.github_tool import GitHubTool
from app.tools.docker_tool import DockerTool

from app.analyzers.repository_scanner import RepositoryScanner
from app.analyzers.technology_detector import TechnologyDetector

from app.planners.build_planner import BuildPlanner
from app.generators.dockerfile_generator import DockerfileGenerator


class BuilderService:


    def __init__(self):

        self.github = GitHubTool()

        self.scanner = RepositoryScanner()

        self.detector = TechnologyDetector()

        self.planner = BuildPlanner()

        self.generator = DockerfileGenerator()

        self.docker = DockerTool()



    # =====================================================
    # Sanitize image names
    # =====================================================

    def sanitize_name(self, name):

        return (
            name
            .lower()
            .replace(" ", "-")
            .replace("_", "-")
        )



    # =====================================================
    # Build Application
    # =====================================================

    def build_application(self, request):


        if not self.docker.docker_available():

            return {
                "status":"failed",
                "message":"Docker unavailable"
            }



        # Login Docker Hub

        if request.push_image:


            login = self.docker.login(

                request.registry_username,

                request.registry_password

            )


            if login["status"] == "failed":

                return {

                    "status":"failed",

                    "message":"Registry login failed",

                    "details":login["message"]

                }



        # Clone Repository

        repository = self.github.clone_repository(

            request.repo_url

        )


        repository_path = str(repository)



        # Scan Repository

        projects = self.scanner.scan(

            repository_path

        )


        if not projects:

            return {

                "status":"failed",

                "message":"No projects found"

            }



        # Detect Technologies

        detected = []


        for project in projects:


            tech = self.detector.detect(

                project["path"]

            )


            detected.append({

                "name":project["name"],

                "path":project["path"],

                "framework":tech["framework"],

                "language":tech["language"],

                "dockerfile":tech["dockerfile"],

                "build_tool":tech["build_tool"]

            })




        # Build Plan

        build_plan = self.planner.create_plan(

            detected

        )


        results = []



        # Build Each Project

        for project in build_plan:



            dockerfile_status = "Existing"



            if not project["dockerfile"]:


                self.generator.generate(

                    project["framework"],

                    project["path"]

                )


                dockerfile_status = "Generated"




            project_name = self.sanitize_name(

                project["name"]

            )



            local_image = (

                project_name

                +

                ":latest"

            )




            build = self.docker.build_image(

                project["path"],

                local_image

            )



            if build["status"] == "failed":


                results.append({

                    "project":project["name"],

                    "status":"failed",

                    "message":build["message"]

                })


                continue




            final_image = local_image


            push_status = "Skipped"




            # =================================================
            # Push To Docker Hub
            # =================================================


            if request.push_image:


                image_repo = request.image_name.split("/")[-1]


                if ":" in image_repo:


                    base_name, tag = image_repo.rsplit(":",1)


                else:

                    base_name = image_repo

                    tag = "latest"



                base_name = self.sanitize_name(

                    base_name

                )



                final_image = (

                    request.registry_username

                    +

                    "/"

                    +

                    base_name

                    +

                    "-"

                    +

                    project_name

                    +

                    ":"

                    +

                    tag

                )



                tag_result = self.docker.tag_image(

                    local_image,

                    final_image

                )



                if tag_result["status"] == "success":



                    push = self.docker.push_image(

                        final_image

                    )


                    if push["status"] == "success":

                        push_status = "Success"


                    else:

                        push_status = push.get(

                            "message",

                            "Push failed"

                        )


                else:

                    push_status = "Tag Failed"





            results.append({

                "project":project["name"],

                "framework":project["framework"],

                "language":project["language"],

                "dockerfile":dockerfile_status,

                "image_name":final_image,

                "image_id":build["image_id"],

                "registry_push":push_status,

                "status":"success"

            })




        return {


            "status":"success",

            "repository":repository.name,

            "repository_path":repository_path,

            "projects_found":len(detected),

            "projects_built":len(results),

            "detected_projects":detected,

            "results":results,

            "completed_at":

                datetime.utcnow().isoformat()+"Z"

        }