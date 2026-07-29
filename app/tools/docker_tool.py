from pathlib import Path
import docker


class DockerTool:
    """
    Handles Docker build, tag, login and push operations.
    """

    def __init__(self):

        try:
            self.client = docker.from_env()

        except Exception:
            self.client = None



    # =====================================================
    # Docker availability
    # =====================================================

    def docker_available(self):

        if self.client is None:
            return False

        try:
            self.client.ping()
            return True

        except Exception:
            return False



    # =====================================================
    # Dockerfile exists
    # =====================================================

    def dockerfile_exists(self, repository_path):

        dockerfile = Path(repository_path) / "Dockerfile"

        return dockerfile.exists()



    # =====================================================
    # Build Image
    # =====================================================

    def build_image(
        self,
        repository_path,
        image_name
    ):


        if not self.docker_available():

            return {
                "status":"failed",
                "message":"Docker Engine unavailable"
            }


        try:

            image, logs = self.client.images.build(

                path=repository_path,

                tag=image_name,

                rm=True

            )


            return {

                "status":"success",

                "image_name":image_name,

                "image_id":image.id,

                "tags":image.tags
            }


        except Exception as e:


            return {

                "status":"failed",

                "message":str(e)
            }



    # =====================================================
    # Registry Login
    # =====================================================

    def login(
        self,
        username,
        password
    ):


        try:


            self.client.login(

                username=username,

                password=password

            )


            return {

                "status":"success",

                "message":"Registry login successful"

            }


        except Exception as e:


            return {

                "status":"failed",

                "message":str(e)

            }



    # =====================================================
    # Tag Image
    # =====================================================

    def tag_image(
        self,
        source_image,
        target_image
    ):


        try:

            image = self.client.images.get(
                source_image
            )


            image.tag(
                target_image
            )


            return {

                "status":"success",

                "tag":target_image

            }


        except Exception as e:


            return {

                "status":"failed",

                "message":str(e)

            }




    # =====================================================
    # Push Image
    # =====================================================
    # =====================================================
    # Push Image
    # =====================================================

    def push_image(
        self,
        image_name
    ):


        try:

            logs = []


            for line in self.client.images.push(

                image_name,

                stream=True,

                decode=True

            ):


                logs.append(line)



                if "error" in line:


                    return {

                        "status":"failed",

                        "message":line["error"],

                        "logs":logs

                    }





            return {

                "status":"success",

                "image":image_name,

                "logs":logs

            }





        except Exception as e:


            return {

                "status":"failed",

                "message":str(e)

            }