resource "aws_key_pair" "edxso_key" {
  key_name   = "nitin-terr"
  public_key = file("~/.ssh/id_ed25519.pub")

  tags = {
    Name = "edxso-key"
  }
}
