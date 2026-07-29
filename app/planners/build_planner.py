class BuildPlanner:
    """
    Decides what needs to be built.
    """

    def create_plan(
        self,
        projects,
        image_name=None
    ):

        build_plan = []


        for index, project in enumerate(projects):

            framework = project["framework"]


            # Ignore unknown
            if framework == "Unknown":
                continue


            # =========================================
            # Image Naming Logic
            # =========================================

            if image_name:

                # single project
                if len(projects) == 1:

                    final_image_name = image_name

                else:

                    # multiple apps
                    repo, tag = image_name.split(":")

                    final_image_name = (
                        repo
                        +
                        "-"
                        +
                        project["name"].lower()
                        +
                        ":"
                        +
                        tag
                    )

            else:

                final_image_name = (
                    project["name"].lower()
                    +
                    ":latest"
                )



            build_plan.append({

                "name":
                    project["name"],


                "path":
                    project["path"],


                "framework":
                    framework,


                "language":
                    project["language"],


                "dockerfile":
                    project["dockerfile"],


                "build_tool":
                    project["build_tool"],


                "image_name":
                    final_image_name

            })


        return build_plan