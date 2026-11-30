# Terraform

**Category:** [Cloud setup index](README.md)

## Install

```bash
brew install terraform             # macOS
brew install terragrunt            # DRY wrapper
brew install tfsec                 # security scanner
brew install infracost             # cost estimation

## or via tfenv (manage multiple versions)
brew install tfenv
tfenv install 1.10.0
tfenv use 1.10.0

terraform --version
```

## Core commands

```bash
## Initialize (download providers)
terraform init
terraform init -upgrade           # upgrade providers

## Plan (preview changes)
terraform plan
terraform plan -out=tfplan        # save plan to file

## Apply
terraform apply
terraform apply tfplan            # apply saved plan
terraform apply -auto-approve     # skip confirmation (CI)

## Destroy
terraform destroy
terraform destroy -target aws_instance.web

## State management
terraform state list              # list resources in state
terraform state show aws_s3_bucket.main
terraform state mv old_name new_name
terraform state rm aws_instance.removed

## Format and validate
terraform fmt                     # auto-format .tf files
terraform fmt -recursive          # all subdirectories
terraform validate

## Import existing resource
terraform import aws_s3_bucket.mybucket my-existing-bucket

## Workspace (environments)
terraform workspace list
terraform workspace new staging
terraform workspace select prod
```

## Basic structure

```
infra/
├── main.tf
├── variables.tf
├── outputs.tf
├── versions.tf
├── terraform.tfvars
└── modules/
    └── vpc/
        ├── main.tf
        ├── variables.tf
        └── outputs.tf
```

**`versions.tf`**:

```hcl
terraform {
  required_version = ">= 1.10"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }

  backend "s3" {
    bucket         = "my-terraform-state"
    key            = "prod/terraform.tfstate"
    region         = "us-east-1"
    encrypt        = true
    dynamodb_table = "terraform-locks"
  }
}

provider "aws" {
  region  = var.region
  profile = var.aws_profile
}
```

**`variables.tf`**:

```hcl
variable "region" {
  description = "AWS region"
  type        = string
  default     = "us-east-1"
}

variable "environment" {
  description = "Environment name"
  type        = string
  validation {
    condition     = contains(["dev", "staging", "prod"], var.environment)
    error_message = "Environment must be dev, staging, or prod."
  }
}

variable "common_tags" {
  description = "Common tags for all resources"
  type        = map(string)
  default     = {}
}
```

**`main.tf`** example:

```hcl
module "vpc" {
  source  = "terraform-aws-modules/vpc/aws"
  version = "~> 5.0"

  name = "${var.environment}-vpc"
  cidr = "10.0.0.0/16"

  azs             = ["us-east-1a", "us-east-1b", "us-east-1c"]
  private_subnets = ["10.0.1.0/24", "10.0.2.0/24", "10.0.3.0/24"]
  public_subnets  = ["10.0.101.0/24", "10.0.102.0/24", "10.0.103.0/24"]

  enable_nat_gateway = true
  single_nat_gateway = var.environment != "prod"

  tags = var.common_tags
}

resource "aws_s3_bucket" "app" {
  bucket = "${var.environment}-myapp-assets"

  tags = merge(var.common_tags, {
    Name = "App Assets"
  })
}

resource "aws_s3_bucket_versioning" "app" {
  bucket = aws_s3_bucket.app.id
  versioning_configuration {
    status = "Enabled"
  }
}
```

---
