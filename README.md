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


Q1 – Jira Project Planning

  Created a Scrum project named Hello DevOps.

  Created an Epic named Deploy Python hello app.

  i)Backlog with 6 user stories
  <img width="1917" height="957" alt="image" src="https://github.com/user-attachments/assets/e4d645f1-ecfc-4797-874a-31880a911b16" />

  ii)Board screenshot before completion
  <img width="1905" height="1018" alt="image" src="https://github.com/user-attachments/assets/be02d8d9-a3f8-4ab8-b73d-4a4d3588227a" />

  iii)After Completion
  <img width="1917" height="1076" alt="image" src="https://github.com/user-attachments/assets/4e5aaf71-5ab3-4758-bdf5-6d6e32c185a3" />



Q2-Docker basics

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











     
