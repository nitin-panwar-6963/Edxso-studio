resource "aws_route_table" "edxso_rt" {
  vpc_id = aws_vpc.edxso_vpc.id

  route {
    cidr_block = "0.0.0.0/0"
    gateway_id = aws_internet_gateway.edxso_igw.id
  }

  tags = {
    Name = "edxso-rt"
  }
}

resource "aws_route_table_association" "edxso_rta" {
  subnet_id      = aws_subnet.edxso_subnet.id
  route_table_id = aws_route_table.edxso_rt.id
}
