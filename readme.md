
1. Prepare the environment  -
	minikube start
	minikube addons enable metrics-server
	eval $(minikube docker-env)

2. Build images - 
	docker build -t analysis-service:latest ./analysis-service
	docker build -t producer-service:latest ./producer-service

3. Enable the metrics
    # Enable it (if not already)
    minikube addons enable metrics-server

    # Verify it is actually RUNNING
    kubectl get pods -n kube-system | grep metrics-server

3. Deploy
	kubectl apply -f k8s/redis-deployment.yaml
	kubectl apply -f k8s/analysis-deployment.yaml
	kubectl apply -f k8s/analysis-hpa.yaml
	kubectl apply -f k8s/producer-deployment.yaml
    kubectl apply -f k8s/scraper.yaml

4. Check the HPA status
    kubectl get hpa analysis-hpa --watch

----------------------------------------------
