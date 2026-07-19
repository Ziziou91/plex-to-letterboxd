terraform {
  required_version = ">= 1.6.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }

  backend "s3" {
    bucket         = "plex-to-letterboxd-tfstate"
    key            = "terraform.tfstate"
    region         = "eu-west-2"
    encrypt        = true
    dynamodb_table = "plex-to-letterboxd-tfstate-lock"
    profile        = "plex-to-letterboxd"
  }
}

provider "aws" {
  region  = var.aws_region
  profile = var.aws_profile
}
