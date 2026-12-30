🚀 Edxso-Studio | AWS Infrastructure & DevOps Automation

<div align="center">

<img src="https://img.shields.io/badge/AWS-Cloud-orange?style=for-the-badge&logo=amazonaws" />
<img src="https://img.shields.io/badge/Terraform-IaC-844FBA?style=for-the-badge&logo=terraform" />
<img src="https://img.shields.io/badge/Docker-Containers-2496ED?style=for-the-badge&logo=docker" />
<img src="https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi" />
<img src="https://img.shields.io/badge/Redis-Queue-DC382D?style=for-the-badge&logo=redis" />
<img src="https://img.shields.io/badge/Prometheus-Monitoring-E6522C?style=for-the-badge&logo=prometheus" />
<img src="https://img.shields.io/badge/Grafana-Dashboard-F46800?style=for-the-badge&logo=grafana" />

Building Scalable, Secure & Automated Cloud Infrastructure

AWS | Terraform | Docker | Python | FastAPI | Redis | Prometheus | Grafana

</div>

🌐 01. Project Overview

Edxso-Studio is an AWS cloud infrastructure and DevOps automation project designed to deploy, manage, secure, and monitor containerized applications.

It combines Infrastructure as Code, containerization, background job processing, cloud security, monitoring, and automated deployment into one unified DevOps workflow.

🎯 Project Objectives
Automate AWS infrastructure provisioning using Terraform.
Deploy containerized applications using Docker.
Build backend services using FastAPI.
Process background jobs using Redis and RQ.
Protect application traffic using AWS WAF.
Monitor application and infrastructure metrics.
Automate Terraform validation using GitHub Actions.
Evaluate application performance using k6.
🏗️ 02. Cloud Infrastructure Architecture

<div align="center">

<img src="https://skillicons.dev/icons?i=aws,terraform,docker,python,redis,nginx,prometheus,grafana" />

AWS Infrastructure Topology

</div>

mermaid
flowchart TB
    U(["🌍 Internet Users"])

    W["🛡️ AWS WAF<br/>Web Security"]
    ALB["⚖️ Application Load Balancer"]

    subgraph AWS["☁️ AWS VPC"]
        subgraph EC2["🖥️ EC2 Instance"]
            N["🌐 NGINX<br/>Port 100"]
            API["⚡ FastAPI<br/>Port 8000"]
            R["🔴 Redis<br/>Job Queue"]
            Q["⚙️ RQ Workers<br/>3 Workers"]

            P["📊 Prometheus<br/>Port 9090"]
            G["📈 Grafana<br/>Port 3000"]

            N --> API
            API --> R
            R --> Q
        end
    end

    U --> W
    W --> ALB
    ALB --> N

    API -. Metrics .-> P
    P --> G

    classDef security fill:#422006,stroke:#f59e0b,color:#fff
    classDef cloud fill:#102a43,stroke:#38bdf8,color:#fff
    classDef service fill:#172554,stroke:#818cf8,color:#fff
    classDef monitor fill:#064e3b,stroke:#34d399,color:#fff

    class W security
    class ALB,EC2 cloud
    class N,API,R,Q service
    class P,G monitor

⚡ 03. Technology Stack
Technology	Purpose
☁️ AWS	Cloud Infrastructure
🏗️ Terraform	Infrastructure as Code
🐳 Docker	Containerization
🐍 Python	Backend Development
⚡ FastAPI	API Framework
🔴 Redis	Background Job Queue
🌐 Nginx	Web Server
📊 Prometheus	Metrics Collection
📈 Grafana	Monitoring Dashboard
🔥 k6	Load Testing
🔄 GitHub Actions	CI Automation
📂 04. Project Structure
text
Edxso-studio/
│
├── api/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app/
│       ├── __init__.py
│       ├── main.py
│       ├── store.py
│       ├── telemetry.py
│       └── worker_jobs.py
│
├── web/
│   └── index.html
│
├── monitoring/
│   ├── alerts.yml
│   ├── prometheus.yml
│   └── grafana/
│       └── provisioning/
│           ├── dashboards/
│           │   └── dashboard.yml
│           └── datasources/
│               └── datasource.yml
│
├── loadtest/
│   └── k6_generate.js
│
├── terraform/
│   ├── ec2.tf
│   ├── edxso.sh
│   ├── internet-gateway.tf
│   ├── key-pair.tf
│   ├── output.tf
│   ├── route.tf
│   ├── security-group.tf
│   ├── terraform.tf
│   ├── vpc-subnet.tf
│   └── waf.tf
│
├── docker-compose.yml
└── README.md

🛡️ 05. AWS Security – WAF

<div align="center">

<img src="https://img.shields.io/badge/AWS_WAF-REGIONAL-orange?style=for-the-badge&logo=amazonaws" />

</div>

AWS WAF provides an additional security layer for filtering web traffic.

