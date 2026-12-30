Edxso-Studio | AWS Infrastructure & DevOps Automation

<div align="center">

!AWS !Terraform !Docker !FastAPI !Prometheus !Grafana

Building Scalable, Secure & Automated Cloud Infrastructure

</div>

🌐 Project Overview

Edxso-Studio is an AWS-based DevOps automation project designed to deploy, secure, and monitor containerized applications using Infrastructure as Code and modern cloud technologies.

🏗️ AWS Architecture
mermaid
flowchart TD
    U(["Internet Users"])
    W["AWS WAF"]
    ALB["Application Load Balancer"]

    subgraph AWS["AWS Cloud - VPC"]
        subgraph EC2["EC2 Instance"]
            N["NGINX :100"]
            API["FastAPI :8000"]
            R["Redis"]
            Q["RQ Workers x 3"]
            P["Prometheus :9090"]
            G["Grafana :3000"]

            N --> API
            API --> R
            R --> Q
            API --> P
            P --> G
        end
    end

    U --> W --> ALB --> N

⚡ Technology Stack
Category	Technologies
Cloud	AWS EC2, VPC, WAF, ALB
IaC	Terraform
Containers	Docker, Docker Compose
Backend	Python, FastAPI
Background Jobs	Redis, RQ
Web Server	NGINX
Monitoring	Prometheus, Grafana
Testing	k6
CI	GitHub Actions
🚀 Key Features
Automated AWS infrastructure provisioning.
Docker-based application deployment.
Redis-powered background processing.
AWS WAF security and rate limiting.
Prometheus metrics collection.
Grafana monitoring dashboards.
Terraform validation using GitHub Actions.
Performance testing with k6.
🐳 Docker Deployment

Docker Hub: Edxso API Repository

bash
docker pull nitinpanwar6963/edxso-api:latest

docker compose up -d --build

docker compose up -d --scale worker=3

☁️ Terraform Deployment
bash
cd terraform

terraform init
terraform fmt -check -recursive
terraform validate
terraform plan
terraform apply

📊 Monitoring
Tool	Purpose
Prometheus	Metrics collection
Grafana	Monitoring dashboards
alerts.yml	Alert configuration
📂 Project Structure
text
Edxso-studio/
├── api/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app/
├── web/
│   └── index.html
├── monitoring/
│   ├── alerts.yml
│   ├── prometheus.yml
│   └── grafana/
├── loadtest/
│   └── k6_generate.js
├── terraform/
│   ├── ec2.tf
│   ├── waf.tf
│   ├── security-group.tf
│   └── edxso.sh
├── docker-compose.yml
└── README.md

🔐 Security
Restrict SSH access to trusted IP addresses.
Keep Redis private.
Restrict monitoring ports.
Use secure environment variables.
Enable HTTPS in production.
🧹 Infrastructure Cleanup
bash
cd terraform
terraform destroy


<div align="center">

EDXSO-STUDIO

Built for Cloud. Automated with DevOps.

AWS • Terraform • Docker • FastAPI • Redis • Prometheus • Grafana

</div>
