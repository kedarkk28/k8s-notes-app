Steps to run the app on local environment.

1. Build the image on local. (You can also give your registry name and push to registry)
docker build -t notes-app:latest .

2. As I am using kind cluster I had to load the image to all the nodes on the cluster.
kind load docker-image notes-app:latest --name k8s-multi-node-cluster

3. 
kubectl apply -f pv.yaml
kubectl apply -f pvc.yaml
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
