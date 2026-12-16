from config0_publisher.terraform import TFConstructor


def run(stackargs):
    stack = newStack(stackargs)

    stack.parse.add_required(key="eks_cluster", tags="tfvar,db", types="str")
    stack.parse.add_required(key="application_name", tags="tfvar,db", types="str")
    stack.parse.add_required(key="repo_url", tags="tfvar,db", types="str")
    stack.parse.add_required(key="repo_path", tags="tfvar,db", types="str")
    stack.parse.add_required(key="target_revision", tags="tfvar,db", types="str")
    stack.parse.add_required(key="destination_namespace", tags="tfvar,db", types="str")
    stack.parse.add_optional(key="automated_sync", default=False, tags="tfvar,db", types="bool")
    stack.parse.add_optional(key="argocd_namespace", default="argocd", tags="tfvar,db", types="str")
    stack.parse.add_optional(key="aws_default_region", default="eu-west-1",
                             tags="tfvar,db,resource,tf_exec_env", types="str")

    stack.add_execgroup("config0-hub:::aws_eks::argocd-application", "tf_execgroup")
    stack.add_substack("config0-hub:::config0_core::tf_executor")
    stack.init_variables()
    stack.init_execgroups()
    stack.init_substacks()
    stack.verify_variables()

    stack.set_variable("timeout", 800)
    tf = TFConstructor(
        stack=stack,
        execgroup_name=stack.tf_execgroup.name,
        provider="aws",
        resource_name=f"{stack.eks_cluster}-{stack.argocd_namespace}-{stack.application_name}",
        resource_type="argocd_application",
    )
    tf.include(values={"aws_default_region": stack.aws_default_region})
    stack.tf_executor.insert(display=True, **tf.get())
    return stack.get_results()
