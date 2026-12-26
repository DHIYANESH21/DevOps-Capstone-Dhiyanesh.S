# DEVOPS CAPSTONE PROJECT 

# 231001036-Dhiyanesh S -Devops Capstone

## Initial Setup 

  ### 1.Creating project Directory and files
  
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


---

## Question1 – Jira Project Planning

  Created a Scrum project named Hello DevOps.

  Created an Epic named Deploy Python hello app.

  ###i)Backlog with 6 user stories
  <img width="1917" height="957" alt="image" src="https://github.com/user-attachments/assets/e4d645f1-ecfc-4797-874a-31880a911b16" />

  ###ii)Board screenshot before completion
  <img width="1905" height="1018" alt="image" src="https://github.com/user-attachments/assets/be02d8d9-a3f8-4ab8-b73d-4a4d3588227a" />

  ###iii)After Completion
  <img width="1917" height="1076" alt="image" src="https://github.com/user-attachments/assets/4e5aaf71-5ab3-4758-bdf5-6d6e32c185a3" />

---

## Question2-Docker basics

### 1. Check Docker version and system information

```bash
docker --version
docker info
```

### 2.Run Nginx container

```bash
docker run -d --name web-test -p 8081:80 nginx:alpine
```

### 3. List, inspect and access the container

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

### 4. Stop, restart and remove

```bash
docker stop web-test
docker start web-test
docker restart web-test
docker stop web-test
docker rm web-test
```

### 5.Difference between image and container

- Docker Image: A read-only template that contains the application code, dependencies and instructions required to run an application.
- Docker Container: A running instance of a Docker image that provides an isolated environment for executing the application.

##Output screenshots

<img width="1907" height="1117" alt="image" src="https://github.com/user-attachments/assets/47c71333-0611-4fe8-9506-a20b4ece19c8" />

<img width="1912" height="1147" alt="image" src="https://github.com/user-attachments/assets/d5610798-bdd1-482b-8421-ba567dcaf77d" />



<img width="1791" height="1012" alt="image" src="https://github.com/user-attachments/assets/e23feb00-caed-4442-94a4-877d5a0826b5" />


<img width="1877" height="1112" alt="image" src="https://github.com/user-attachments/assets/f8a12e89-4f95-43a5-804c-32533edeec98" />

<img width="1872" height="982" alt="image" src="https://github.com/user-attachments/assets/6e2ea63e-01c2-4fb2-836e-f85e1534e4c7" />

---

## Question 3 – Docker Pull

### 1. Pull the required images - python nginx using the following comments

```bash
docker pull python:3.12-slim
docker pull nginx:alpine
```

### 2. Pull Python 3.12 and compare image sizes

```bash
docker pull python:3.12
docker images
```

### 3. digest of one image and pull that image again by digest

##### Get the digest of python:3.12-slim:
```bash
docker image inspect --format='{{index .RepoDigests 0}}' python:3.12-slim
```
##### Pull the same image using its digest:
```bash
docker pull "$(docker image inspect --format='{{index .RepoDigests 0}}' python:3.12-slim)"
```
#### Display the image list again:
```bash
docker images
```

 ### 4.Explain why using the latest tag in production is risky.
     Using the latest tag in production is risky because it can point to a different image version whenever a new update is released. This may introduce unexpected changes, bugs, or compatibility issues. Using a specific version tag or image digest ensures more consistent and predictable deployments.


## Output screenshots

  ->Comapring image sizes 

  <img width="1305" height="687" alt="image" src="https://github.com/user-attachments/assets/d028c619-ef04-483a-a991-6b9c9cc9b1dd" />

  ->Digest of image 

  <img width="1371" height="287" alt="image" src="https://github.com/user-attachments/assets/457367c0-b626-4463-821d-55d69ba32e92" />

---

  ## Question 4: Docker image

### 1.DockerFile

  <img width="580" height="453" alt="image" src="https://github.com/user-attachments/assets/a87f1a24-71a0-473b-b6dc-30cf8beb4860" />


### 2..dockerignore
       <img width="378" height="240" alt="image" src="https://github.com/user-attachments/assets/32a37a88-0cd1-4157-aecf-4f02e9a7ed20" />

       
