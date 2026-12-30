<!-- ===================================================== -->

<!-- EDXSO-STUDIO | AWS CLOUD & DEVOPS AUTOMATION -->

<!-- ===================================================== -->

<div align="center">

<h1>🚀 EDXSO-STUDIO</h1>

<h3>AWS Infrastructure & DevOps Automation</h3>

<p>
Building Scalable • Secure • Automated Cloud Infrastructure
</p>

<img src="https://img.shields.io/badge/AWS-Cloud-orange?style=for-the-badge&logo=amazonaws" />
<img src="https://img.shields.io/badge/TERRAFORM-IaC-844FBA?style=for-the-badge&logo=terraform" />
<img src="https://img.shields.io/badge/DOCKER-Containers-2496ED?style=for-the-badge&logo=docker" />
<img src="https://img.shields.io/badge/FASTAPI-Backend-009688?style=for-the-badge&logo=fastapi" />
<img src="https://img.shields.io/badge/REDIS-Queue-DC382D?style=for-the-badge&logo=redis" />
<img src="https://img.shields.io/badge/PROMETHEUS-Monitoring-E6522C?style=for-the-badge&logo=prometheus" />
<img src="https://img.shields.io/badge/GRAFANA-Dashboard-F46800?style=for-the-badge&logo=grafana" />

<br/><br/>

<img src="https://skillicons.dev/icons?i=aws,terraform,docker,python,redis,nginx,prometheus,grafana,githubactions" />

<br/><br/>

<strong>⚡ CLOUD ENGINEERING | DEVOPS | INFRASTRUCTURE AUTOMATION</strong>

</div>

<h2 align="center">🌐 01 | PROJECT OVERVIEW</h2>

<div align="center">

<table>
<tr>
<td align="center">
<h3>☁️ CLOUD</h3>
AWS Infrastructure
</td>
<td align="center">
<h3>⚙️ AUTOMATION</h3>
Terraform IaC
</td>
<td align="center">
<h3>🐳 DEPLOYMENT</h3>
Docker Containers
</td>
</tr>
<tr>
<td align="center">
<h3>📊 MONITORING</h3>
Prometheus
</td>
<td align="center">
<h3>📈 VISUALIZATION</h3>
Grafana
</td>
<td align="center">
<h3>🛡️ SECURITY</h3>
AWS WAF
</td>
</tr>
</table>

</div>

Edxso-Studio is an AWS cloud infrastructure and DevOps automation project designed to deploy, manage, secure, and monitor containerized applications.

The project combines:

Infrastructure as Code.
AWS cloud provisioning.
Docker containerization.
FastAPI backend services.
Redis-based background processing.
AWS WAF security.
Prometheus monitoring.
Grafana dashboards.
GitHub Actions automation.
k6 performance testing.

<h2 align="center">🏗️ 02 | 3D CLOUD ARCHITECTURE</h2>

<div align="center">

<img src="https://skillicons.dev/icons?i=aws,terraform,docker,python,redis,nginx,prometheus,grafana" />

<h3>☁️ AWS INFRASTRUCTURE TOPOLOGY</h3>

</div>

text
                     🌍 INTERNET
                          |
                     👥 USERS
                          |
                    ┌───────────┐
                    │  AWS WAF  │
                    │ SECURITY  │
                    └─────┬─────┘
                          |
                    ┌─────▼─────┐
                    │    ALB    │
                    │   LOAD    │
                    │ BALANCER  │
                    └─────┬─────┘
                          |
              ╔══════════▼══════════╗
              ║       AWS VPC       ║
              ║                    ║
              ║    ┌──────────┐    ║
              ║    │ EC2      │    ║
              ║    │ INSTANCE │    ║
              ║    └────┬─────┘    ║
              ║         │          ║
              ║   ┌─────▼─────┐    ║
              ║   │   NGINX   │    ║
              ║   │  PORT 100 │    ║
              ║   └─────┬─────┘    ║
              ║         │          ║
              ║   ┌─────▼─────┐    ║
              ║   │  FASTAPI  │    ║
              ║   │ PORT 8000 │    ║
              ║   └─────┬─────┘    ║
              ║         │          ║
              ║   ┌─────▼─────┐    ║
              ║   │   REDIS   │    ║
              ║   │ JOB QUEUE │    ║
              ║   └─────┬─────┘    ║
              ║         │          ║
              ║   ┌─────▼─────┐    ║
              ║   │ RQ WORKER │    ║
              ║   │    × 3    │    ║
              ║   └───────────┘    ║
              ║                    ║
              ║ ┌────────┐ ┌──────┐ ║
              ║ │PROMETHEUS││GRAFANA│║
              ║ │  9090  │ │ 3000 │ ║
              ║ └────────┘ └──────┘ ║
              ╚════════════════════╝


