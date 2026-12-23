# GreenGrid Energy

Solar Farm Operations and Reliability Portal.

## Technologies
- Python Flask
- Docker
- Terraform
- Ansible
- GitHub Actions
- Prometheus
- Grafana

## Application Features
- Solar facility status
- Power generation monitoring
- Total generation summary
- Application health endpoint
- Application version
- Controlled failure simulation

## Run Locally

python app/app.py

## Automated Tests

python -m pytest tests/ -v

## Docker

docker build -t greengrid-energy:1.0.0 .