### 3. Build version 1
  ```bash
  docker build --progress=plain -t hello-app:v1 
  ```
### 4.Run and test version 1
 ```bash
 docker run -d 
--name hello-v1 
 -p 5000:5000 
 hello-app:v1
 ```

### 5.Testing curl
       ```
       curl http://localhost:5000
       ```

 ### Version1 Screenshot

<img width="1680" height="1081" alt="image" src="https://github.com/user-attachments/assets/981d84cb-7cc7-4df6-bc51-d57267adbb7a" />


 ### 6.Building version 2:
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

### Version2 screenshot


  <img width="1670" height="1065" alt="image" src="https://github.com/user-attachments/assets/d7cf6d66-08f8-48ed-87c3-4c645538411e" />

  ### 7.Tag the v2 to Docker Hub
  ```bash
      docker tag hello-app:v2 dhiyanesh21/hello-app:v2
  ```

  
 ### 8. Pusing the v2 to Docker hub
  ```bash
      docker push dhiyanesh21/hello-app:v2
  ```

      
   #### Tag and Push Screenshot
       <img width="1711" height="502" alt="image" src="https://github.com/user-attachments/assets/06867fb2-5815-4990-bcbd-e14bdb27fcc5" />




### Docker history 
<img width="1240" height="387" alt="image" src="https://github.com/user-attachments/assets/949e3308-9219-49b1-87af-dee45997ffdb" />




#### Docker Hub Link:


