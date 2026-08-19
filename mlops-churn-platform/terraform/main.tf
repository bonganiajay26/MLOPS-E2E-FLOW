terraform {
  required_version = ">= 1.6.0"
}

# Interview/demo entry point.
#
# In a real cloud deployment, add your provider and reusable modules here:
#
# module "network" {
#   source = "./modules/network"
# }
#
# module "kubernetes" {
#   source = "./modules/kubernetes"
# }
#
# module "container_registry" {
#   source = "./modules/container-registry"
# }
#
# Keep infrastructure separate from application code, but version both
# through pull requests and CI/CD controls.

output "architecture_note" {
  value = "Provision network, Kubernetes, registry, IAM and monitoring through reusable Terraform modules."
}
