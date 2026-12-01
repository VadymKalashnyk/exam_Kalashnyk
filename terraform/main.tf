terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0.2"
    }
  }
}

provider "docker" {}
`
variable "dockerhub_username" {
  type = string
  default = "kalashnykv"
}

resource "docker_image" "tax_app_image" {
  name = "${var.dockerhub_username}/tax-calculator:latest"
}

resource "docker_container" "tax_app_container" {
  name  = "tax-calculator-web"
  image = docker_image.tax_app_image.image_id
  ports {
    internal = 8080
    external = 8080
  }
}
