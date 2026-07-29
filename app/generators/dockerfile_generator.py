from pathlib import Path
import json


class DockerfileGenerator:
    """
    Generates Dockerfiles based on detected framework.
    """

    def generate(
        self,
        framework: str,
        repository_path: str
    ) -> bool:


        repo = Path(repository_path)

        dockerfile = repo / "Dockerfile"


        # =====================================================
        # Always regenerate Dockerfile
        # =====================================================

        if dockerfile.exists():

            dockerfile.unlink()



        framework = framework.lower()



        # =====================================================
        # React
        # =====================================================

        if "react" in framework and "express" not in framework:


            package_json = repo / "package.json"

            is_vite = False


            if package_json.exists():

                try:

                    with open(package_json, "r") as file:

                        package = json.load(file)


                    dependencies = {}

                    dependencies.update(
                        package.get("dependencies", {})
                    )

                    dependencies.update(
                        package.get("devDependencies", {})
                    )


                    if "vite" in dependencies:

                        is_vite = True


                except Exception:

                    is_vite = False




            # React Vite

            if is_vite:


                content = """

FROM node:20-alpine AS builder


WORKDIR /app


COPY package*.json ./


RUN npm install


COPY . .


RUN npm run build



FROM nginx:alpine



COPY --from=builder /app/dist /usr/share/nginx/html



EXPOSE 80



CMD ["nginx","-g","daemon off;"]

"""



            # React CRA

            else:


                content = """

FROM node:20-alpine AS builder


WORKDIR /app


COPY package*.json ./


RUN npm install


COPY . .


RUN npm run build



FROM nginx:alpine



COPY --from=builder /app/build /usr/share/nginx/html



EXPOSE 80



CMD ["nginx","-g","daemon off;"]

"""





        # =====================================================
        # Express
        # =====================================================

        elif "express" in framework:


            has_prisma = False


            prisma_file = repo / "prisma" / "schema.prisma"


            if prisma_file.exists():

                has_prisma = True




            start_command = "server.js"



            package_json = repo / "package.json"



            if package_json.exists():


                try:


                    with open(package_json,"r") as file:


                        package=json.load(file)



                    scripts = package.get(

                        "scripts",

                        {}

                    )



                    start_script = scripts.get(

                        "start"

                    )



                    if start_script:


                        if "node " in start_script:


                            start_command = start_script.replace(

                                "node ",

                                ""

                            )


                except Exception:

                    pass






            prisma_step = ""


            if has_prisma:


                prisma_step = """

RUN npx prisma generate

"""





            content = f"""

FROM node:20-alpine


WORKDIR /app



COPY package*.json ./



RUN npm install



COPY . .



{prisma_step}



EXPOSE 5000



CMD ["node","{start_command}"]

"""






        # =====================================================
        # FastAPI
        # =====================================================

        elif "fastapi" in framework:


            content = """

FROM python:3.12-slim


WORKDIR /app


COPY requirements.txt .


RUN pip install --no-cache-dir -r requirements.txt


COPY . .


EXPOSE 8000


CMD ["uvicorn","main:app","--host","0.0.0.0","--port","8000"]

"""






        # =====================================================
        # Django
        # =====================================================

        elif "django" in framework:


            content = """

FROM python:3.11-slim


WORKDIR /app


COPY requirements.txt .


RUN apt-get update && apt-get install -y \\
    gcc \\
    zlib1g-dev \\
    libjpeg-dev \\
    libpng-dev \\
    && rm -rf /var/lib/apt/lists/*


RUN pip install --upgrade pip


RUN pip install --no-cache-dir -r requirements.txt


COPY . .


EXPOSE 8000


CMD ["python","manage.py","runserver","0.0.0.0:8000"]

"""






        # =====================================================
        # Flask
        # =====================================================

        elif "flask" in framework:


            content = """

FROM python:3.12-slim


WORKDIR /app


COPY requirements.txt .


RUN pip install --no-cache-dir -r requirements.txt


COPY . .


EXPOSE 5000


CMD ["python","app.py"]

"""






        # =====================================================
        # Spring Boot
        # =====================================================

        elif "spring boot" in framework:


            content = """

FROM maven:3.9-eclipse-temurin-21 AS build


WORKDIR /app


COPY . .


RUN mvn clean package -DskipTests



FROM eclipse-temurin:21-jre



WORKDIR /app



COPY --from=build /app/target/*.jar app.jar



EXPOSE 8080



ENTRYPOINT ["java","-jar","app.jar"]

"""






        # =====================================================
        # Unknown
        # =====================================================

        else:


            content = """

FROM ubuntu:22.04


WORKDIR /app


COPY . .


CMD ["bash"]

"""





        dockerfile.write_text(

            content.strip()

        )


        return True