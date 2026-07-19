variable "aws_profile" {
  description = "AWS CLI named profile to use for authentication"
  type        = string
  default     = "plex-to-letterboxd"
}

variable "aws_region" {
  description = "AWS region to deploy resources into"
  type        = string
  default     = "eu-west-2"
}

variable "project" {
  description = "Project name, used as a prefix for all resource names"
  type        = string
  default     = "plex-to-letterboxd"
}

variable "environment" {
  description = "Deployment environment (test or live)"
  type        = string
  default     = "test"

  validation {
    condition     = contains(["test", "live"], var.environment)
    error_message = "environment must be 'test' or 'live'."
  }
}
