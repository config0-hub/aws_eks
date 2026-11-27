# AWS EKS Cluster and Node Group Stack

## Description
This stack automates the creation of an EKS (Elastic Kubernetes Service) cluster on AWS along with a managed node group. It handles both the control plane setup and worker node provisioning through a streamlined workflow.

## Variables

### Required Variables
| Name | Description | Default |
|------|-------------|---------|
| eks_cluster | EKS cluster name | &nbsp; |
| vpc_name | VPC network name | &nbsp; |
| general_external_dns_role_name | IAM role name for External DNS | &nbsp; |
| domain_filters | Comma-separated domains whose DNS records External DNS manages | null |

### Optional Variables
| Name | Description | Default |
|------|-------------|---------|
| tf_runtime | Terraform runtime version | tofu:1.10.6 |
| aws_default_region | Default AWS region | us-west-1 |
| cloud_tags_hash | Resource tags for cloud provider | null |
| remote_stateful_bucket | S3 bucket for Terraform state | null |
| external_dns_policy | DNS record update policy (upsert-only/sync) | upsert-only |

## Dependencies

### Substacks
- [config0-hub:::aws_eks::aws_eks_cluster](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/stacks/config0-hub/aws_eks_cluster/default)
- [config0-hub:::aws_eks::aws_eks_nodegroup](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/stacks/config0-hub/aws_eks_nodegroup/default)

### Execgroups
- [config0-hub:::aws_eks::eks-cluster](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/exec/groups/config0-hub/aws_eks/eks-cluster/default)

## License
<pre>
Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
</pre>