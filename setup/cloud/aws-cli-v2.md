# AWS CLI v2

**Category:** [Cloud setup index](README.md)

## Install & Configure

```bash
## macOS
brew install awscli

## Linux
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
unzip awscliv2.zip && sudo ./aws/install

aws --version

## Initial setup
aws configure
## AWS Access Key ID: AKIA...
## AWS Secret Access Key: ...
## Default region name: us-east-1
## Default output format: json   (or table, text, yaml)
```

## Profiles

```bash
## Add named profile
aws configure --profile prod
aws configure --profile staging

## Use profile
aws s3 ls --profile prod
export AWS_PROFILE=prod           # set for current session

## List profiles
aws configure list-profiles

## Check current identity
aws sts get-caller-identity
```

## EC2

```bash
## List instances
aws ec2 describe-instances \
  --query 'Reservations[*].Instances[*].[InstanceId,State.Name,PublicIpAddress,Tags[?Key==`Name`].Value|[0]]' \
  --output table

## Start/stop
aws ec2 start-instances --instance-ids i-1234567890abcdef0
aws ec2 stop-instances --instance-ids i-1234567890abcdef0

## Get instance public IP
aws ec2 describe-instances \
  --instance-ids i-1234567890abcdef0 \
  --query 'Reservations[0].Instances[0].PublicIpAddress'

## List security groups
aws ec2 describe-security-groups --output table

## Key pairs
aws ec2 describe-key-pairs --output table
```

## S3

```bash
## List buckets
aws s3 ls

## List objects in bucket
aws s3 ls s3://my-bucket/
aws s3 ls s3://my-bucket/prefix/ --recursive

## Upload
aws s3 cp ./file.txt s3://my-bucket/
aws s3 sync ./local-dir s3://my-bucket/prefix/

## Download
aws s3 cp s3://my-bucket/file.txt ./file.txt
aws s3 sync s3://my-bucket/ ./local-dir/

## Move / delete
aws s3 mv s3://my-bucket/old.txt s3://my-bucket/new.txt
aws s3 rm s3://my-bucket/file.txt
aws s3 rm s3://my-bucket/prefix/ --recursive

## Presigned URL
aws s3 presign s3://my-bucket/file.txt --expires-in 3600

## Bucket operations
aws s3 mb s3://my-new-bucket
aws s3 rb s3://my-empty-bucket
```

## ECS / ECR

```bash
## ECR login
aws ecr get-login-password --region us-east-1 | \
  docker login --username AWS --password-stdin \
  123456789.dkr.ecr.us-east-1.amazonaws.com

## Push image to ECR
docker tag myapp:latest 123456789.dkr.ecr.us-east-1.amazonaws.com/myapp:latest
docker push 123456789.dkr.ecr.us-east-1.amazonaws.com/myapp:latest

## ECS
aws ecs list-clusters
aws ecs list-services --cluster my-cluster
aws ecs describe-services --cluster my-cluster --services my-service

## Force new deployment
aws ecs update-service \
  --cluster my-cluster \
  --service my-service \
  --force-new-deployment
```

## Lambda

```bash
## List functions
aws lambda list-functions --query 'Functions[*].[FunctionName,Runtime,LastModified]' --output table

## Invoke
aws lambda invoke \
  --function-name my-function \
  --payload '{"key":"value"}' \
  response.json

## Deploy code
aws lambda update-function-code \
  --function-name my-function \
  --zip-file fileb://function.zip
```

## RDS

```bash
aws rds describe-db-instances \
  --query 'DBInstances[*].[DBInstanceIdentifier,DBInstanceStatus,Endpoint.Address]' \
  --output table

## Start/stop DB instance
aws rds start-db-instance --db-instance-identifier mydb
aws rds stop-db-instance --db-instance-identifier mydb
```

## SSM Parameter Store (secrets)

```bash
## Store
aws ssm put-parameter \
  --name "/myapp/prod/DATABASE_URL" \
  --value "postgresql://..." \
  --type SecureString

## Retrieve
aws ssm get-parameter \
  --name "/myapp/prod/DATABASE_URL" \
  --with-decryption \
  --query 'Parameter.Value' \
  --output text

## List parameters
aws ssm get-parameters-by-path \
  --path "/myapp/prod/" \
  --with-decryption
```

## Useful AWS aliases

```bash
## In ~/.zsh_aliases
alias awsid='aws sts get-caller-identity'
alias awsregion='aws configure get region'
alias awsprofile='echo $AWS_PROFILE'
alias awslogin='aws sso login'
alias ecrlogs='aws logs tail /aws/lambda/'
```

---
