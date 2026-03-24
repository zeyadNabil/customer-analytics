# Customer Analytics Pipeline

## Build
docker build -t customer-analytics .

## Run
docker run -it --name my_container customer-analytics

## Run pipeline
python ingest.py dataset.csv

## Docker Hub
https://hub.docker.com/r/yourusername/customer-analytics

## GitHub Repo
https://github.com/yourusername/customer-analytics

## Flow
ingest → preprocess → analytics → visualize → cluster

## Outputs
- CSV files
- TXT insights
- PNG plot
- Clusters

## Team Member
- Zeyad Nabil Shehata 231002205