[Hello-app](https://hub.docker.com/r/dhiyanesh21/hello-app)

---

## Question 5: Docker volume 


### 1.Create a named volume

```bash
docker volume create hello-data
```

### 2.Run the application with volume

```bash
docker run -d \
  --name volume-test-1 \
  -p 5000:5000 \
  -v hello-data:/data \
  hello-app:v2
```


### 3.Runnig the app for 5 times

```bash
for i in {1..5}; do curl http://localhost:5000; done
```




### 4.Run container using the same volume

```bash
docker run -d \
  --name volume-test-2 \
  -p 5000:5000 \
  -v hello-data:/data \
  hello-app:v2
```

### 5.Inspect the Volume
```
docker volume inspect hello-data
```

### 6.Testing bind mount
```
echo "Hello from host machine" > host-file.txt
docker run --rm -v "$(pwd)":/app -w /app python:3.12-slim
cat host-file.txt
```

### 7.Update the message and again run the same run command. Now we can get the updated message

### 8.Named volumes vs Bind mounts


## Named Volumes vs Bind Mounts

| Feature | Named Volume | Bind Mount |
|---|---|---|
| Storage location | Managed by Docker | Host filesystem |
| Creation | `docker volume create` | Specify host path |
| Data persistence | Survives container deletion | Survives container deletion |
| Accessibility | Managed through Docker | Directly accessible on host |
| Common use | Database data, persistent application data | Development and code sharing |
| Portability | Easier for Docker-managed storage | Depends on host directory structure |





### Output Screenshots
<img width="1640" height="1132" alt="image" src="https://github.com/user-attachments/assets/dfc505f2-7d24-4f07-975a-0320f687c16b" />
<img width="1615" height="153" alt="image" src="https://github.com/user-attachments/assets/c544e554-348b-46d3-a7c3-aff429d3681d" />

---

## Question 6: Docker network 

  ### 1: Create a custom bridge network
  ```bash
  docker network create --driver bridge hello-net
  ```

  ### 2: Run web1 without publishing ports
  ```bash
  docker run -d \
  --name web1 \
  --network hello-net \
  hello-app:v2
  ```

  ### 3: Start web2
  
  ```bash
  docker run -d \
  --name web2 \
  --network hello-net \
  hello-app:v2
  ```

  #### Execute the request from web2

   
    ```bash
    docker exec web2 python -c "import urllib.request; print(urllib.request.urlopen('http://web1:5000').read().decode())"
    ```

  ### 4: Test using the default bridge network

  Now removing both containers and Run both containers on the default bridge

  ```bash
  docker run -d --name web1 hello-app:v2
  docker run -d --name web2 hello-app:v2
  docker exec web2 python -c "import urllib.request; print(urllib.request.urlopen('http://web1:5000').read().decode())"
  ```

  ### 5: Inspect network and container IP addresses

  ```bash
  docker network inspect hello-net
  ```
  Output Screenshot
  <img width="1780" height="1148" alt="image" src="https://github.com/user-attachments/assets/0281f05c-f3a3-48a4-b0d9-05c8ffbe56da" />
  <img width="1611" height="633" alt="image" src="https://github.com/user-attachments/assets/26998bd3-55fb-475c-8402-521c224ec2ef" />

---

  ## Question 7: Docker Compose


  ### 1. Creating the docker-compose.yml with two services

     DockerCompose.yml
     
     <img width="1195" height="800" alt="image" src="https://github.com/user-attachments/assets/1a21e58f-785b-4dab-958d-3ccab2881c91" />

  ### 2. Publishing the  services on host ports 5000 and 5003

  ### 3. Create .env file

  ```bash
  GREETING=Hello from Docker Compose
  ```


  ### 4. Start, test and stop the stack

     ```bash
     docker compose up -d --build
     docker compose ps
     docker compose logs
     curl http://localhost:5000
     curl http://localhost:5003
     ```

#### Output Screenshots

Building image


  <img width="1917" height="781" alt="image" src="https://github.com/user-attachments/assets/a7219b64-b4f3-4de0-a195-4a7d76058936" />



#### Checking logs for the image


  <img width="1871" height="590" alt="image" src="https://github.com/user-attachments/assets/3679d5f7-cfbf-4554-8913-8c1da63838a4" />

---

## Question 8 : : Kubernetes on minikube

### 1. Start Minikube with Docker driver
   ```bash
   minikube start --driver=docker
   ```

### 2.Showing the  cluster information, nodes and system pods:
   ```bash
  kubectl cluster-info
  kubectl get nodes
  kubectl get pods -A
   ```
### 3. Create namespace capstone
   ```bash
   kubectl create namespace capstone
   kubectl config set-context --current --namespace=capstone
   ```
### 4. Load hello-app:v2 into Minikube
   ```bash
    minikube image load hello-app:v2
   ```
### 5. Roles of Kubernetes components
- API Server: Receives and processes requests from users and other Kubernetes components.
- Scheduler: Assigns newly created pods to suitable worker nodes.
- etcd: Stores the cluster's configuration and state information.
- Kubelet: Ensures containers inside pods are running as specified.

#### ScreenShots 
<img width="1806" height="1010" alt="image" src="https://github.com/user-attachments/assets/7b407164-cd8c-4ad7-a1df-0b0358ece7ab" />

---

## Question 9: Kubernetes containers

### 1. Createing  deployment.yaml

   <img width="460" height="840" alt="image" src="https://github.com/user-attachments/assets/13cb893e-fd57-4129-aaa7-1d06df8f3721" />


### 2. Applying deployment and showing the  pod list

   ```bash
   kubectl apply -f deployment.yaml
   kubectl get deployments -n capstone
   ```

   To Show pods

   ```bash
   kubectl get pods -n capstone
   ```
### 3. Create service.yaml and expose the application

   <img width="325" height="330" alt="image" src="https://github.com/user-attachments/assets/121dd618-5ff5-45b0-b85a-2d1cabc591d0" />


### 4.Apply and verify service

  ```bash
  kubectl apply -f service.yaml
  ```
### 5.To Check and open the application:
  ```bash
  kubectl get services -n capstone
  minikube service hello-app-service -n capstone
  ```

### 6. Scale to four replicas and delete one pod

   Scale
  ```bash
  kubectl scale deployment hello-app --replicas=4 -n capstone
  ```

  verify
  ```bash
  kubectl get pods -n capstone
  ```
  Delete one pod
  ```bash
kubectl delete pod hello-app-5dfcb8f7fc-97dtr  -n capstone
  ```

  now Kubernetes automatically create a replacement:
  
  ```bash
kubectl get pods -n capstone -w
  ```

  After deleting the pod hello-app-5dfcb8f7fc-97dtr , Kubernetes automatically created a replacement pod to maintain the required number of four replicas.

### 7. Perform rolling update and rollback

   ```bash
   docker build -t hello-app:v3 .
   minikube image load hello-app:v3
   kubectl set image deployment/hello-app hello-app=hello-app:v3 -n capstone
   ```

  ####  Check rollout status:

   ```bash
   kubectl rollout status deployment/hello-app -n capstone
   ```
   Verify rollback
   ```bash
   kubectl rollout status deployment/hello-app -n capstone
    kubectl get pods -n capstone
    kubectl rollout history deployment/hello-app -n capstone
  ```

ScreenShots
 <img width="1097" height="395" alt="image" src="https://github.com/user-attachments/assets/9d4b58e3-bdff-483b-9fc7-c547133243f5" />


  #### Scaling 

  
  <img width="1108" height="187" alt="image" src="https://github.com/user-attachments/assets/7db41d90-9005-4248-9665-074bddafb584" />


  <img width="887" height="187" alt="image" src="https://github.com/user-attachments/assets/1e4a5007-602e-4a68-b4cc-1bcddaf68c56" />



  #### Perform Rolling update


  <img width="1915" height="1132" alt="image" src="https://github.com/user-attachments/assets/1d55340c-ba9e-4755-af1f-6dd390e882bc" />


  #### App respomse


  <img width="1847" height="1001" alt="image" src="https://github.com/user-attachments/assets/7c94de77-bc63-474d-94b5-ff9a267562ee" />

---
  ## Question 10: Kubernetes volume 
  

## 1. Create a PersistentVolumeClaim
A PersistentVolumeClaim (PVC) requests persistent storage of 1 Gi. Kubernetes automatically binds it to an available PersistentVolume.

```
kubectl apply -f pvc.yaml
kubectl get pvc
```


pvc.yml
<img width="335" height="301" alt="image" src="https://github.com/user-attachments/assets/22f8d49d-a636-4a69-a811-0bca675dcc78" />


## 2. Scale Deployment to one replica and mount PVC at /data

### deployment.yml
<img width="605" height="712" alt="image" src="https://github.com/user-attachments/assets/e0197444-7d79-4a43-bc84-5fb928461a63" />


## 3. Make sure the application saves its count in /data

```
docker build -t hello-app:v2 .
minikube image load hello-app:v2
```
The application stores its visit count in /data/count.txt. Since /data is backed by a PVC, the count remains available even when the application pod is deleted.

## 4. Create a ConfigMap and mount it as read-only at /config

   ### configmap.yml
   <img width="555" height="280" alt="image" src="https://github.com/user-attachments/assets/b4a9d879-9744-4d69-88b8-c1441c97c725" />

   ```bash
   kubectl apply -f configmap.yaml
   kubectl get configmap
   kubectl apply -f deployment.yaml
   kubectl get pods
   kubectl describe pod hello-app-569b66bb78-8ndsl
   ```

<img width="891" height="252" alt="image" src="https://github.com/user-attachments/assets/527362f7-da41-4a43-99a3-b62a7da71c37" />

<img width="1268" height="1098" alt="image" src="https://github.com/user-attachments/assets/b0c9ee23-d3cb-43e3-9e22-db66a886524c" />


   A ConfigMap stores non-sensitive configuration data as key-value pairs. Here, message.txt is mounted inside /config as a read-only volume.

  ## 5. Call the application and verify persistence after pod deletion

  First, check the pod and start port forwarding:
  ```
  kubectl get pods
  kubectl port-forward deployment/hello-app 8081:5000
```


<img width="1891" height="360" alt="image" src="https://github.com/user-attachments/assets/d37a294a-47da-4c11-8797-ed32734d84e4" />


Call it sevrral times 
```
curl http://localhost:8081/
curl http://localhost:8081/
curl http://localhost:8081/
```
<img width="662" height="52" alt="image" src="https://github.com/user-attachments/assets/896b16f3-c66d-42b9-a1b3-3ea33e23a50a" />

Delete the running pod and wait for the replacement

```
kubectl get pods -w
```

Call for the applicatio Again
```
curl http://localhost:8081/
```

<img width="597" height="40" alt="image" src="https://github.com/user-attachments/assets/3269c3bb-ac68-4bd8-8a01-b104c5a830ba" />

The count continues from the previous value instead of restarting at 1. This demonstrates that the PVC preserves application data even after pod deletion.

When the pod is deleted, Kubernetes creates a new pod. The new pod mounts the same PVC, so the previously stored count is retained.

   



---


## Question 11 : Ansible playbook

### 1.Creating Inventory.ini
  
<img width="407" height="110" alt="image" src="https://github.com/user-attachments/assets/c13259fd-7e80-4546-8add-2fe272094db9" />

### 2. Createing the Ansible playbook -deploy.yml

<img width="817" height="1187" alt="image" src="https://github.com/user-attachments/assets/884f3909-25a6-442e-9fbe-594083783e99" />

### 3. Variables used

-image_name - hello-app
-image_tag  - v2
-app_port  - 5002
-container_port -5000
-container_name - hello-app


### 4.Execute the playbook

```bash
ansible-playbook -i inventory.ini deploy.yml --ask-become-pass
```

#### Test the application

```
curl http://localhost:5002/
```

<img width="1895" height="752" alt="image" src="https://github.com/user-attachments/assets/f716302a-f130-40ec-8c09-e8eaa6d0c06a" />


###  Run the playbook again

<img width="1902" height="530" alt="image" src="https://github.com/user-attachments/assets/7c4182f2-4bbe-4fb6-beeb-736a1e3bb490" />

1. First Ansible playbook execution (successful deployment).
2. Second Ansible playbook execution (changed=0).
3. Docker container running and application response from localhost:5002


---


## Question 12: Jenkins simple pipeline

Setup 
<img width="1917" height="1146" alt="image" src="https://github.com/user-attachments/assets/032ccca9-99c5-4146-a06d-4b41735c0d1e" />


### 1. To Install Python virtual environment support

```bash
sudo apt update
sudo apt install -y python3-venv python3-pip
python3 --version
```

### 2.Create the Flask application

## app.py 
<img width="466" height="258" alt="image" src="https://github.com/user-attachments/assets/3b320936-50e2-40f3-8f8b-9ffc38ccef6e" />


## requirements.txt

```
Flask
pytest
```


## Jenkinsfile
<img width="915" height="1118" alt="image" src="https://github.com/user-attachments/assets/7ed5dcdb-0f9f-4cd8-8a61-c27253130ad4" />


### 4. Create and Execute the Jenkins Pipeline Job
A Pipeline job named DevOps-Capstone-Pipeline was created using Pipeline script from SCM.

Repository: https://github.com/DHIYANESH21/DevOps-Capstone-Dhiyanesh.S.git

Branch: main

Script Path: Jenkinsfile


<img width="1917" height="896" alt="image" src="https://github.com/user-attachments/assets/26b87efd-0497-45db-a900-786f4029f862" />

### Console Output

<img width="1916" height="1065" alt="image" src="https://github.com/user-attachments/assets/dc35223f-5f80-47f2-83c8-782c5bf58743" />
<img width="1917" height="1087" alt="image" src="https://github.com/user-attachments/assets/71199478-f365-433f-b14f-030f539f6913" />
<img width="1917" height="1091" alt="image" src="https://github.com/user-attachments/assets/983fd248-461e-4c72-bfca-72a3df352dc7" />
<img width="1917" height="827" alt="image" src="https://github.com/user-attachments/assets/36b2ef3c-c979-4640-8845-325af069cb7a" />





### 5. Final verification
After the build succeeds, run:

<img width="823" height="45" alt="image" src="https://github.com/user-attachments/assets/fe214322-deba-4370-9ff6-78efe6c0c131" />


### 6 . Update the code and redeploy 

```
git add app.py
git commit -m " Updation of new  greeting for Jenkins !"
git push origin main
```

## 7.The Jenkins pipeline was executed again to deploy the updated application.
<img width="1917" height="808" alt="image" src="https://github.com/user-attachments/assets/dd675a1c-317c-4570-9d31-6882f83b0395" />


```
curl http://localhost:5001/
```
<img width="952" height="41" alt="image" src="https://github.com/user-attachments/assets/0f3d63b6-6efb-4ca8-97b0-7d67b99b99bf" />



The updated greeting was displayed successfully.

Jenkins automatically pulled  the updated code, ran  tests and deployed the new version of code live from GitHub succesfullly .










  




  


  


















  













        
















     
