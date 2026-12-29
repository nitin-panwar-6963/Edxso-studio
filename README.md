# 🚀 Edxso-studio | AWS Infrastructure & DevOps Automation

<div align="center">

<img src="https://img.shields.io/badge/AWS-Cloud-orange?style=for-the-badge&logo=amazonaws" />
<img src="https://img.shields.io/badge/Terraform-IaC-844FBA?style=for-the-badge&logo=terraform" />
<img src="https://img.shields.io/badge/Docker-Containers-2496ED?style=for-the-badge&logo=docker" />
<img src="https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi" />
<img src="https://img.shields.io/badge/Prometheus-Monitoring-E6522C?style=for-the-badge&logo=prometheus" />
<img src="https://img.shields.io/badge/Grafana-Dashboards-F46800?style=for-the-badge&logo=grafana" />

### Building scalable, secure and monitored cloud infrastructure.

**Terraform | AWS | Docker | Redis | FastAPI | Prometheus | Grafana | GitHub Actions**

</div>

---

## 🌐 Project Overview

Edxso-studio is a cloud infrastructure and automation project designed to deploy and manage a containerized application on AWS.

It combines Infrastructure as Code, container orchestration, background job processing, web application security, monitoring, and load testing into one DevOps workflow.

## 🏗️ 3D Infrastructure Architecture

<div align="center">

<img src="https://skillicons.dev/icons?i=aws,terraform,docker,python,redis,nginx,prometheus,grafana" />

</div>

```text
                         ┌─────────────────┐
                         │      USERS      │
                         └────────┬────────┘
                                  │
                         ┌────────▼────────┐
                         │     AWS WAF     │
                         │  Security Layer │
                         └────────┬────────┘
                                  │
                         ┌────────▼────────┐
                         │       ALB       │
                         │ Load Balancer   │
                         └────────┬────────┘
                                  │
                    ┌─────────────▼─────────────┐
                    │         AWS VPC           │
                    │                           │
                    │       PUBLIC SUBNET       │
                    │                           │
                    │       ┌──────────┐        │
                    │       │   EC2    │        │
                    │       └────┬─────┘        │
                    │            │              │
                    │   ┌────────┼────────┐     │
                    │   │        │        │     │
                    │ NGINX   FASTAPI   REDIS   │
                    │  100     8000      │      │
                    │                    │      │
                    │                RQ WORKERS │
                    │                 × 3      │
                    │                           │
                    │   ┌──────────┐ ┌────────┐ │
                    │   │PROMETHEUS│ │GRAFANA │ │
                    │   │   9090   │ │ 3000  │ │
                    │   └──────────┘ └────────┘ │
                    └───────────────────────────┘
```

## ⚡ Technology Stack

<div align="center">

| Layer | Technologies |
|:---:|:---|
| Cloud | AWS EC2, VPC, WAF, ALB |
| Infrastructure | Terraform |
| Containers | Docker, Docker Compose |
| Backend | Python, FastAPI |
| Background Jobs | Redis, RQ |
| Web Server | Nginx |
| Monitoring | Prometheus, Grafana |
| Load Testing | k6 |
| Automation | Bash, GitHub Actions |

</div>

## 📂 Project Structure

```text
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
```

## 🛡️ AWS Security — WAF

- Regional AWS WAF Web ACL.
- AWS Managed Common Rule Set.
- IP-based rate limiting.
- Configured association with Application Load Balancer.

| Configuration | Value |
|---|---|
| WAF Scope | REGIONAL |
| Managed Rules | Common Rule Set |
| Rate Limit | 1,000 requests / 5 minutes |
| Integration | Application Load Balancer |

## 🐳 Docker Deployment

Start application services:

```bash
docker compose up -d --build
```

Scale background workers:

```bash
docker compose up -d --scale worker=3
```

Check containers:

```bash
docker compose ps
```

View logs:

```bash
docker compose logs -f
```

## ☁️ Terraform Infrastructure Deployment

```bash
cd terraform

terraform init

terraform fmt -check -recursive

terraform validate

terraform plan

terraform apply
```

## ⚙️ Automated EC2 Bootstrap

The `edxso.sh` script automates:

- System package updates.
- Docker and Docker Compose installation.
- Git installation.
- Application repository cloning.
- Docker image pulling.
- Application startup with three RQ workers.

## 📊 Monitoring & Observability

<div align="center">

<img src="https://img.shields.io/badge/Prometheus-Metrics-E6522C?style=for-the-badge&logo=prometheus" />
<img src="https://img.shields.io/badge/Grafana-Visualization-F46800?style=for-the-badge&logo=grafana" />

</div>

| Component | Responsibility |
|---|---|
| Prometheus | Metrics collection |
| Grafana | Monitoring dashboards |
| alerts.yml | Alert rules |
| datasource.yml | Grafana data source |
| dashboard.yml | Dashboard provisioning |

## 📈 Load Testing

Powered by k6.

```bash
k6 run loadtest/k6_generate.js
```

Evaluate application performance under concurrent traffic.

## 🔄 CI — GitHub Actions

Terraform validation workflow:

1. Checkout repository.
2. Setup Terraform.
3. Run formatting checks.
4. Initialize Terraform without backend.
5. Validate Terraform configuration.

## 🔌 Network Configuration

| Port | Service |
|:---:|---|
| 22 | SSH |
| 100 | Nginx |
| 8000 | FastAPI |
| 3000 | Grafana |
| 9090 | Prometheus |

Restrict administrative and monitoring ports to trusted networks.

## 🧹 Infrastructure Cleanup

```bash
cd terraform

terraform destroy
```

---

<div align="center">

### ⚡ Built for Cloud. Automated with DevOps.

**AWS · Terraform · Docker · FastAPI · Redis · Prometheus · Grafana**

</div>
