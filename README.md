<div align="center">
  <h1>💰 AWS FinOps CLI (Cost Optimizer)</h1>
  <p><strong>A lightweight, blazing-fast CLI tool to audit AWS accounts, identify wasted cloud resources, and generate actionable cost-saving reports.</strong></p>

  <p>
    <a href="#%EF%B8%8F-architecture">Architecture</a> • 
    <a href="#-quick-start">Quick Start</a> • 
    <a href="#-features">Features</a> • 
    <a href="#%EF%B8%8F-cicd--code-quality">CI/CD</a>
  </p>

  <p>
    <img src="https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white" alt="Python" />
    <img src="https://img.shields.io/badge/AWS-232F3E?logo=amazon-aws&logoColor=white" alt="AWS" />
    <img src="https://img.shields.io/badge/Boto3-D32D27?logo=amazon-aws&logoColor=white" alt="Boto3" />
    <img src="https://img.shields.io/badge/FinOps-00A98F?logo=money-bill&logoColor=white" alt="FinOps" />
    <img src="https://img.shields.io/badge/CI%2FCD-GitHub_Actions-2088FF?logo=github-actions&logoColor=white" alt="GitHub Actions" />
    <img src="https://img.shields.io/badge/Code_Style-Black-black" alt="Code Style: Black" />
  </p>
</div>

---

Stop burning money in the cloud. This tool programmatically connects to your AWS environment, audits specific resource types known for generating "zombie costs", and provides a beautiful terminal report detailing exactly how much money you can save this month by deleting them.

## ✨ Features

- 📦 **Orphaned EBS Volumes:** Detects `available` EBS volumes that are no longer attached to any EC2 instance.
- 🌐 **Idle Elastic IPs:** Detects EIPs that are provisioned but not associated with a running instance.
- 📊 **Rich Reporting:** Uses the Python `rich` library to render beautiful, easy-to-read financial reports in the terminal.
- 🔐 **Secure by Default:** Adheres to AWS well-architected framework; requires no hardcoded credentials (uses your local `~/.aws/credentials` or IAM Roles).

## 🚀 Quick Start

### 1. Prerequisites
Ensure you have Python 3.10+ installed and AWS credentials configured via the AWS CLI (`aws configure`).

### 2. Installation
```bash
git clone https://github.com/your-username/aws-finops-cli.git
cd aws-finops-cli
make install
```

### 3. Usage
Run the CLI to audit your default region (us-east-1):
```bash
python src/cli.py audit
```

To audit a specific region:
```bash
python src/cli.py audit --region eu-west-1
```

## 🛠️ Tech Stack & Architecture

- **Core Logic:** Python 3, Object-Oriented Design (OOD).
- **AWS Integration:** `boto3` SDK.
- **CLI Interface:** `click` for command routing, `rich` for terminal UI.
- **Automation:** `Makefile` for developer workflow encapsulation.

## 🛡️ CI/CD & Code Quality

This repository utilizes GitHub Actions to ensure code quality on every push:
- Automated syntax checking with `flake8`.
- Strict code formatting enforcement via `black`.
