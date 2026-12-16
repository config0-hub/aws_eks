terraform {
  required_version = ">= 1.1.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.30"
    }
  }
}

variable "aws_default_region" { type = string }
variable "eks_cluster" { type = string }
variable "namespace" { type = string }
variable "service_account" { type = string }

variable "existing_role_arn" {
  type    = string
  default = null
}

variable "managed_policy_arns" {
  type    = set(string)
  default = []
}

provider "aws" {
  region = var.aws_default_region
  default_tags {
    tags = { orchestrated_by = "config0" }
  }
}

resource "aws_iam_role" "workload" {
  count       = length(var.managed_policy_arns) > 0 ? 1 : 0
  name_prefix = "eks-pod-identity-"
  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect    = "Allow"
      Principal = { Service = "pods.eks.amazonaws.com" }
      Action    = ["sts:AssumeRole", "sts:TagSession"]
    }]
  })
}

resource "aws_iam_role_policy_attachment" "workload" {
  for_each   = var.managed_policy_arns
  role       = aws_iam_role.workload[0].name
  policy_arn = each.value
}

resource "aws_eks_pod_identity_association" "workload" {
  cluster_name    = var.eks_cluster
  namespace       = var.namespace
  service_account = var.service_account
  role_arn        = length(aws_iam_role.workload) > 0 ? aws_iam_role.workload[0].arn : var.existing_role_arn
}

output "role_arn" {
  value = aws_eks_pod_identity_association.workload.role_arn
}

output "association_arn" {
  value = aws_eks_pod_identity_association.workload.association_arn
}
