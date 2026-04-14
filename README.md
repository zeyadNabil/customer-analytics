# Customer Analytics Pipeline

## Build
docker build -t customer-analytics .

## Run
docker run -it --name my_container customer-analytics

## Run pipeline
python ingest.py dataset.csv

## Docker Hub
https://hub.docker.com/r/zammy2005/customer-analytics

## GitHub Repo
https://github.com/zeyadNabil/customer-analytics

## Flow
ingest → preprocess → analytics → visualize → cluster

## Outputs
- CSV files
- TXT insights
- PNG plot
- Clusters

## Team Member
- Zeyad Nabil Shehata 231002205
