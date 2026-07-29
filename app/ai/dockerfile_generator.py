from pathlib import Path



class DockerfileGenerator:



    def generate(
            self,
            repository_path,
            language
    ):


        dockerfile = Path(repository_path) / "Dockerfile"



        if language == "Python":


            content = """

FROM python:3.12

WORKDIR /app

COPY . .

RUN pip install -r requirements.txt

CMD ["python","main.py"]

"""


        elif language == "JavaScript":


            content = """

FROM node:22

WORKDIR /app

COPY package*.json .

RUN npm install

COPY .

CMD ["npm","start"]

"""


        else:


            content = """

FROM ubuntu:latest

WORKDIR /app

COPY .

CMD ["bash"]

"""



        dockerfile.write_text(content)


        return str(dockerfile)