# Cloud Security Automation Toolkit 

Automated cloud security scanner + auditor to monitor your cloud infrastructure and generate actionable security reports.

**Created by Deepak Kumar**

## Features
- Scan for public S3 buckets, unencrypted DBs, open security groups.
- Auto-generate security reports and recommendations.
- CI/CD integration to scan before deploying.
- Slack/Email alerts for critical vulnerabilities.

## Tech Stack
- Python 3.11+
- AWS, Azure, GCP SDKs
- Flask for Web Dashboard
- CLI tool for quick scans

## Setup Instructions (1-click deploy)
1. Clone the repo
```bash
git clone https://github.com/DeepakKumar/cloud-security-toolkit.git
cd cloud-security-toolkit
```
2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```
3. Install dependencies
```bash
pip install -r requirements.txt
```
4. Configure cloud credentials (AWS/ Azure / GCP)
5. Run scanner
```bash
python scanner.py --scan-all
```
6. Web dashboard
```bash
python app.py
```

## Modular Design
- Add new modules in `modules/` folder
- Example: `modules/aws_s3_scan.py`

## Demo GIF
![Demo](demo.gif)

## CI/CD Integration
- Configure GitHub Actions in `.github/workflows/scan.yml`
- Runs security scan on every pull request

## Contributing
- Fork the repo
- Add new scanning modules or report formats
- Submit a pull request

## License
MIT License
