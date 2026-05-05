
1. Prepare the environment  -
	minikube start
	minikube addons enable metrics-server
	eval $(minikube docker-env)

2. Build images - 
	docker build -t analysis-service:latest ./analysis-service
	docker build -t producer-service:latest ./producer-service

3. Deploy
	kubectl apply -f k8s/redis.yaml
	kubectl apply -f k8s/analysis.yaml
	kubectl apply -f k8s/hpa.yaml
	kubectl apply -f k8s/producer.yaml

----------------------------------------------