<h2 align="center">⚡ 03 | TECHNOLOGY STACK</h2>

<div align="center">

<table>
<tr>
<th>TECHNOLOGY</th>
<th>ROLE</th>
</tr>
<tr>
<td>☁️ AWS</td>
<td>Cloud Infrastructure</td>
</tr>
<tr>
<td>🏗️ Terraform</td>
<td>Infrastructure as Code</td>
</tr>
<tr>
<td>🐳 Docker</td>
<td>Containerization</td>
</tr>
<tr>
<td>🐍 Python</td>
<td>Backend Development</td>
</tr>
<tr>
<td>⚡ FastAPI</td>
<td>API Framework</td>
</tr>
<tr>
<td>🔴 Redis</td>
<td>Background Job Queue</td>
</tr>
<tr>
<td>🌐 Nginx</td>
<td>Web Server</td>
</tr>
<tr>
<td>📊 Prometheus</td>
<td>Metrics Collection</td>
</tr>
<tr>
<td>📈 Grafana</td>
<td>Monitoring Dashboard</td>
</tr>
<tr>
<td>🔥 k6</td>
<td>Load Testing</td>
</tr>
<tr>
<td>🔄 GitHub Actions</td>
<td>CI Automation</td>
</tr>
</table>

</div>

<h2 align="center">📂 04 | PROJECT STRUCTURE</h2>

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


<h2 align="center">🛡️ 05 | AWS SECURITY</h2>

<div align="center">

<h3>🔐 WEB APPLICATION FIREWALL</h3>

<img src="https://img.shields.io/badge/AWS_WAF-REGIONAL-orange?style=for-the-badge&logo=amazonaws" />

</div>

Configuration	Value
WAF Scope	REGIONAL
Managed Rules	Common Rule Set
Rate Limit	1,000 requests / 5 minutes
Integration	Application Load Balancer
Protection	Web traffic filtering

Security Features

AWS Managed Common Rule Set.
IP-based rate limiting.
Regional Web ACL.
Application Load Balancer association.

Security Recommendations

Restrict SSH to trusted IP addresses.
Keep Redis private.
Protect Grafana and Prometheus endpoints.
Avoid exposing administrative ports.
Use secure environment variables.
Enable HTTPS in production.

<h2 align="center">🐳 06 | DOCKER DEPLOYMENT</h2>

<div align="center">

<img src="https://skillicons.dev/icons?i=docker" />

<h3>CONTAINERIZED APPLICATION</h3>

<a href="https://hub.docker.com/r/nitinpanwar6963/edxso-api">
<img src="https://img.shields.io/badge/DOCKER_HUB-EDXSO--API-2496ED?style=for-the-badge&logo=docker" />
</a>

</div>

Pull Image

bash
docker pull nitinpanwar6963/edxso-api:latest


Start Services

bash
docker compose up -d --build


Scale Workers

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


<h2 align="center">☁️ 07 | TERRAFORM INFRASTRUCTURE</h2>

<div align="center">

<img src="https://skillicons.dev/icons?i=terraform,aws" />

<h3>INFRASTRUCTURE AS CODE</h3>

</div>

bash
cd terraform

terraform init

terraform fmt -check -recursive

terraform validate

terraform plan

terraform apply


Terraform automates AWS infrastructure provisioning and management.

<h2 align="center">⚙️ 08 | EC2 AUTOMATION</h2>

The edxso.sh bootstrap script automates:

