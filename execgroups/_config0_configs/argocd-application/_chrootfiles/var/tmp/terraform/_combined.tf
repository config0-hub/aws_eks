terraform {
  required_version = ">= 1.1.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
    kubernetes = {
      source  = "hashicorp/kubernetes"
      version = ">= 2.11.0"
    }
  }
}

variable "aws_default_region" { type = string }
variable "eks_cluster" { type = string }
variable "argocd_namespace" { type = string }
variable "application_name" { type = string }
variable "repo_url" { type = string }
variable "repo_path" { type = string }
variable "target_revision" { type = string }
variable "destination_namespace" { type = string }
variable "automated_sync" { type = bool }

provider "aws" {
  region = var.aws_default_region
}

data "aws_eks_cluster" "eks" {
  name = var.eks_cluster
}

data "aws_eks_cluster_auth" "eks" {
  name = data.aws_eks_cluster.eks.name
}

provider "kubernetes" {
  host                   = data.aws_eks_cluster.eks.endpoint
  cluster_ca_certificate = base64decode(data.aws_eks_cluster.eks.certificate_authority[0].data)
  token                  = data.aws_eks_cluster_auth.eks.token
}

resource "kubernetes_manifest" "application" {
  manifest = {
    apiVersion = "argoproj.io/v1alpha1"
    kind       = "Application"
    metadata = {
      name      = var.application_name
      namespace = var.argocd_namespace
    }
    spec = {
      project = "default"
      source = {
        repoURL        = var.repo_url
        path           = var.repo_path
        targetRevision = var.target_revision
      }
      destination = {
        server    = "https://kubernetes.default.svc"
        namespace = var.destination_namespace
      }
      syncPolicy = {
        automated = { enabled = var.automated_sync }
      }
    }
  }
}
