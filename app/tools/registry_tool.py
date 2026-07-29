import docker



class RegistryTool:


    def __init__(self):

        self.client=docker.from_env()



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


            return True


        except Exception:


            return False




    def push(
            self,
            image_name
    ):


        try:


            result=self.client.images.push(
                image_name
            )


            return {

                "status":"success",

                "response":result

            }


        except Exception as e:


            return {

                "status":"failed",

                "error":str(e)

            }