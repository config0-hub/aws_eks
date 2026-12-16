from config0_publisher.terraform import TFConstructor


def run(stackargs):
    stack = newStack(stackargs)

    stack.parse.add_required(key="eks_cluster", tags="tfvar,db", types="str")
    stack.parse.add_required(key="namespace", tags="tfvar,db", types="str")
    stack.parse.add_required(key="service_account", tags="tfvar,db", types="str")
    stack.parse.add_optional(key="existing_role_arn", tags="tfvar", types="str")
    stack.parse.add_optional(key="managed_policy_arns", tags="tfvar", types="list")
    stack.parse.add_optional(key="aws_default_region", default="eu-west-1",
                             tags="tfvar,db,resource,tf_exec_env", types="str")

    stack.add_execgroup("config0-hub:::aws_eks::eks-pod-identity", "tf_execgroup")
    stack.add_substack("config0-hub:::config0_core::tf_executor")
    stack.init_variables()
    stack.init_execgroups()
    stack.init_substacks()
    stack.verify_variables()

    if bool(stack.get_attr("existing_role_arn")) == bool(stack.get_attr("managed_policy_arns")):
        raise ValueError("Supply either existing_role_arn or a nonempty managed_policy_arns list, not both")

    stack.set_variable("timeout", 800)
    tf = TFConstructor(
        stack=stack,
        execgroup_name=stack.tf_execgroup.name,
        provider="aws",
        resource_name=f"{stack.eks_cluster}-{stack.namespace}-{stack.service_account}",
        resource_type="eks_pod_identity",
    )
    tf.include(values={"aws_default_region": stack.aws_default_region})
    tf.include(keys=["role_arn", "association_arn"])
    tf.output(keys=["role_arn"])
    stack.tf_executor.insert(display=True, **tf.get())
    return stack.get_results()
