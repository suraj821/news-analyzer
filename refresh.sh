#!/bin/bash
# Rebuild
docker build -t analysis-service:latest ./analysis-service
# Force K8s to pull the "new" version of the image
kubectl rollout restart deployment analysis-service
# Monitor
kubectl get pods