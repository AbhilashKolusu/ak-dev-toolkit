# Google Cloud SDK (gcloud)

**Category:** [Cloud setup index](README.md)

## Install & Configure

```bash
## macOS
brew install --cask google-cloud-sdk

## Linux
curl https://sdk.cloud.google.com | bash
exec -l $SHELL

gcloud --version

## Init (login + project)
gcloud init

## Login
gcloud auth login
gcloud auth application-default login   # for SDKs/APIs

## Set project
gcloud config set project my-project-id
export GOOGLE_CLOUD_PROJECT=my-project-id
```

## Manage configurations

```bash
## Create config profiles
gcloud config configurations create dev
gcloud config configurations create prod

## Set properties per config
gcloud config set project my-dev-project
gcloud config set compute/region us-central1
gcloud config set compute/zone us-central1-a

## Switch configs
gcloud config configurations activate prod
gcloud config configurations list
```

## Core commands

```bash
## Compute Engine
gcloud compute instances list
gcloud compute instances start my-vm
gcloud compute instances stop my-vm
gcloud compute ssh my-vm                # SSH into instance

## GKE
gcloud container clusters list
gcloud container clusters get-credentials my-cluster --zone us-central1-a
kubectl get pods                        # now connected to GKE

## Cloud Run
gcloud run services list
gcloud run deploy my-service \
  --image gcr.io/my-project/my-image:latest \
  --region us-central1 \
  --platform managed \
  --allow-unauthenticated

gcloud run services describe my-service --region us-central1

## Cloud Storage
gsutil ls
gsutil ls gs://my-bucket/
gsutil cp ./file.txt gs://my-bucket/
gsutil rsync -r ./local gs://my-bucket/prefix

## Artifact Registry (container images)
gcloud auth configure-docker us-central1-docker.pkg.dev
docker tag myapp us-central1-docker.pkg.dev/my-project/my-repo/myapp:latest
docker push us-central1-docker.pkg.dev/my-project/my-repo/myapp:latest

## Cloud SQL
gcloud sql instances list
gcloud sql connect my-instance --user=root

## Logs
gcloud logging read "resource.type=cloud_run_revision" --limit=50
gcloud logging tail "resource.type=cloud_run_revision"

## BigQuery
bq ls
bq query 'SELECT count(*) FROM `project.dataset.table`'
```

---
