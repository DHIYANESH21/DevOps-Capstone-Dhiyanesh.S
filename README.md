DEVOPS CAPSTONE PROJECT 

231001036-Dhiyanesh S -Devops Capstone

Initial Setup 

  1.Creating project Directory and files
  
 ```bash
mkdir devops-capstone
vim app.py
vim requirements.txt
```

Add requirements
```bash
flask
```

<img width="1540" height="581" alt="image" src="https://github.com/user-attachments/assets/7e429712-b253-435f-ab86-919f8b3a3615" />

  app.py:
  <img width="1023" height="751" alt="image" src="https://github.com/user-attachments/assets/64fdd868-d96d-4c26-bfa7-ea7bfd0ecda6" />




Question1 – Jira Project Planning

  Created a Scrum project named Hello DevOps.

  Created an Epic named Deploy Python hello app.

  i)Backlog with 6 user stories
  <img width="1917" height="957" alt="image" src="https://github.com/user-attachments/assets/e4d645f1-ecfc-4797-874a-31880a911b16" />

  ii)Board screenshot before completion
  <img width="1905" height="1018" alt="image" src="https://github.com/user-attachments/assets/be02d8d9-a3f8-4ab8-b73d-4a4d3588227a" />

  iii)After Completion
  <img width="1917" height="1076" alt="image" src="https://github.com/user-attachments/assets/4e5aaf71-5ab3-4758-bdf5-6d6e32c185a3" />



Question2-Docker basics

1. Check Docker version and system information

```bash
docker --version
docker info
```

2.Run Nginx container

```bash
docker run -d --name web-test -p 8081:80 nginx:alpine
```

3. List, inspect and access the container

```bash
docker ps
docker logs web-test
docker exec -it web-test sh
docker inspect web-test
```

```bash
docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' web-test
exit
```

4. Stop, restart and remove

```bash
docker stop web-test
docker start web-test
docker restart web-test
docker stop web-test
docker rm web-test
```

5.Difference between image and container

- Docker Image: A read-only template that contains the application code, dependencies and instructions required to run an application.
- Docker Container: A running instance of a Docker image that provides an isolated environment for executing the application.

Output screenshots

<img width="1907" height="1117" alt="image" src="https://github.com/user-attachments/assets/47c71333-0611-4fe8-9506-a20b4ece19c8" />

<img width="1912" height="1147" alt="image" src="https://github.com/user-attachments/assets/d5610798-bdd1-482b-8421-ba567dcaf77d" />



<img width="1791" height="1012" alt="image" src="https://github.com/user-attachments/assets/e23feb00-caed-4442-94a4-877d5a0826b5" />


<img width="1877" height="1112" alt="image" src="https://github.com/user-attachments/assets/f8a12e89-4f95-43a5-804c-32533edeec98" />

<img width="1872" height="982" alt="image" src="https://github.com/user-attachments/assets/6e2ea63e-01c2-4fb2-836e-f85e1534e4c7" />



Question 3 – Docker Pull

1. Pull the required images - python nginx using the following comments

```bash
docker pull python:3.12-slim
docker pull nginx:alpine
```

2. Pull Python 3.12 and compare image sizes

```bash
docker pull python:3.12
docker images
```

3. digest of one image and pull that image again by digest

Get the digest of python:3.12-slim:
```bash
docker image inspect --format='{{index .RepoDigests 0}}' python:3.12-slim
```
Pull the same image using its digest:
```bash
docker pull "$(docker image inspect --format='{{index .RepoDigests 0}}' python:3.12-slim)"
```
Display the image list again:
```bash
docker images
```

 4.Explain why using the latest tag in production is risky.
     Using the latest tag in production is risky because it can point to a different image version whenever a new update is released. This may introduce unexpected changes, bugs, or compatibility issues. Using a specific version tag or image digest ensures more consistent and predictable deployments.


  Output screenshots

  ->Comapring image sizes 

  <img width="1305" height="687" alt="image" src="https://github.com/user-attachments/assets/d028c619-ef04-483a-a991-6b9c9cc9b1dd" />

  ->Digest of image 

  <img width="1371" height="287" alt="image" src="https://github.com/user-attachments/assets/457367c0-b626-4463-821d-55d69ba32e92" />



  Question 4: Docker image

