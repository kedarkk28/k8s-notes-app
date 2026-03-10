# Steps to run the app on local environment.

## 1. Build the image on local. (You can also give your registry name and push to registry)
docker build -t notes-app:latest .

## 2. As I am using kind cluster I had to load the image to all the nodes on the cluster. (optional)
kind load docker-image notes-app:latest --name k8s-multi-node-cluster

## 3. Create the Persistent Volume.
kubectl apply -f pv.yaml

## 4. Create the Persistent Volume Claim so it can bound to Persistent Volume.
kubectl apply -f pvc.yaml

## 5. Create the Deployment
kubectl apply -f deployment.yaml

## 6. Create the Service
kubectl apply -f service.yaml

## 7. You can access the page via http://<node-ip>:30080 or use the port forward command and run in background to access it via http://localhost:8081/ 
kubectl port-forward svc/notes-app-svc 8081:5000 > /dev/null 2>&1 &

## Demo screenshot for the notes app

![alt text](image.png)
