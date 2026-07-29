import docker

try:
    client = docker.from_env()

    client.ping()

    print("Docker Connected Successfully!")

except Exception as e:
    print(e)