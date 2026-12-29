resource "aws_internet_gateway" "edxso_igw" {
  vpc_id = aws_vpc.edxso_vpc.id

  tags = {
    Name = "edxso-igw"
  }
}