1.DockerFile

  <img width="585" height="518" alt="image" src="https://github.com/user-attachments/assets/84c45b19-16b9-45b2-ac13-2bfc4ead8c08" />

2..dockerignore
       <img width="378" height="240" alt="image" src="https://github.com/user-attachments/assets/32a37a88-0cd1-4157-aecf-4f02e9a7ed20" />

       
3. Build version 1
  ```bash
  docker build --progress=plain -t hello-app:v1 
  ```
4.Run and test version 1
 ```bash
 docker run -d 
--name hello-v1 
 -p 5000:5000 
 hello-app:v1
 ```

5.Testing curl
       ```
       curl http://localhost:5000
       ```

 V1Screenshot

<img width="1680" height="1081" alt="image" src="https://github.com/user-attachments/assets/981d84cb-7cc7-4df6-bc51-d57267adbb7a" />


 6.Building version 2:
  ```bash
  docker run -d --name hello-v2 -p 5000:5000 hello-app:v2
  ```
   Stoping the V1
```bash
   docker stop hello-v1
  docker rm hello-v1
  ```
 Run the V2 and checking using curl
  ```bash
      docker run -d -p 5000:5000 --name hello-v2 hello-app:v2
      curl http://localhost:5000
```

V2 screenshot


  <img width="1670" height="1065" alt="image" src="https://github.com/user-attachments/assets/d7cf6d66-08f8-48ed-87c3-4c645538411e" />

   7.Tag the v2 to Docker Hub
  ```bash
      docker tag hello-app:v2 dhiyanesh21/hello-app:v2
  ```

  
 8. Pusing the v2 to Docker hub
  ```bash
      docker push dhiyanesh21/hello-app:v2
  ```

      
   Tag and Push Screenshot
       <img width="1711" height="502" alt="image" src="https://github.com/user-attachments/assets/06867fb2-5815-4990-bcbd-e14bdb27fcc5" />




Docker history 
<img width="1240" height="387" alt="image" src="https://github.com/user-attachments/assets/949e3308-9219-49b1-87af-dee45997ffdb" />




Docker Hub Link:


[Hello-app](https://hub.docker.com/r/dhiyanesh21/hello-app)



Question 5: Docker volume 


1.Create a named volume

```bash
docker volume create hello-data
```

2.Run the application with volume

```bash
docker run -d \
  --name volume-test-1 \
  -p 5000:5000 \
  -v hello-data:/data \
  hello-app:v2
```


3.Runnig the app for 5 times

```bash
for i in {1..5}; do curl http://localhost:5000; done
```


4.Remove the container
```bash
Remove the container
```

5.Run container using the same volume

```bash
docker run -d \
  --name volume-test-2 \
  -p 5000:5000 \
  -v hello-data:/data \
  hello-app:v2
```

6.Inspect the Volume
```
docker volume inspect hello-data
```

7.Testing bind mount
```
echo "Hello from host machine" > host-file.txt
docker run --rm -v "$(pwd)":/app -w /app python:3.12-slim
cat host-file.txt
```

8.Update the message and again run the same run command. Now we can get the updated message

9.Named volumes vs Bind mounts


## Named Volumes vs Bind Mounts

| Feature | Named Volume | Bind Mount |
|---|---|---|
| Storage location | Managed by Docker | Host filesystem |
| Creation | `docker volume create` | Specify host path |
| Data persistence | Survives container deletion | Survives container deletion |
| Accessibility | Managed through Docker | Directly accessible on host |
| Common use | Database data, persistent application data | Development and code sharing |
| Portability | Easier for Docker-managed storage | Depends on host directory structure |





Output Screenshots
<img width="1640" height="1132" alt="image" src="https://github.com/user-attachments/assets/dfc505f2-7d24-4f07-975a-0320f687c16b" />

<img width="1615" height="153" alt="image" src="https://github.com/user-attachments/assets/c544e554-348b-46d3-a7c3-aff429d3681d" />







        
















     
