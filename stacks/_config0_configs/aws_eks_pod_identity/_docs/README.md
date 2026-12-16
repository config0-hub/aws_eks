# EKS Pod Identity

Use `aws_eks_pod_identity` once per `eks_cluster`, `namespace` and `service_account`. Set `aws_default_region` to the cluster region. The workload must use that service account. Install `eks-pod-identity-agent` once per cluster unless EKS Auto Mode provides it.

Supply `existing_role_arn` for a role that already trusts `pods.eks.amazonaws.com` for `sts:AssumeRole` and `sts:TagSession`, or supply `managed_policy_arns` as a nonempty list to create a role. The stack does not change an existing role.

A later stack can select the `eks_pod_identity` resource by cluster, namespace and service account and read `role_arn`.