Configuration	Value
WAF Scope	REGIONAL
Managed Rules	Common Rule Set
Rate Limit	1,000 requests / 5 minutes
Integration	Application Load Balancer
Protection	Web Traffic Filtering
Security Features
AWS Managed Common Rule Set.
IP-based rate limiting.
Regional Web ACL.
Application Load Balancer association.
Security Recommendations
Restrict SSH access to trusted IP addresses.
Keep Redis private.
Protect Grafana and Prometheus endpoints.
Avoid exposing administrative ports.
Use secure environment variables.
Enable HTTPS in production.
🐳 06. Docker Deployment

<div align="center">

<img src="https://skillicons.dev/icons?i=docker" />

Containerized Application Deployment

![Docker Hub](https://img.shields.io/badge/Docker_Hub-Edxso_API-2496ED?style=for-the-badge&logo=docker)

</div>

Pull Docker Image
bash
docker pull nitinpanwar6963/edxso-api:latest

Start Application
bash
docker compose up -d --build

Scale Background Workers
bash
docker compose up -d --scale worker=3

Check Containers
bash
docker compose ps

View Logs
bash
docker compose logs -f

Stop Services
bash
docker compose down

☁️ 07. Terraform Infrastructure

<div align="center">

<img src="https://skillicons.dev/icons?i=terraform,aws" />

Infrastructure as Code

</div>

Initialize Terraform
bash
cd terraform
terraform init

Format Configuration
bash
terraform fmt -check -recursive

Validate Configuration
bash
terraform validate

Generate Infrastructure Plan
bash
terraform plan

Deploy Infrastructure
bash
terraform apply


Review the infrastructure plan before approving deployment.

⚙️ 08. Automated EC2 Bootstrap

The edxso.sh script automates EC2 initialization and application deployment.

Automation Tasks
System package updates.
Docker installation.
Docker Compose installation.
Git installation.
Application repository cloning.
Docker image pulling.
Application startup.
Three RQ worker configuration.
📊 09. Monitoring & Observability

<div align="center">

<img src="https://img.shields.io/badge/Prometheus-Metrics-E6522C?style=for-the-badge&logo=prometheus" />
<img src="https://img.shields.io/badge/Grafana-Dashboards-F46800?style=for-the-badge&logo=grafana" />

</div>

Component	Responsibility
Prometheus	Metrics Collection
Grafana	Monitoring Dashboards
alerts.yml	Alert Rules
prometheus.yml	Prometheus Configuration
datasource.yml	Grafana Data Source
dashboard.yml	Dashboard Provisioning
Monitoring Objectives
Application metrics collection.
Infrastructure visibility.
Service monitoring.
Performance observation.
Alert management.
Dashboard visualization.
📈 10. Load Testing – k6

<div align="center">

<img src="https://skillicons.dev/icons?i=k6" />

Application Performance Testing

</div>

Execute Load Test
bash
k6 run loadtest/k6_generate.js

Performance Evaluation
HTTP request performance.
Response time.
Request success rate.
Concurrent traffic handling.
Application performance under load.
🔄 11. CI Automation – GitHub Actions

<div align="center">

<img src="https://skillicons.dev/icons?i=githubactions" />

</div>

CI Workflow
Checkout repository.
Set up Terraform.
Run formatting checks.
Initialize Terraform without backend.
Validate Terraform configuration.
Benefits
Automated Terraform validation.
Consistent infrastructure formatting.
Early configuration error detection.
Improved development workflow.
🔌 12. Network Configuration
Port	Service
22	SSH
100	Nginx
8000	FastAPI
3000	Grafana
9090	Prometheus
🔐 Security: Administrative and monitoring ports should only be accessible from trusted networks. Redis should not be publicly exposed.
🧹 13. Infrastructure Cleanup

To remove Terraform-managed infrastructure:

bash
cd terraform
terraform destroy


Review the destruction plan before confirming.

🚀 14. Future Improvements
HTTPS using AWS Certificate Manager.
AWS Auto Scaling Groups.
Multi-AZ deployment.
Centralized logging.
AWS CloudWatch integration.
AWS Secrets Manager.
Remote Terraform state.
Automated security scanning.
Advanced CI/CD pipelines.
👨‍💻 15. Project Highlights
Capability	Implementation
Cloud Infrastructure	AWS
Infrastructure Automation	Terraform
Containerization	Docker
Backend Development	FastAPI
Background Processing	Redis + RQ
Web Security	AWS WAF
Monitoring	Prometheus
Visualization	Grafana
Load Testing	k6
CI Automation	GitHub Actions

<div align="center">

⚡ BUILT FOR CLOUD.
🔥 AUTOMATED WITH DEVOPS.
EDXSO-STUDIO

AWS · TERRAFORM · DOCKER · FASTAPI · REDIS

PROMETHEUS · GRAFANA · GITHUB ACTIONS

<img src="https://img.shields.io/badge/CLOUD-ENGINEERING-blue?style=for-the-badge" />
<img src="https://img.shields.io/badge/DEVOPS-AUTOMATION-purple?style=for-the-badge" />

⭐ Thanks for visiting Edxso-Studio!

</div>
