resource "aws_vpc" "edxso_vpc" {
  cidr_block           = "10.0.0.0/16"
  enable_dns_support   = true
  enable_dns_hostnames = true

  tags = {
    Name        = "edxso-vpc"
    Description = "VPC for Edxso-studio created by Terraform"
  }
}

resource "aws_subnet" "edxso_subnet" {
  vpc_id                  = aws_vpc.edxso_vpc.id
  cidr_block              = "10.0.1.0/24"
  availability_zone       = "ap-south-1a"
  map_public_ip_on_launch = true

  tags = {
    Name        = "edxso-public-subnet"
    Description = "Public subnet for Edxso-studio"
  }
}
