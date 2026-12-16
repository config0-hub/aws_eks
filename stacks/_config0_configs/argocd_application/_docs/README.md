# Argo CD Application

Run `argocd_application` after `install_argocd` installs the Application CRD. Use the same `eks_cluster`, `aws_default_region` and `argocd_namespace` (default `argocd`).

Set `application_name`, `repo_url`, `repo_path` and `target_revision` for a Git repository Argo CD can read. The Application uses the default Argo CD project and targets `destination_namespace` on the same cluster. The destination namespace must already exist unless the Git manifests create it.

Set `automated_sync` to `true` to sync automatically. Otherwise, sync the Application manually in Argo CD.
