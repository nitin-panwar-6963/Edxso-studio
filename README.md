🚀 Edxso-Studio | AWS Infrastructure & DevOps Automation

<div align="center">

!AWS !Terraform !Docker !FastAPI !Redis !Prometheus !Grafana

Building Scalable, Secure & Automated Cloud Infrastructure

Terraform | AWS | Docker | Python | FastAPI | Redis | Prometheus | Grafana

</div>

🌐 Project Overview

Edxso-Studio is an AWS cloud infrastructure and DevOps automation project designed to deploy, manage, secure, and monitor containerized applications.

The project integrates Infrastructure as Code (IaC), containerization, background job processing, cloud security, monitoring, and automated deployment into a unified DevOps workflow.

🎯 Project Objectives
Automate AWS infrastructure provisioning using Terraform.
Deploy containerized applications using Docker.
Implement scalable backend services with FastAPI.
Process background jobs using Redis and RQ workers.
Protect application traffic using AWS WAF.
Monitor infrastructure and application metrics.
Automate infrastructure validation using GitHub Actions.
Evaluate application performance using k6.
🏗️ Cloud Infrastructure Architecture

<div align="center">

!Architecture Technologies

</div>

Architecture Flow
text
                    ┌─────────────────┐
                    │      USERS      │
                    └────────┬────────┘
                             │
                    ┌────────▼────────┐
                    │     AWS WAF     │
                    │ Security Layer  │
                    └────────┬────────┘
                             │
                    ┌────────▼────────┐
                    │       ALB       │
                    │ Load Balancer   │
                    └────────┬────────┘
                             │
              ┌──────────────▼──────────────┐
              │           AWS VPC           │
              │                             │
              │        EC2 INSTANCE         │
              │                             │
              │  ┌───────────────────────┐  │
              │  │       NGINX           │  │
              │  │       Port 100        │  │
              │  └──────────┬────────────┘  │
              │             │               │
              │  ┌──────────▼────────────┐  │
              │  │       FASTAPI         │  │
              │  │       Port 8000       │  │
              │  └──────────┬────────────┘  │
              │             │               │
              │  ┌──────────▼────────────┐  │
              │  │        REDIS          │  │
              │  │     Job Queue         │  │
              │  └──────────┬────────────┘  │
              │             │               │
              │       ┌─────▼─────┐         │
              │       │ RQ WORKERS│         │
              │       │    × 3    │         │
              │       └───────────┘         │
              │                             │
              │  ┌───────────┐ ┌─────────┐  │
              │  │PROMETHEUS │ │ GRAFANA │  │
              │  │   9090    │ │  3000   │  │
              │  └───────────┘ └─────────┘  │
              └─────────────────────────────┘

⚡ Technology Stack
Layer	Technologies
Cloud Infrastructure	AWS EC2, VPC, WAF, ALB
Infrastructure as Code	Terraform
Containerization	Docker, Docker Compose
Backend	Python, FastAPI
Background Processing	Redis, RQ
Web Server	Nginx
Monitoring	Prometheus
Visualization	Grafana
Load Testing	k6
Automation	Bash, GitHub Actions
📂 Project Structure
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

🛡️ AWS Security – Web Application Firewall

AWS WAF provides an additional security layer to help protect the application against common web attacks and excessive request traffic.

WAF Configuration
Configuration	Value
WAF Scope	REGIONAL
Managed Rules	AWS Common Rule Set
Rate Limiting	1,000 requests / 5 minutes
Integration	Application Load Balancer
Protection	Web traffic filtering
Security Best Practices
Use AWS security groups with minimum required access.
Restrict SSH access to trusted IP addresses.
Keep monitoring interfaces private.
Avoid exposing Redis publicly.
Use secure environment variables for application secrets.
Enable HTTPS for production traffic.
🐳 Docker Deployment

Docker is used to package and run application services in isolated containers.

Pull Docker Image
bash
docker pull nitinpanwar6963/edxso-api:latest

Start Application
bash
docker compose up -d --build

Scale Background Workers
bash
docker compose up -d --scale worker=3

Check Running Containers
bash
docker compose ps

View Application Logs
bash
docker compose logs -f

Docker Hub Repository

View Edxso API on Docker Hub

☁️ Terraform – Infrastructure Provisioning

Terraform automates AWS infrastructure creation and management.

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

Deploy AWS Infrastructure
bash
terraform apply


Review the infrastructure plan before approving deployment.

⚙️ Automated EC2 Bootstrap

The edxso.sh script automates the EC2 application setup process.

Automation Tasks
Update system packages.
Install Docker.
Install Docker Compose.
Install Git.
Clone the application repository.
Pull the required Docker image.
Start application services.
Configure three RQ background workers.

This reduces manual configuration and helps maintain a consistent deployment process.

📊 Monitoring & Observability

The project uses Prometheus and Grafana to collect and visualize application metrics.

<div align="center">

!Prometheus !Grafana

</div>

Monitoring Components
Component	Responsibility
Prometheus	Metrics collection
Grafana	Monitoring dashboards
alerts.yml	Alert rule configuration
prometheus.yml	Prometheus configuration
datasource.yml	Grafana data source
dashboard.yml	Dashboard provisioning
Monitoring Objectives
Application performance monitoring.
Infrastructure resource visibility.
Service availability monitoring.
Metrics visualization.
Alert rule management.
📈 Load Testing with k6

The project includes k6-based load testing to evaluate application performance under concurrent traffic.

Execute Load Test
bash
k6 run loadtest/k6_generate.js

Performance Evaluation
HTTP request performance.
Response time.
Request success rate.
Concurrent traffic handling.
Application behavior under load.
🔄 CI Automation – GitHub Actions

GitHub Actions automates Terraform configuration validation.

CI Workflow
Checkout repository.
Set up Terraform.
Check Terraform formatting.
Initialize Terraform without backend.
Validate Terraform configuration.

This workflow helps detect configuration issues before infrastructure deployment.

🔌 Network Configuration
Port	Service
22	SSH
100	Nginx
8000	FastAPI
3000	Grafana
9090	Prometheus

Security Note: Administrative and monitoring ports should only be accessible from trusted networks. Redis should remain private.

🧹 Infrastructure Cleanup

To remove Terraform-managed infrastructure:

bash
cd terraform

terraform destroy


Review the destruction plan carefully before confirming.

🚀 Future Improvements
Implement HTTPS using AWS Certificate Manager.
Introduce Auto Scaling Groups.
Deploy workloads across multiple Availability Zones.
Add centralized logging.
Integrate AWS CloudWatch.
Implement automated application deployment.
Introduce remote Terraform state management.
Add automated security scanning.
Improve secrets management with AWS Secrets Manager.
👨‍💻 Project Highlights
Capability	Implementation
Cloud Infrastructure	AWS
Infrastructure Automation	Terraform
Application Deployment	Docker
Backend Development	FastAPI
Background Processing	Redis + RQ
Web Security	AWS WAF
Monitoring	Prometheus + Grafana
Load Testing	k6
CI Automation	GitHub Actions

<div align="center">

⚡ Built for Cloud. Automated with DevOps.

Edxso-Studio – AWS Infrastructure & DevOps Automation

AWS · Terraform · Docker · FastAPI · Redis · Prometheus · Grafana

⭐ If you find this project useful, consider giving it a star!

</div>
