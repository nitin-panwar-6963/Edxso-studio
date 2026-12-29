resource "aws_instance" "edxso_ec2" {
  ami                    = "ami-01a00762f46d584a1"
  instance_type          = "t3.medium"
  key_name               = aws_key_pair.edxso_key.key_name
  subnet_id              = aws_subnet.edxso_subnet.id
  vpc_security_group_ids = [aws_security_group.edxso_sg.id]
  user_data              = file("edxso.sh")

  root_block_device {
    volume_size           = 20
    volume_type           = "gp3"
    encrypted             = true
    delete_on_termination = true
  }

  tags = {
    Name = "edxso-studio-ec2"
  }
}
