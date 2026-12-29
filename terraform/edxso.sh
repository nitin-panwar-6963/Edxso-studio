#!/bin/bash
set -e

# 1. Docker & Git install
sudo apt update
sudo apt install -y docker.io docker-compose-v2 git
sudo systemctl enable --now docker

# 2. Repo clone
git clone https://github.com/nitin-panwar-6963/Edxso-studio.git /opt/Edxso-studio
cd /opt/Edxso-studio

# 3. .env file
cp .env.example .env

# 4. Docker Hub image pull & run
sudo docker pull nitinpanwar6963/edxso-api:latest
sudo docker compose up -d --scale worker=3