System package updates.
Docker installation.
Docker Compose installation.
Git installation.
Application repository cloning.
Docker image pulling.
Application startup.
Three RQ worker configuration.

<h2 align="center">📊 09 | MONITORING & OBSERVABILITY</h2>

<div align="center">

<img src="https://img.shields.io/badge/PROMETHEUS-METRICS-E6522C?style=for-the-badge&logo=prometheus" />

<img src="https://img.shields.io/badge/GRAFANA-VISUALIZATION-F46800?style=for-the-badge&logo=grafana" />

</div>

Component	Responsibility
Prometheus	Metrics collection
Grafana	Monitoring dashboards
alerts.yml	Alert rules
prometheus.yml	Prometheus configuration
datasource.yml	Grafana data source
dashboard.yml	Dashboard provisioning

Monitoring Objectives

Application metrics.
Infrastructure visibility.
Service monitoring.
Performance observation.
Alert management.

<h2 align="center">📈 10 | PERFORMANCE TESTING</h2>

<div align="center">

<img src="https://skillicons.dev/icons?i=k6" />

<h3>LOAD TESTING WITH K6</h3>

</div>

bash
k6 run loadtest/k6_generate.js


Performance evaluation:

HTTP request performance.
Response time.
Request success rate.
Concurrent traffic handling.
Application performance.

<h2 align="center">🔄 11 | GITHUB ACTIONS CI</h2>

<div align="center">

<img src="https://skillicons.dev/icons?i=githubactions" />

</div>

CI Workflow

Checkout repository.
Setup Terraform.
Run formatting checks.
Initialize Terraform without backend.
Validate Terraform configuration.

<h2 align="center">🔌 12 | NETWORK CONFIGURATION</h2>

Port	Service
22	SSH
100	Nginx
8000	FastAPI
3000	Grafana
9090	Prometheus

<blockquote>
🔐 Security: Administrative and monitoring ports should only be accessible from trusted networks. Redis should not be publicly exposed.
</blockquote>

<h2 align="center">🧹 13 | INFRASTRUCTURE CLEANUP</h2>

bash
cd terraform

terraform destroy


Review the destruction plan before confirming.

<h2 align="center">🚀 14 | FUTURE IMPROVEMENTS</h2>

HTTPS using AWS Certificate Manager.
AWS Auto Scaling Groups.
Multi-AZ deployment.
Centralized logging.
AWS CloudWatch integration.
AWS Secrets Manager.
Remote Terraform state.
Automated security scanning.
Advanced CI/CD pipelines.

<h2 align="center">👨‍💻 15 | PROJECT HIGHLIGHTS</h2>

<div align="center">

<table>
<tr>
<td align="center">☁️<br/><b>AWS CLOUD</b></td>
<td align="center">🏗️<br/><b>TERRAFORM</b></td>
<td align="center">🐳<br/><b>DOCKER</b></td>
</tr>
<tr>
<td align="center">⚡<br/><b>FASTAPI</b></td>
<td align="center">🔴<br/><b>REDIS</b></td>
<td align="center">🛡️<br/><b>AWS WAF</b></td>
</tr>
<tr>
<td align="center">📊<br/><b>PROMETHEUS</b></td>
<td align="center">📈<br/><b>GRAFANA</b></td>
<td align="center">🔄<br/><b>CI AUTOMATION</b></td>
</tr>
</table>

</div>

<div align="center">

<h1>⚡ BUILT FOR CLOUD.</h1>
<h1>🔥 AUTOMATED WITH DEVOPS.</h1>

<h3>EDXSO-STUDIO</h3>

<p>
AWS • TERRAFORM • DOCKER • FASTAPI • REDIS
<br/>
PROMETHEUS • GRAFANA • GITHUB ACTIONS
</p>

<img src="https://img.shields.io/badge/CLOUD-ENGINEERING-blue?style=for-the-badge" />
<img src="https://img.shields.io/badge/DEVOPS-AUTOMATION-purple?style=for-the-badge" />
<img src="https://img.shields.io/badge/INFRASTRUCTURE-AS--CODE-orange?style=for-the-badge" />

<br/><br/>

<strong>⭐ Thanks for visiting Edxso-Studio!</strong>

</div>
